//! Integration tests for the clean-room probe.
//!
//! All fixtures are synthetic: no real QuickBooks data files are committed
//! to this repository (clean-room data hygiene, `docs/CLEANROOM.md` §7).

use rapidtally_format::entropy::shannon_bits_per_byte;
use rapidtally_format::probe::{probe, Classification, MARKERS};

/// Tiny deterministic PRNG (LCG) so tests avoid external dependencies.
struct Lcg(u64);

impl Lcg {
    fn next_byte(&mut self) -> u8 {
        self.0 = self
            .0
            .wrapping_mul(6364136223846793005)
            .wrapping_add(1442695040888963407);
        (self.0 >> 33) as u8
    }
}

fn put(buf: &mut [u8], offset: usize, bytes: &[u8]) {
    buf[offset..offset + bytes.len()].copy_from_slice(bytes);
}

#[test]
fn detects_sql_anywhere_and_intuit_markers() {
    let mut buf = vec![0u8; 8192];
    put(&mut buf, 64, b"SQL Anywhere\0");
    put(&mut buf, 1000, b"Intuit\0");
    let report = probe(&buf);

    assert!(report
        .markers
        .iter()
        .any(|m| m.marker == "SQL Anywhere" && m.offset == 64));
    assert!(report
        .markers
        .iter()
        .any(|m| m.marker == "Intuit" && m.offset == 1000));
    // Uniform-zero pages have zero entropy, so with an SA marker the
    // classification must be cleartext.
    assert_eq!(report.classification, Classification::SqlAnywhereCleartext);
}

#[test]
fn high_entropy_pages_classified_as_obfuscated() {
    let mut rng = Lcg(0x5EED);
    let mut buf: Vec<u8> = (0..8192).map(|_| rng.next_byte()).collect();
    put(&mut buf, 64, b"SQL Anywhere\0");
    let report = probe(&buf);
    assert_eq!(
        report.classification,
        Classification::SqlAnywhereObfuscatedOrEncrypted
    );
    assert!(report.mean_entropy > 6.0);
}

#[test]
fn unknown_when_no_markers() {
    let buf = vec![0u8; 4096];
    let report = probe(&buf);
    assert_eq!(report.classification, Classification::Unknown);
    assert!(report.markers.is_empty());
}

#[test]
fn page_size_candidates_and_field_hits() {
    let page_size: usize = 4096;
    let mut buf = vec![0u8; page_size * 10];
    // Simulate a header field holding the page size (LE u32) at offset 8.
    let bytes = (page_size as u32).to_le_bytes();
    put(&mut buf, 8, &bytes);
    let report = probe(&buf);

    assert!(report
        .size_divisible_page_sizes
        .contains(&(page_size as u64)));
    assert!(report
        .page_size_field_hits
        .iter()
        .any(|h| h.offset == 8 && h.value == page_size as u64));
}

#[test]
fn tail_scan_finds_marker_near_end() {
    let mut buf = vec![0u8; 2 * 1024 * 1024];
    let pos = buf.len() - 1024;
    put(&mut buf, pos, b"QuickBooks\0");
    let report = probe(&buf);
    assert!(report
        .markers
        .iter()
        .any(|m| m.marker == "QuickBooks" && m.offset as usize == pos));
}

#[test]
fn entropy_functions_match_expected_values() {
    assert_eq!(shannon_bits_per_byte(&[0u8; 100]), 0.0);
    let data: Vec<u8> = (0..=255u8).collect();
    assert!((shannon_bits_per_byte(&data) - 8.0).abs() < 1e-9);
}

#[test]
fn hexdump_included_in_report() {
    let mut buf = vec![0u8; 512];
    put(&mut buf, 0, b"SQL Anywhere\0");
    let report = probe(&buf);
    assert!(report
        .first_page_hexdump
        .starts_with("00000000  53 51 4c 20"));
    assert!(report.to_string().contains("first 512 bytes:"));
}

#[test]
fn all_markers_are_covered_by_scan() {
    // Sanity: the marker table is non-empty and every pattern is ASCII.
    assert!(!MARKERS.is_empty());
    for (name, pattern) in MARKERS {
        assert!(!name.is_empty());
        assert!(!pattern.is_empty());
        assert!(pattern.iter().all(|&b| (0x20..0x7f).contains(&b)));
    }
}

#[test]
fn report_is_stable_for_empty_input() {
    let report = probe(&[]);
    assert_eq!(report.file_size, 0);
    assert_eq!(report.classification, Classification::Unknown);
    assert!(report.first_page_hexdump.is_empty());
    assert_eq!(report.mean_entropy, 0.0);
    assert!(report.entropy_regions.is_empty());
}

#[test]
fn tiny_inputs_do_not_panic_and_collapse_to_one_region() {
    // 1–15 bytes: fewer than ENTROPY_REGIONS, so the whole input is a
    // single region; the header field scan needs >= 4 bytes and must no-op.
    for len in 1..16usize {
        let mut rng = Lcg(0xBEEF + len as u64);
        let buf: Vec<u8> = (0..len).map(|_| rng.next_byte()).collect();
        let report = probe(&buf);
        assert_eq!(report.file_size, len as u64);
        assert_eq!(report.classification, Classification::Unknown);
        assert!(report.markers.is_empty());
        assert!(report.page_size_field_hits.is_empty());
        assert_eq!(report.entropy_regions.len(), 1);
        assert_eq!(report.entropy_regions[0].len, len as u64);
        assert!((report.mean_entropy - shannon_bits_per_byte(&buf)).abs() < 1e-12);
        assert_eq!(
            report.first_page_hexdump,
            rapidtally_format::hexdump::hexdump(&buf)
        );
    }
}

#[test]
fn malformed_random_small_input_is_unknown_without_panic() {
    // Truncated/malformed: a short pseudo-random blob has no markers and no
    // divisible page size; region lengths must still sum to the file size.
    let mut rng = Lcg(0xD00D);
    let buf: Vec<u8> = (0..100).map(|_| rng.next_byte()).collect();
    let report = probe(&buf);
    assert_eq!(report.classification, Classification::Unknown);
    assert!(report.markers.is_empty());
    assert!(report.size_divisible_page_sizes.is_empty());
    let total: u64 = report.entropy_regions.iter().map(|r| r.len).sum();
    assert_eq!(total, 100);
    assert!(report.mean_entropy > 0.0 && report.mean_entropy <= 8.0);
}

#[test]
fn repeated_marker_hits_are_capped_and_ordered() {
    // The head scan reports at most MAX_HITS_PER_MARKER (4) hits per marker.
    let mut buf = vec![0u8; 4096];
    for i in 0..10 {
        put(&mut buf, i * 64, b"Intuit\0");
    }
    let report = probe(&buf);
    let intuit_hits: Vec<&rapidtally_format::probe::MarkerHit> = report
        .markers
        .iter()
        .filter(|m| m.marker == "Intuit")
        .collect();
    assert_eq!(intuit_hits.len(), 4);
    assert!(intuit_hits.windows(2).all(|w| w[0].offset < w[1].offset));
    // Intuit-only marker, no SQL Anywhere signature.
    assert_eq!(report.classification, Classification::IntuitSignatureOnly);
}

#[test]
fn markers_in_the_gap_between_head_and_tail_scan_are_not_reported() {
    // Head scan covers the first 1 MiB; tail scan the last 64 KiB (only when
    // the file is larger than 1 MiB + 64 KiB). The gap in between is not
    // scanned — document that raw behavior.
    let head: usize = 1024 * 1024;
    let tail: usize = 64 * 1024;
    let len = head + tail + 8192;
    let mut buf = vec![0u8; len];
    put(&mut buf, head + 100, b"Sybase\0"); // in the gap
    let tail_pos = len - 50;
    put(&mut buf, tail_pos, b"Intuit\0"); // inside the tail window
    let report = probe(&buf);
    assert!(!report
        .markers
        .iter()
        .any(|m| m.marker == "Sybase" && m.offset == (head + 100) as u64));
    assert!(report
        .markers
        .iter()
        .any(|m| m.marker == "Intuit" && m.offset == tail_pos as u64));
}

#[test]
fn page_size_candidates_respect_the_minimum_page_count() {
    // MIN_PAGES_FOR_CANDIDATE is 8: exactly 8 x 1024 bytes qualifies,
    // 7 x 1024 does not.
    let report = probe(&vec![0u8; 8 * 1024]);
    assert_eq!(report.size_divisible_page_sizes, vec![1024]);
    let report = probe(&vec![0u8; 7 * 1024]);
    assert!(report.size_divisible_page_sizes.is_empty());
    // A size divisible by several candidates lists them all (ascending);
    // 64 KiB gives only 1 page of 65536, so the largest candidate is out.
    let report = probe(&vec![0u8; 64 * 1024]);
    assert_eq!(
        report.size_divisible_page_sizes,
        vec![1024, 2048, 4096, 8192]
    );
    // 8 x 65536 bytes: 65536 now reaches the 8-page minimum.
    let report = probe(&vec![0u8; 8 * 65536]);
    assert!(report.size_divisible_page_sizes.contains(&65536u64));
}

#[test]
fn page_size_field_hits_are_aligned_and_capped() {
    // The header field scan reads 4-byte-aligned LE u32 values only, and
    // reports at most MAX_FIELD_HITS_PER_VALUE (4) hits per candidate value.
    let mut buf = vec![0u8; 4096];
    put(&mut buf, 9, &4096u32.to_le_bytes()); // unaligned: must be ignored
    for i in 0..6 {
        put(&mut buf, i * 4, &4096u32.to_le_bytes()); // six aligned hits
    }
    let report = probe(&buf);
    let hits: Vec<&rapidtally_format::probe::FieldHit> = report
        .page_size_field_hits
        .iter()
        .filter(|h| h.value == 4096)
        .collect();
    assert_eq!(hits.len(), 4);
    assert!(hits.iter().all(|h| h.offset % 4 == 0));
    assert!(!hits.iter().any(|h| h.offset == 9));
}

#[test]
fn entropy_on_very_small_inputs() {
    assert_eq!(shannon_bits_per_byte(&[0x42]), 0.0);
    assert!((shannon_bits_per_byte(&[0x00, 0xFF]) - 1.0).abs() < 1e-12);
}

#[test]
fn repetitive_data_has_zero_mean_entropy_random_data_is_high() {
    let mut zeros = vec![0u8; 16 * 1024];
    put(&mut zeros, 64, b"SQL Anywhere\0");
    let report = probe(&zeros);
    // Only the marker bytes are non-zero, so the mean is near zero (not
    // exactly zero), and every region except the first is exactly zero.
    assert!(report.mean_entropy < 0.1);
    assert_eq!(report.entropy_regions.len(), 16);
    assert!(report.entropy_regions[1..]
        .iter()
        .all(|r| r.bits_per_byte == 0.0));
    assert_eq!(report.classification, Classification::SqlAnywhereCleartext);
    // A pure zero buffer without any marker has exactly zero entropy.
    let report = probe(&vec![0u8; 16 * 1024]);
    assert_eq!(report.mean_entropy, 0.0);

    let mut rng = Lcg(0xC0FFEE);
    let random: Vec<u8> = (0..16 * 1024).map(|_| rng.next_byte()).collect();
    let report = probe(&random);
    assert!(report.mean_entropy > 6.0);
    assert_eq!(report.classification, Classification::Unknown);
}

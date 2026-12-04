# G0 Review Brief — RapidTally Ace

> **Status of this document:** preparatory material for a qualified legal
> reviewer. It is **not legal advice, not legal clearance, and not evidence
> of approval**. Roadmap gate **G0 remains blocked** until an appropriately
> qualified legal reviewer provides a written decision and the maintainer
> records it (see `docs/ROADMAP.md`).
>
> Prepared 2026-12-04 from the repository state at `main` @ `973ba2c5`,
> plus open PR #1 (`chore/phase0-remediation` @ `7778b1f`, unmerged at the
> time of writing), which contains the Phase-0 remediation verified in CI
> runs 47317900670 and 47318740929.
>
> **Current-state update (2026-12-04):** PR #1 `chore/phase0-remediation` has
> since been merged into `main` (merge commit
> `be05d990563fb51375e334a7dc9910204097a72d`). Post-merge CI run
> 47338304011 succeeded. The Phase 0 remediation is integrated into `main` @
> `be05d990563fb51375e334a7dc9910204097a72d`. PR #2 remains a separate, open
> documentation PR pending maintainer review.

## 1. Project summary

**RapidTally Ace** is an independent, clean-room, cross-platform accounting
suite for people who want to keep owning their books locally. It is **not
affiliated with, endorsed by, or sponsored by Intuit Inc.**; "QuickBooks" is
a trademark of Intuit Inc. The project's compatibility goal is a **read path
for Intuit QuickBooks Desktop database files (`.QBW` / `.QBB`)** that the
user legally owns.

- **Purpose:** let users inspect and (in future phases) read their own
  QuickBooks Desktop data with independent software, and export it
  (CSV/QIF) so the data is not locked in a proprietary format.
- **Intended users:** individuals and small businesses who own QuickBooks
  Desktop licenses/data, running Windows 7+, macOS 10.15+, Linux
  (Debian/Mint/Ubuntu, optionally Flatpak), and (validation builds only in
  phase 0) Android 8.0+.
- **Intended functionality (roadmap, `docs/ROADMAP.md`):**
  - Phase 0 (current, released as v0.1.0): structural probe only.
  - G1: verified page-level read path on legally obtained samples.
  - Phase 1: chart of accounts, journal entries, general ledger, trial
    balance report, CSV/QIF export (vertical slice).
  - Phase 2: desktop GUI shell (Qt 5.15). Phase 3: Android app
    (Kotlin/Compose). Phase 4: `.QBB` backup read path, multi-currency,
    packaging polish.
- **Relationship to QuickBooks Desktop:** interoperability with a file
  format, not with Intuit software. The project does not use Intuit source
  code, SDK binaries, or decompiled material (see `docs/CLEANROOM.md`).
- **Read / modify / convert / export:** today the software is **read-only
  and purely structural** (it never interprets accounting data). Future
  phases intend **read + export/convert** (CSV/QIF). **Write support,
  database repair, or modification of QuickBooks files is a proposed
  future question only** — it is not implemented, and its legality is one
  of the questions for counsel (`G0_LEGAL_QUESTIONS.md` §6).

## 2. Current capabilities (Phase 0, as implemented)

The released v0.1.0 contains exactly two crates and does only the following
with an input file (all verified in source at `crates/`):

1. **Whole-file read** into memory (`rapidtally-cli`), with a size cap
   (2 GiB on 64-bit hosts, 512 MiB on 32-bit). No network code exists.
2. **ASCII signature scan** (`probe.rs`): searches for `SQL Anywhere`,
   `Adaptive Server`, `Sybase`, `Intuit`, `QuickBooks` in the first 1 MiB
   and last 64 KiB of the file; reports up to 4 head hits and 2 tail hits
   per marker with offsets.
3. **Page-size candidate analysis**: which of {1024 … 65536} divide the
   file size with ≥ 8 pages, plus 4-byte-aligned LE `u32` header fields in
   the first 4 KiB equal to a candidate page size.
4. **Entropy map**: 16 regions, per-region Shannon entropy
   (`entropy.rs`), plus length-weighted mean.
5. **Hex dump** of the first 512 bytes (`hexdump.rs`).
6. **Heuristic classification** into one of four labeled "low confidence"
   hypotheses (`SqlAnywhereCleartext`, `SqlAnywhereObfuscatedOrEncrypted`,
   `IntuitSignatureOnly`, `Unknown`) — explicitly *not* a verified parse.
7. **C ABI** (`ffi.rs`): `rtace_version`, `rtace_probe_buffer`, so the
   probe can later be embedded from Kotlin/JNI (Android) or C++/Qt
   (desktop). The library builds as `rlib`/`staticlib`/`cdylib`.

Output is a human-readable structural report on stdout. **No accounting
data (transactions, accounts, customers, vendors, invoices, payments) is
read, parsed, interpreted, or exported.** All tests use synthetic,
in-code-generated fixtures; no real `.QBW`/`.QBB` files are in the
repository (`docs/CLEANROOM.md` §7).

## 3. Architecture and data flow (current implementation)

- **Workspace** (`Cargo.toml`): `crates/rapidtally-format` (probe library)
  and `crates/rapidtally-cli` (`rapidtally-ace` binary). **Zero external
  dependencies** (`Cargo.lock` is empty of third-party crates). Rust
  toolchain pinned to **1.77.2** (`rust-toolchain.toml`).
- **Data flow:** `rapidtally-ace inspect <file>` → `fs::read` whole file →
  `rapidtally_format::probe::probe(&[u8])` → `ProbeReport` → `Display` to
  stdout. Exit codes: 0 ok, 2 usage, 3 I/O, 4 over size cap. The C ABI
  wraps the same `probe()` for future embedders.
- **Build/release engineering:** pinned GitHub Actions workflows
  (`.github/workflows/ci.yml` — fmt/clippy/test/release-build on
  ubuntu-22.04, windows-2022, macOS; `release.yml` — per-platform release
  artifacts + `SHA256SUMS.txt`, gated on a `v*` tag). Release versions are
  derived from the triggering tag in a `validate` job; the tag version is
  validated against the Cargo workspace metadata in `Cargo.toml`, the
  matching `.github/release-notes/v<version>.md` release-notes file is
  required to exist, and the validated version is propagated to every build
  and publishing job before any artifact is produced. No release has been
  created or published since this change — these changes were integrated
  into `main` through PR #1.
- **Distribution:** GitHub Releases (Windows x86_64/i686 zip, macOS
  x86_64/universal2 zip, Android arm64/armv7 zip validation artifacts,
  static Linux tar.gz, `.deb`, Flatpak bundle) with SHA256 checksums.
  Ad-hoc-signed macOS binaries; no Apple Developer ID; no auto-update.
- **Which operations are structural vs. semantic:** everything in phase 0
  is structural (byte signatures, sizes, entropy, hex). Semantic parsing
  of accounting data would begin only at G1/Phase 1, **after G0 approval**.

## 4. Intended future functionality (proposed, not implemented)

Per `docs/ROADMAP.md`: verified SQL Anywhere page parsing and catalog
reading from legally obtained samples (G1); chart of accounts, journal
entries, general ledger, trial balance, CSV/QIF export (Phase 1); desktop
and mobile shells (Phases 2–3); `.QBB` backups, multi-currency (Phase 4).
All of these are **read-only plus export**; write/repair support is listed
only as a legal question, not a committed feature.

## 5. Current restrictions (in force now)

- G0 (written counsel review) **blocks** any experiment on real `.QBW`
  files beyond trivial header sniffing (`docs/ROADMAP.md`,
  `docs/CLEANROOM.md` §6).
- Clean-room protocol v1.0 (`docs/CLEANROOM.md`): no Intuit source,
  decompiled binaries, non-public SDK material, or leaked specs; evidence
  log in `docs/evidence/` is append-only; real data files are never
  committed; synthetic fixtures only; incident procedure defined.
- AI assistance is disclosed (`docs/ATTRIBUTION.md`, `NOTICE.md`) and AI
  sessions are logged in the evidence log (§2.3).
- No claims of legal compliance or approval appear anywhere in the
  repository.

## 6. Repository state at preparation time

- `main` @ `973ba2c5ae7da6270c936132a5aeac36342a1188`, clean tree.
- PR #1 `chore/phase0-remediation` @ `7778b1f0` is **open, not merged**
  (verified via GitHub API 2026-12-04). It contains the Phase-0 remediation:
  tag-derived release versioning with Cargo validation, README/CONTRIBUTING
  clone-path fix, AGPL-3.0-or-later wording alignment, macOS CI runner fix
  (`macos-13` → `macos-latest`), the dated evidence-log entry for the
  2026-12-04 remediation session, and 9 additional synthetic probe tests.
  Its CI runs **47317900670** and **47318740929** are green on
  ubuntu-22.04 / windows-2022 / macos-latest with the pinned 1.77.2
  toolchain. Post-merge verification is therefore **blocked pending the
  maintainer merging PR #1**; nothing in this brief assumes the merge.

## 7. Repository state after PR #1 merge (current, 2026-12-04)

- `main` @ `be05d990563fb51375e334a7dc9910204097a72d` (merge commit of PR #1),
  clean tree.
- PR #1 `chore/phase0-remediation` @ `7778b1f0` is **merged** into `main`
  (merge commit `be05d990563fb51375e334a7dc9910204097a72d`,
  2026-12-04T12:52:26Z). It contains the Phase-0 remediation:
  tag-derived release versioning with Cargo validation, README/CONTRIBUTING
  clone-path fix, AGPL-3.0-or-later wording alignment, macOS CI runner fix
  (`macos-13` → `macos-latest`), the dated evidence-log entry for the
  2026-12-04 remediation session, and 9 additional synthetic probe tests.
- Post-merge CI run **47338304011** succeeded on `main` @ `be05d99` (verified
  via GitHub API).
- PR #2 `docs/g0-legal-review-preparation` remains **open**. Its original
  base was the pre-remediation `main` @
  `973ba2c5ae7da6270c936132a5aeac36342a1188`; it has been synchronized with
  the updated `main` through a normal merge (synchronization merge commit
  `5e29413fd975e4a0a57902da2c4271f18926fd59`), followed by
  documentation-state correction commits. PR #2 is **synchronized with
  current `main` @ `be05d990563fb51375e334a7dc9910204097a72d` — 0 commits
  behind**, as verified through the GitHub API on 2026-12-04. The PR #2 branch
  head at that verification was
  `8324b102ff6f9d3e34d5563144a26d7f119082d0`; because each
  documentation-only correction advances the branch head, the live head SHA
  and its CI run ID are recorded in the PR #2 description, which is the
  authoritative source for the current values. PR #2 awaits maintainer
  review.

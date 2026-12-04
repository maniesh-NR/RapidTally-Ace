# 2026-12-04 — Phase-0 remediation AI working session

**Session type:** AI-assisted maintenance execution ("Execution 1: Phase 0
Remediation and Verification"), directed by the project owner through a
written execution prompt. Logged per `docs/CLEANROOM.md` §2.3.

**Base state:** `main` @ `973ba2c5ae7da6270c936132a5aeac36342a1188`, clean
working tree. Work performed on branch `chore/phase0-remediation`.

## Inputs (summarized)

- The execution prompt's audit findings: hardcoded `0.1.0` in
  `.github/workflows/release.yml`; README/CONTRIBUTING clone-directory
  mismatch; license wording inconsistencies; empty evidence log; cancelled
  `macos-13` CI job; request for targeted synthetic tests.
- Repository files only: `README.md`, `docs/ROADMAP.md`, `docs/CLEANROOM.md`,
  `docs/PLATFORMS.md`, `docs/ATTRIBUTION.md`, `docs/evidence/README.md`,
  `Cargo.toml`, both workflow files, `LICENSE`, `NOTICE.md`, `CHANGELOG.md`,
  `packaging/deb/build-deb.sh`, the `crates/` sources and tests, and the
  GitHub Actions REST API (run/job records for this repository).
- **No real `.QBW`/`.QBB` files were used, opened or committed.** No Intuit
  source code, SDK material, decompiled output or leaked material was used.
  No format experiments on real files were performed (gate G0 remains
  blocking; see `docs/ROADMAP.md`).

## Work performed (verifiable changes)

1. **Release workflow version handling** — `.github/workflows/release.yml`
   now derives `VERSION` from the triggering `v*` tag in a new `validate`
   job, checks it is plain `X.Y.Z`, checks it against the
   `[workspace.package]` version in `Cargo.toml`, and checks that
   `.github/release-notes/v<version>.md` exists; any failure aborts the run
   before builds start. All build jobs and the publish job consume
   `needs.validate.outputs.version`; the hardcoded `VERSION: 0.1.0` env and
   the hardcoded `body_path` are gone. `packaging/deb/build-deb.sh` no longer
   falls back to `0.1.0` and requires an explicit `X.Y.Z` `VERSION`.
2. **Docs consistency** — `README.md` and `CONTRIBUTING.md` clone
   instructions now `cd RapidTally-Ace` (matching the cloned directory
   `RapidTally-Ace`). README license badge/text aligned to
   **AGPL-3.0-or-later**, matching `Cargo.toml`, `NOTICE.md`,
   `docs/ATTRIBUTION.md`, `CONTRIBUTING.md` and the Flatpak metainfo; the
   `LICENSE` file (verbatim GNU AGPL v3 text) was not touched.
3. **CI runner investigation** — all six recorded CI runs show the
   `test (macos-13)` job `cancelled` with `runner_id=0` and no steps,
   i.e. no runner was ever assigned. GitHub's changelog records the macOS 13
   runner image closing down (2025-09-19), consistent with the repo's own
   release-workflow move to `macos-latest`. `.github/workflows/ci.yml` now
   uses `macos-latest`, matching the release workflow (which succeeded on
   `macos-latest` in run 41425498148).
4. **Targeted synthetic tests** — added to
   `crates/rapidtally-format/tests/probe_tests.rs`: tiny (1–15 byte) inputs,
   malformed short random input, repeated-marker hit capping, head/tail
   scan-gap behavior, page-size minimum-page-count boundary (8 vs 7 pages),
   page-size field alignment/cap, entropy on 1–2 byte inputs, and
   repetitive-vs-random mean entropy. All fixtures are synthetic.
5. **This evidence entry** and a requirements clarification in
   `docs/evidence/README.md`.

## Observations / hypotheses

None about the QuickBooks file format — this session performed no format
analysis. The probe's documented behavior (head 1 MiB / tail 64 KiB marker
scan, 16 entropy regions, 8-page minimum for size-divisible candidates,
4-hit caps) was confirmed against synthetic data only.

## Validation executed in this session

- `python yaml.safe_load` on both workflow files: OK (structure verified:
  `validate` job present, `needs`/`env` wiring correct on all jobs).
- Local shell simulation of the `validate` step against `Cargo.toml`:
  `refs/tags/v0.1.0` accepted (`version=0.1.0`); `v9.9.9`, `v0.2.0`,
  `v1.2`, `v0.1.0-rc1` and non-tag refs (`refs/heads/main`) all rejected
  with exit 1 and a clear `::error::` message.
- `bash -n packaging/deb/build-deb.sh`: OK.
- Rust checks run with the locally available **stable 1.100.0** toolchain
  (the pinned 1.77.2 could not be installed here — static.rust-lang.org
  downloads failed with TLS/timeout errors — so the pinned-toolchain run is
  left to CI on the remediation branch):
  - `cargo fmt --all -- --check`: pass (exit 0)
  - `cargo clippy --workspace --all-targets -- -D warnings`: pass (exit 0)
  - `cargo test --workspace`: pass — 8 unit + 17 integration tests, 0 failed
  - `cargo build --release` and `cargo run --release -- --version`
    (`rapidtally-ace 0.1.0`): pass (exit 0)
- CI on branch `chore/phase0-remediation` (PR #1), pinned Rust 1.77.2:
  run 47317900670 — **success**; jobs `test (ubuntu-22.04)`,
  `test (windows-2022)`, `test (macos-latest)` all success
  (https://github.com/maniesh-NR/RapidTally-Ace/actions/runs/47317900670).
  The `macos-latest` job ran fmt/clippy/tests/release-build/version-smoke
  successfully, confirming the runner-label fix from item 3 above.

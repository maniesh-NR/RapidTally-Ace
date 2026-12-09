# Development-Line Registry — RapidTally-Ace

## Purpose

Project-wide registry of all known development lines under the RapidTally-Ace project charter. Each line is recorded with its verified status, provenance, and relationship to other lines. No line is designated authoritative.

---

## Development line 1: RapidTally-Ace (primary)

| Field | Value |
|---|---|
| Identifier | `dl-rapidtally-ace` |
| Descriptive name | RapidTally Ace — primary development line |
| Repository or workspace location | `C:\Users\Maniesh\Documents\RapidTally` (local clone) |
| Remote | `https://github.com/maniesh-NR/RapidTally-Ace.git` (origin) |
| Git history and provenance | Single Git repository cloned from GitHub; history spans v0.1.0 release (2026-11-02), PR #1 remediation (merged), and PR #2 G0 preparation (open) |
| Current verified HEAD | `07d283afa41c302bccd493a6c4348d3a46358556` (branch `docs/g0-legal-review-preparation`) |
| Last-known HEAD on main | `be05d990563fb51375e334a7dc9910204097a72d` (PR #1 merge commit) |
| License | GNU AGPL v3.0 or later (`LICENSE`, `Cargo.toml` SPDX `AGPL-3.0-or-later`) |
| Architecture | Rust 2021 workspace; two crates (`rapidtally-format`, `rapidtally-cli`); zero third-party dependencies; pinned toolchain Rust 1.77.2 |
| Implemented capabilities | Structural probe for QuickBooks Desktop `.QBW`/`.QBB` files: ASCII signature scan, page-size candidate analysis, Shannon-entropy map, hex dump, heuristic classification (low confidence), C ABI; read-only, no network, synthetic fixtures only |
| Existing roadmap | `docs/ROADMAP.md` — Phases 0–4 with G0/G1 decision gates; Phase 0 done (v0.1.0), G0 blocking, G1+ not started |
| Legal and compliance status | G0 **blocked** — no counsel memorandum recorded; clean-room protocol v1.0 in force; AI assistance disclosed (`docs/ATTRIBUTION.md`, `NOTICE.md`); no Intuit source code, SDK binaries, or proprietary assets |
| Known limitations | Phase 0 is structural-only (no accounting-data parsing); no genuine `.QBW`/`.QBB` file strategy documented; G0 blocks experiments on real files beyond trivial header sniffing |
| Preservation status | Preserved in Execution 8 snapshot (`C:\Users\Maniesh\AppData\Local\Temp\opencode\preservation_exec8\snapshot\`) with SHA-256 manifest |
| Relationship to other development lines | Independent from line B (`dl-glm-sandbox`); no shared Git ancestry identified |
| Outstanding decisions | G0 legal clearance; full charter ratification; project-wide roadmap approval; reconciliation strategy with line B (DR-006); licensing divergence (DR-005) |

---

## Development line 2: GLM sandbox (LAST KNOWN — CURRENT STATE NOT VERIFIED)

| Field | Value |
|---|---|
| Identifier | `dl-glm-sandbox` |
| Descriptive name | Separate GLM sandbox development history |
| Historical workspace | `/home/z/my-project/rapidtally-ace` (not accessible in this environment) |
| Historical HEAD | `6502747faad347d7861c091eea2b7ff5bf3bfefb` (LAST KNOWN) |
| Current verified HEAD | NOT VERIFIED |
| Historical license | Apache-2.0 |
| Current license | NOT VERIFIED |
| Historical architecture | Single `rapidtally-ace` Rust crate |
| Current architecture | NOT VERIFIED |
| Implemented capabilities (historical) | File-family identification; generic file/container probing; Open-format readers; read-only command-line functionality; clean-room and compliance documentation; recovery and backup infrastructure |
| G0 status | Open, not cleared (historical) |
| Current G0 status | NOT VERIFIED |
| Preservation status | Recovered through verified Git bundles following repeated sandbox recycling; not present in Execution 8 checkpoint |
| Relationship to other development lines | Independent from line A; no shared Git ancestry identified |
| Current verification limitations | Environment `/home/z/my-project/rapidtally-ace` not accessible from this workspace; direct access would require unauthorized means |
| Outstanding risks | Licensing divergence (Apache-2.0 vs AGPL-3.0-or-later); architecture divergence (single crate vs two-crate workspace); G0 status unknown |
| Outstanding decisions | Authoritative line selection (DR-004); licensing reconciliation (DR-005); reconciliation strategy (DR-006) |

---

## Notes

- The Windows working copy (`C:\Users\Maniesh\Documents\RapidTally`) is a clone of the GitHub repository (`maniesh-NR/RapidTally-Ace`). They share Git ancestry and represent a single development line (line A).
- The separate GLM sandbox development history (line B, workspace `/home/z/my-project/rapidtally-ace`) is a **different** development line. No shared Git ancestry between line A and line B was identified in the December 4, 2026 independent audit.
- Do not assume any two histories share Git ancestry unless independently verified.
- Do not rank or designate either line as authoritative.
- Preservation of all existing tracked and untracked work is mandatory.

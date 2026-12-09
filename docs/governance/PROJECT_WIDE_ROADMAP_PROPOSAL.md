# Project-Wide Roadmap Proposal — RapidTally-Ace

## Purpose

Proposed overarching roadmap structure aligned with the Project Charter — Draft 1.0. This is a **proposal only**; it does not replace existing roadmaps and is not approved. Existing line-specific roadmaps remain in force.

## Governing principles

- G0 (legal counsel memorandum) remains a hard precondition for G1 and all real-file experiments.
- G1 (verified page parser) remains a hard precondition for Phase 1.
- No development line is designated authoritative.
- Proprietary-format compatibility activities remain subject to applicable legal gates.
- Clean-room protocol v1.0 remains in force and cannot be weakened.

## Current state of existing roadmaps

### Primary development line (`docs/ROADMAP.md`)

| Phase | Scope | Exit gate | Status |
|---|---|---|---|
| Phase 0 — scaffold | Rust workspace, format-probe harness, clean-room protocol, multi-platform release engineering | public v0.1.0 release | **done (v0.1.0)** |
| G0 — legal opinion | Written counsel review of clean-room plan before real-file experiments | G0 memorandum approved | **not started (blocking)** |
| G1 — read-path fidelity | Verified SQL Anywhere page parsing from legally obtained samples | G1 report | not started |
| Phase 1 — vertical slice | Chart of accounts, journal entries, general ledger, trial balance, CSV/QIF export | end-to-end demo | not started |
| Phase 2 — desktop shell | Qt 5.15 LTS desktop GUI | usability test | not started |
| Phase 3 — mobile shell | Kotlin/Compose Android app | internal alpha | not started |
| Phase 4 — hardening | `.QBB` backup read path, multi-currency, packaging polish | public beta | not started |

### Second development line (GLM sandbox)

| Field | Value |
|---|---|
| Identifier | `dl-glm-sandbox` |
| Status | LAST KNOWN — CURRENT STATE NOT VERIFIED |
| Historical workspace | `/home/z/my-project/rapidtally-ace` (not accessible in this environment) |
| Historical HEAD | `6502747faad347d7861c091eea2b7ff5bf3bfefb` |
| Historical license | Apache-2.0 |
| Historical architecture | Single `rapidtally-ace` Rust crate |
| G0 status | Open, not cleared (historical) |
| Relationship to line A | Independent; no shared Git ancestry identified |

No second roadmap exists for line B. Coordination opportunities are identified below but do not imply code transfer or architectural unification.

---

## Proposed project-wide roadmap structure

The proposed structure adds a **project governance layer** above existing line-specific roadmaps. It does not modify or replace `docs/ROADMAP.md` or any line-specific roadmap.

| Project-wide layer | Scope | Exit gate | Status | Relationship to existing roadmaps |
|---|---|---|---|---|
| Project governance establishment | Charter ratification, decision register, compliance audit, development-line registry | Owner sign-off on Charter 1.0 | PROPOSED | Sits above `docs/ROADMAP.md`; does not modify it |
| G0 legal clearance | Counsel review of clean-room plan; G0 memorandum recorded | G0 memorandum approved by maintainer | BLOCKED | Same gate as `docs/ROADMAP.md` G0 row |
| G1 read-path fidelity | Verified page parser across all development lines | G1 fidelity report | not started (blocked by G0) | Same gate as `docs/ROADMAP.md` G1 row |
| Phase 1 vertical slice | Accounting-data read + export across all lines | end-to-end demo | not started (blocked by G1) | Same as `docs/ROADMAP.md` Phase 1 |
| Cross-line consolidation (if second line identified) | Repository integrity, licensing, clean-room, reconciliation strategy | Owner approval + independent verification | not started | New layer; only applies if second line identified |

---

## Shared objectives (all development lines)

1. Clean-room, independent QuickBooks Desktop read-path.
2. AGPL-3.0-or-later licensing.
3. No Intuit affiliation or endorsement.
4. G0 legal clearance before real-file work beyond header sniffing.
5. Multi-platform release engineering (Windows 7+, macOS, Linux, Android, Flatpak).

## Divergent objectives

| Objective | Line A (GitHub) | Line B (GLM sandbox) |
|---|---|---|
| Licensing | AGPL-3.0-or-later | Apache-2.0 (historical) |
| Architecture | Two-crate Rust workspace (`rapidtally-format` + `rapidtally-cli`) | Single `rapidtally-ace` crate (historical) |
| G0 status | Blocked | Open, not cleared (historical) |
| Current state NOT VERIFIED | — | Line B environment not accessible |

## Duplicated work

Both lines implement QuickBooks Desktop read-path functionality. Potential duplication:

- File-family identification (both lines)
- Generic file/container probing (both lines)
- Read-only command-line functionality (both lines)
- Clean-room and compliance documentation (both lines)

No code transfer between lines is authorized. Duplication identification does not imply consolidation.

## Missing workstreams

| Workstream | Description | Legal gate |
|---|---|---|
| Governance documentation maintenance | Keep `docs/governance/` current as the project evolves | None (documentation only) |
| G0 counsel engagement | Engage qualified legal counsel for G0 memorandum | G0 (counsel review) |
| Genuine file testing strategy | Document conditions for using real `.QBW`/`.QBB` files | G0 (counsel approval) |
| Second-line identification | Search for archived/recovered/forked histories | None (discovery only) |

## Conflicting technical assumptions

| Assumption | Line A (GitHub) | Line B (GLM sandbox) | Resolution required |
|---|---|---|---|
| Licensing | AGPL-3.0-or-later | Apache-2.0 (historical) | License reconciliation (DR-005) — unresolved |
| Architecture | Two-crate Rust workspace | Single crate (historical) | Comparative technical assessment — not started |
| G0 status | Blocked | Open, not cleared (historical) | G0 counsel review — blocked |
| Current state NOT VERIFIED | — | Line B environment not accessible | Fresh verification required |

Line B's current state is NOT VERIFIED. Conflicting assumptions cannot be resolved until line B is accessible for fresh verification.

## Legal dependencies

| Dependency | Description | Gate |
|---|---|---|
| G0 counsel memorandum | Required before any experiment on real `.QBW`/`.QBB` files beyond trivial header sniffing | G0 |
| Jurisdiction analysis | Maintainer/contributor/user locations for interoperability assessment | G0 |
| EULA/license terms | QuickBooks EULA applicable to owner's files | G0 |
| Write/repair decision | Whether write/repair support is ever intended | G0 (open question) |

## Cross-platform requirements

- Windows 7 SP1+ (x86_64 + i686, static CRT)
- macOS Catalina 10.15+ (x86_64 + universal2)
- Linux Mint/Debian/Ubuntu (static musl + `.deb` + Flatpak)
- Android 8.0 Oreo+ (armv7 + arm64, API 26)

## Research and implementation separation

Per `docs/CLEANROOM.md` §2: research (specification authoring) and implementation must use separate material channels. AI-assisted work must be logged in `docs/evidence/`.

## Acceptance and verification gaps

| Gap | Description | Required for |
|---|---|---|
| G0 memorandum not recorded | No counsel decision documented | G1 / real-file experiments |
| Genuine file testing strategy not documented | No plan for using real `.QBW`/`.QBB` files | G1 |
| No second-line search completed | Preservation status of potential second line unknown | Consolidation planning |

## Opportunities for future coordination

If a second development line is identified:
- Comparative technical assessment (charter §4 step 2)
- Licensing compatibility and provenance review (charter §4 step 3)
- Clean-room compliance assessment (charter §4 step 4)
- Reversible consolidation strategy (charter §4 step 6)

---

## Status

**Proposed — not approved.** The project owner must review and approve this roadmap structure. Until approved, `docs/ROADMAP.md` remains the authoritative roadmap for the primary development line.

# G0 Evidence Checklist

> **Status of this document:** preparatory material for a qualified legal
> reviewer. It is **not legal advice, not legal clearance, and not evidence
> of approval**. G0 remains blocked until an appropriately qualified legal
> reviewer provides and the maintainer records a decision.

## Required documents and supporting materials

| # | Material | Existing? | Location / notes |
|---|----------|-----------|------------------|
| 1 | Project README (purpose, scope, license, disclaimers) | Yes | `README.md` |
| 2 | Roadmap with phase scope and decision gates (G0/G1) | Yes | `docs/ROADMAP.md` |
| 3 | Clean-room policy (sources, separation, evidence, incidents) | Yes | `docs/CLEANROOM.md` |
| 4 | Evidence log (append-only, dated entries) | Partial | `docs/evidence/README.md` + one remediation-session entry (`docs/evidence/2026-12-04-phase0-remediation-session.md`) |
| 5 | Repository history and attribution (AI + human authorship) | Yes | git history + `docs/ATTRIBUTION.md`, `NOTICE.md`, `CONTRIBUTING.md` |
| 6 | Current architecture description | Yes | `docs/legal/G0_REVIEW_BRIEF.md` §3 |
| 7 | Technical data-flow description | Yes | `docs/legal/G0_REVIEW_BRIEF.md` §3 |
| 8 | Intended feature roadmap | Yes | `docs/ROADMAP.md` (Phases 0–4) |
| 9 | Distribution model | Yes | `docs/PLATFORMS.md`, GitHub Releases (v0.1.0), `.deb`, Flatpak |
| 10 | Third-party dependencies and licenses | Yes | zero third-party Rust deps (`Cargo.lock` empty of third-party crates); AGPL-3.0-or-later project license (`Cargo.toml`, `LICENSE`) |
| 11 | Proposed testing strategy | Partial | synthetic fixtures only; no genuine file strategy documented yet |
| 12 | Known legal uncertainties | Yes | `docs/legal/G0_LEGAL_QUESTIONS.md` |
| 13 | Explicit list of activities not yet undertaken | Yes | `G0_REVIEW_BRIEF.md` §5; `G0_LEGAL_QUESTIONS.md` §6 |

## Existing evidence (in repository)

- `main` @ `be05d990563fb51375e334a7dc9910204097a72d` (PR #1 merge commit),
  clean working tree; PR #1 `chore/phase0-remediation` merged into `main`
  2026-12-04; post-merge CI run 47338304011 succeeded.
- Clean-room protocol v1.0 (2026-11-02): `docs/CLEANROOM.md`.
- Evidence log: `docs/evidence/README.md` + entry `2026-12-04-phase0-remediation-session.md`.
- AI/human attribution: `docs/ATTRIBUTION.md`, `NOTICE.md`, `CONTRIBUTING.md`.
- Current v0.1.0 implementation: `crates/rapidtally-format`, `crates/rapidtally-cli` — structural probe only; all tests synthetic.
- License: GNU AGPL v3 (`LICENSE`); SPDX `AGPL-3.0-or-later` (`Cargo.toml`).
- Platform/release docs: `docs/PLATFORMS.md`, `.github/workflows/{ci,release}.yml`.

## Missing evidence / maintainer-provided information still needed

- The legal reviewer must supply their own jurisdiction analysis and answers
  to `G0_LEGAL_QUESTIONS.md` — this cannot come from the repository.
- No strategy for using genuine `.QBW`/`.QBB` files is documented (blocked by
  G0). Once G0 is approved, counsel should confirm the conditions under which
  genuine files may be used, and an evidence-log entry strategy should be
  defined.
- Maintainer location, contributor locations, intended user locations, and
  distribution locations are needed for the jurisdiction analysis
  (`G0_LEGAL_QUESTIONS.md` §7) — not present in the repository.
- Any existing QuickBooks EULA/license terms applicable to the project owner's
  files should be supplied by the maintainer for counsel's review of testing
  conditions (`G0_LEGAL_QUESTIONS.md` §4).
- A decision on whether write/repair support is ever intended is needed
  (`G0_LEGAL_QUESTIONS.md` §6.4) — currently only an open question.

## Maintainer actions before review

1. PR #1 (tag-derived versioning, CI fix, evidence entry, synthetic tests)
   has been merged into `main` (merge commit `be05d990563fb51375e334a7dc9910204097a72d`);
   post-merge CI run 47338304011 succeeded.
2. Review and merge PR #2 (`docs/g0-legal-review-preparation`), the G0
   legal-review preparation package. CI for the current PR #2 head is green
   on all three operating systems (ubuntu-22.04, windows-2022, macos-latest);
   the live head SHA and CI run ID are recorded in the PR #2 description.
   Maintainer review and merge remain required — a green CI run is not legal
   clearance and does not unblock G0.
3. Provide jurisdiction and EULA information above.
4. Confirm intended future scope (read-only vs. write/repair) for counsel.
5. After counsel review, record the G0 decision in `docs/ROADMAP.md` and add
   a dated G0 memorandum reference to the evidence log.

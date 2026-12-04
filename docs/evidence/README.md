# Evidence log — append-only

Dated, append-only entries recording clean-room format observations,
AI-session inputs, incidents and ground-truth baselines.

Rules (see `../CLEANROOM.md` §2.3 and §5): one file per entry named
`YYYY-MM-DD-short-topic.md`; never edit or delete existing entries; cite
sample hashes, never attach real customer data.

## What an entry must contain

Every entry records **only verifiable facts** — never fabricate prompts,
timestamps, hashes or observations:

- **AI working sessions** (`docs/CLEANROOM.md` §2.3 requires every AI session
  to be logged): the date, the session's inputs summarized (which documents,
  specs and audit findings it was given), and the work actually performed —
  files changed and validation actually executed. Do not retrospectively
  claim that unverified sessions were recorded.
- **Format observations** (`docs/CLEANROOM.md` §5): sample hash, observation,
  hypothesis, and how the hypothesis was (in)validated. Black-box observation
  of real `.QBW`/`.QBB` files is allowed only after gate **G0** is approved,
  and real files are never committed — hashes and reports only.
- **Incidents** (`docs/CLEANROOM.md` §8): dated entry describing what tainted
  material entered, where, and the remediation.

## Entries

- [2026-12-04 — phase-0 remediation AI session](2026-12-04-phase0-remediation-session.md):
  AI-assisted maintenance execution (release-workflow version handling,
  docs consistency, CI runner investigation, targeted synthetic tests).
  Phase 0 used only synthetic fixtures and public docs; no real QuickBooks
  files were involved.

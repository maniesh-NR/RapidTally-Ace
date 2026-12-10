# Governance Decision Register — RapidTally-Ace

## Purpose

Persistent register of all project governance decisions. Each decision has a unique identifier, description, status, authority, supporting evidence, dependencies, implications, and required next action.

Statuses: **CONFIRMED**, **PROPOSED**, **PENDING**, **BLOCKED**, **REJECTED**, **SUPERSEDED**.

Only classify a decision as CONFIRMED when supported by explicit owner authorization or reliable existing decision records.

---

## Register

| ID | Description | Status | Authority | Supporting evidence | Dependencies | Implications | Required next action |
|---|---|---|---|---|---|---|---|
| DR-001 | Adoption of a Ketracopy-style governance framework | CONFIRMED | Project owner | Owner authorization of Execution 12F (2026-12-10); PROJECT_CHARTER.md Version 1.0 | None | Governance structure for future decisions | Confirmed in ratification package |
| DR-002 | Confirmed project-wide charter jurisdiction | CONFIRMED | Project owner | Owner confirmation (Execution 8 preflight) | None | Charter governs entire project | None (confirmed) |
| DR-003 | Preservation of both development histories | CONFIRMED | Project owner | Charter §3; Execution 8 snapshot | None | Both histories preserved intact | Maintain preservation checkpoint |
| DR-004 | Authoritative development-line selection | PENDING | Project owner | None | DR-002, DR-003 | No line designated authoritative | Do not designate; remains open |
| DR-005 | Licensing divergence | PENDING | Project owner | `LICENSE` (AGPL-3.0-or-later); single line identified | None | Single license currently in force | Review if second line identified |
| DR-006 | Repository reconciliation strategy | PENDING | Project owner | Charter §4 (future consolidation) | DR-004, DR-005 | Reversible consolidation only | Develop strategy if second line identified |
| DR-007 | G0 legal clearance | BLOCKED | Qualified legal counsel + maintainer | `docs/ROADMAP.md` G0 gate; `docs/CLEANROOM.md` §6 | Counsel review | Blocks G1 and real-file experiments | Await counsel memorandum |
| DR-008 | Full Charter 1.0 ratification | CONFIRMED | Project owner | Owner authorization of Execution 12F (2026-12-10); PROJECT_CHARTER.md Version 1.0 ratified | DR-001, DR-002 | Charter becomes binding | Recorded in PROJECT_CHARTER.md §14.2 and §18 |
| DR-009 | Project-wide roadmap approval | PENDING | Project owner | `docs/governance/PROJECT_WIDE_ROADMAP_PROPOSAL.md` | DR-008 | Overarching roadmap structure | Owner review in ratification package |
| DR-010 | Workstream approval | PENDING | Project owner | None | DR-009 | Individual workstreams require approval | Define workstreams post-ratification |
| DR-011 | Development-stage approval | PENDING | Project owner | `docs/ROADMAP.md` gates | DR-007 (G0) | Stage transitions gated by decisions | G0 must approve before G1 |
| DR-012 | AI-agent governance integration | PROPOSED | Project owner | `docs/governance/` documents | None | Future AI sessions must read governance docs | Update local AI-agent instructions |

---

## Decision statuses (reference)

| Status | Meaning |
|---|---|
| CONFIRMED | Explicit owner authorization or reliable existing decision record |
| PROPOSED | Drafted for owner review; not yet authorized |
| PENDING | Awaiting decision authority action |
| BLOCKED | Cannot proceed until a precondition is met |
| REJECTED | Explicitly declined |
| SUPERSEDED | Replaced by a later decision |

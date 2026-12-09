# Charter Ratification Package — RapidTally-Ace

## Purpose

Concise owner-review package for Project Charter — Draft 1.0 ratification. Contains all materials needed for the project owner to review, approve, or request changes to the charter.

---

## 1. Consolidated Project Charter — Draft 1.0

**Location:** `PROJECT_CHARTER.md`

**Status:** Draft 1.0 — pending full ratification

**Key provisions:**
- Project-wide jurisdiction confirmed (covers all repos, branches, histories)
- Unified governance across all development lines
- Preservation of independent histories (no merge/rewrite/consolidation authorized)
- Future consolidation requires 8-step review + owner approval
- Governance hierarchy (applicable law > owner decisions > ratified charter > clean-room/security/license > ADRs > roadmap > line roadmap > execution plans > evidence)
- Version history and amendment procedures
- Both development histories explicitly recognized (line A: GitHub; line B: GLM sandbox, LAST KNOWN / CURRENT STATE NOT VERIFIED)
- Eighteen-section scope: project identity, vision, and success; scope and non-goals; engineering principles; legal and clean-room governance; platform and compatibility strategy; development lifecycle; decision-making and governance; quality assurance and evidence; sandbox resilience and preservation; documentation and evidence governance; release governance; long-term maintenance; development lines and future consolidation; amendment and ratification; project risks; decision-making authority; charter approval and amendment; outstanding maintainer decisions; plus appendices on governance hierarchy and cryptographic identification

---

## 2. Development-line summary

| Line | Identifier | Location | Historical HEAD | License | G0 status | Current state |
|---|---|---|---|---|---|---|
| A — GitHub | `dl-rapidtally-ace` | `C:\Users\Maniesh\Documents\RapidTally` | `07d283afa41c302bccd493a6c4348d3a46358556` | AGPL-3.0-or-later | Blocked | Verified |
| B — GLM sandbox | `dl-glm-sandbox` | `/home/z/my-project/rapidtally-ace` | `6502747faad347d7861c091eea2b7ff5bf3bfefb` | Apache-2.0 (historical) | Open, not cleared (historical) | NOT VERIFIED |

Neither line is authoritative. No shared Git ancestry identified.

---

## 3. Confirmed decisions

| ID | Description | Status | Authority | Evidence |
|---|---|---|---|---|
| DR-002 | Project-wide charter jurisdiction | CONFIRMED | Project owner | Owner confirmation (Execution 8 preflight) |
| DR-003 | Preservation of both development histories | CONFIRMED (partial — line B not preserved) | Project owner | Charter §3; Execution 8 snapshot |

---

## 4. Proposed decisions

| ID | Description | Status | Required for ratification? |
|---|---|---|---|
| DR-001 | Ketracopy-style governance framework adoption | PROPOSED | Yes |
| DR-004 | Authoritative development-line selection | PENDING | No (do not designate) |
| DR-005 | Licensing divergence | PENDING | No (divergence unresolved) |
| DR-006 | Repository reconciliation strategy | PENDING | No |
| DR-007 | G0 legal clearance | BLOCKED | No (blocks G1, not ratification) |
| DR-008 | Full Charter 1.0 ratification | PENDING | Yes (this is the action) |
| DR-009 | Project-wide roadmap approval | PENDING | Yes |
| DR-010 | Workstream approval | PENDING | No |
| DR-011 | Development-stage approval | PENDING | No (blocked by DR-007) |
| DR-012 | AI-agent governance integration | PROPOSED | Yes |

**Decisions necessary for ratification:** DR-001, DR-008, DR-009, DR-012

**Decisions that may remain unresolved after ratification:** DR-004, DR-005, DR-006, DR-010, DR-011 (DR-011 blocked by G0)

---

## 5. Outstanding owner decisions

| Decision | Description | Why owner must decide |
|---|---|---|
| Charter ratification | Approve Charter 1.0 (or request changes) | Only owner can ratify |
| Project-wide roadmap approval | Approve `docs/governance/PROJECT_WIDE_ROADMAP_PROPOSAL.md` | Owner sets project direction |
| Governance framework adoption | Approve Ketracopy-style framework | Owner approves governance structure |
| AI-agent governance | Approve AI session requirements | Owner directs AI-assisted work |

---

## 6. Charter compliance findings (reissued)

| Severity | Count | Summary |
|---|---|---|
| COMPLIANT | 14 | License (line A), disclaimers, clean-room (line A), evidence log (line A), G0 blocked, no code transfer, no history rewrite, no force-push, no G1 implementation, PR #2 open, jurisdiction confirmed, hierarchy documented, conflict escalation, no silent removal |
| PARTIALLY COMPLIANT | 10 | Unified governance (line B unknown), jurisdiction scope (line B unknown), preservation of both histories (line B not preserved), development-line registry (line B incomplete), compliance audit (reissued), roadmap proposal (reissued), consolidation prerequisites, licensing (line A only), clean-room (line A only) |
| NON-COMPLIANT | 0 | None identified |
| NOT APPLICABLE | 4 | Consolidation steps (not yet triggered), reversible strategy (not needed), owner approval (not needed), post-reconciliation verification (not needed) |
| NOT VERIFIED | 8 | Local/GitHub histories covered (line B), code transfer (line B unknown), licensing compatibility (line B divergence), clean-room assessment (line B unknown), comparative technical assessment (line B unknown), individual line architectures (line B unknown), preservation of line B, line B current state |
| BLOCKED | 1 | G0 legal clearance (awaiting counsel) |

**No compliance findings block charter ratification.** The G0 block is a legal gate, not a governance blocker.

---

## 7. Governance conflicts

No conflicts identified between governance documents and existing project documentation. All existing restrictions (clean-room v1.0, G0 gate, AGPL-3.0-or-later license, no Intuit affiliation) are preserved.

Licensing divergence between line A (AGPL-3.0-or-later) and line B (Apache-2.0, historical) is documented but unresolved. This does not block ratification; it remains as DR-005 (PENDING).

---

## 8. Recommended amendments

None identified at Draft 1.0. All charter provisions are consistent with existing project documentation.

---

## 9. Proposed implementation sequence

1. Project owner reviews `PROJECT_CHARTER.md` and all `docs/governance/` documents
2. Owner confirms or revises confirmed/proposed decisions in `docs/governance/DECISION_REGISTER.md`
3. Owner signs off on Charter 1.0 ratification (recorded in decision register as DR-008 → CONFIRMED)
4. Owner approves project-wide roadmap (DR-009)
5. Owner approves AI-agent governance (DR-012)
6. Governance documents become binding; future sessions follow `docs/governance/AI_AGENT_GOVERNANCE.md`

---

## 10. Current legal and repository blockers

| Blocker | Description | Impact on ratification |
|---|---|---|
| G0 not approved | No counsel memorandum recorded; G0 gate blocks real-file work | Does not block ratification; blocks G1 implementation |
| Line B not accessible | GLM sandbox environment not accessible from this workspace | Line B current state NOT VERIFIED; does not block ratification |
| License unchanged | AGPL-3.0-or-later for line A; Apache-2.0 historical for line B; divergence unresolved | Does not block ratification; DR-005 pending |
| PR #2 open | Documentation-only; not merged | Does not block ratification |
| Governance files committed locally | All governance files exist in Git commit a7ab442; not yet pushed to remote | Does not block ratification; push requires separate authorization |

---

## 11. Proposed ratification procedure

1. **Review:** Project owner reads `PROJECT_CHARTER.md` and all `docs/governance/` documents.
2. **Decision confirmation:** Owner confirms or revises each decision in `docs/governance/DECISION_REGISTER.md`.
3. **Ratification:** Owner signs off on Charter 1.0; status changes from "Draft 1.0 — pending ratification" to "Charter 1.0 — ratified."
4. **Recording:** Ratification recorded in decision register (DR-008 → CONFIRMED).
5. **Effective date:** Ratification date recorded in version history (`PROJECT_CHARTER.md` §8).
6. **Distribution:** Ratified charter distributed to all contributors and AI agents.

---

## 12. Important distinctions

| Concept | Status | What it means |
|---|---|---|
| Charter integration | Complete (documents exist on disk) | Governance documents drafted and integrated |
| Charter ratification | Pending | Owner has not yet ratified Charter 1.0 |
| Legal clearance | Not granted | G0 remains blocked; no counsel memorandum |
| Authorization to resume implementation | Not granted | G1/Phase 1 remain blocked until G0 approval |
| Version-controlled governance | Committed locally | All governance files exist in Git commit a7ab442; not yet pushed to remote |

**Ratifying the charter does NOT approve G0, does NOT authorize G1/Phase 1, and does NOT constitute legal clearance.**

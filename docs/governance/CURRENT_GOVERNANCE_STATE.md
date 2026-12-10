# Current Governance State — RapidTally-Ace

**Generated:** 2026-12-10  
**Repository:** maniesh-NR/RapidTally-Ace  
**Branch:** docs/project-charter-governance  
**Execution:** 13A.1

---

## 1. Charter Status

| Field | Value |
|---|---|
| Document | PROJECT_CHARTER.md |
| Version | 1.0 |
| Status | Ratified |
| Ratification date | 2026-12-10 (owner authorization: Execution 12F) |
| Ratification commit | b1d72ae7b5a7da8b62f9473eecef745b1f9e93f3 (operationalization commit); 37bdb5961919d4bdaf2d79cb02606a85faa14fb5 (ratification commit) |
| Committed blob ID | f3701c4a28a8a7acc6a18476390f131fa6d0626a |
| Committed blob SHA-256 | 56DB36E6E50F4600C515BAC866BB745A4E73DDEEE50DE7FBFD633AAC5749F789 |
| Committed blob bytes | 40514 |
| Committed blob lines | 632 |
| Jurisdiction | Entire RapidTally-Ace project (all repositories, branches, workspaces, histories, research materials, specifications, and verification evidence) |

---

## 2. Authoritative Decision Statuses

| ID | Description | Status | Authority |
|---|---|---|---|
| DR-001 | Adoption of governance framework | CONFIRMED | Project owner |
| DR-002 | Project-wide charter jurisdiction | CONFIRMED | Project owner |
| DR-003 | Preservation of both development histories | CONFIRMED | Project owner |
| DR-004 | Authoritative development-line selection | PENDING | Project owner |
| DR-005 | Licensing divergence | PENDING | Project owner |
| DR-006 | Repository reconciliation strategy | PENDING | Project owner |
| DR-007 | G0 legal clearance | BLOCKED | Qualified legal counsel + maintainer |
| DR-008 | Full Charter 1.0 ratification | CONFIRMED | Project owner |
| DR-009 | Project-wide roadmap approval | PENDING | Project owner |
| DR-010 | Workstream approval | PENDING | Project owner |
| DR-011 | Development-stage approval | PENDING | Project owner (blocked by G0) |
| DR-012 | AI-agent governance integration | PROPOSED | Project owner |

DR-013 through DR-024 are recorded in the supplemental document `docs/governance/CHARTER_ADOPTION_DECISIONS.md` (untracked, preserved externally).

---

## 3. Development Lines

| Line | License | Current State | Authoritative? |
|---|---|---|---|
| Line A | AGPL-3.0-or-later | Verified (local Windows workspace) | No |
| Line B | Historically Apache-2.0 | NOT VERIFIED | No |

Neither development line is designated authoritative. No shared ancestry is assumed without proof. No code transfer, consolidation, or reconciliation is authorized.

---

## 4. G0 Restrictions

G0 remains **BLOCKED**. The following remain blocked until qualified legal counsel and maintainer record a decision:

- Experiments on real `.QBW`/`.QBB` files beyond the existing trivial-header-sniffing boundary
- G1 and semantic account/transaction/customer/vendor/ledger/invoice/payment parsing
- Accounting-data extraction, conversion, or export
- Write support, repair, or modification of QuickBooks files
- Any weakening of the clean-room methodology

Charter ratification does not bypass, approve, or weaken G0.

---

## 5. Unresolved Licensing Divergence

Line A is AGPL-3.0-or-later. Line B is historically Apache-2.0 with current state NOT VERIFIED. Licensing reconciliation (DR-005) is PENDING. No assumption of license compatibility may be made.

---

## 6. Pending Decisions

| Decision | ID | Status | Blocker |
|---|---|---|---|
| Project-wide roadmap approval | DR-009 | PENDING | Owner review |
| Workstream approval | DR-010 | PENDING | DR-009 |
| Development-stage approval | DR-011 | PENDING | G0 (DR-007) |
| AI-agent governance integration | DR-012 | PROPOSED | Owner approval |
| KetraCopy source baseline | DR-013/DR-014/DR-015 | BLOCKED | Source unavailable |
| Line B evidence | DR-024 | BLOCKED | Not accessible |

---

## 7. Operational Adoption Status

| Category | Classification | Evidence |
|---|---|---|
| Document existence | PASS | Ratified charter tracked at PROJECT_CHARTER.md |
| Startup instruction discovery | PASS (document-level) | AGENTS.md and AI_AGENT_GOVERNANCE.md updated for Version 1.0 |
| Runtime instruction compliance | NOT TESTED | No fresh-agent invocation performed |
| Governance-record consistency | PASS | DECISION_REGISTER.md DR-001/DR-008 CONFIRMED; §14.2/§18 reflect ratification |
| Execution-report reliability | PASS | tools/governance/execution_report.py with 16 passing standard-library tests |
| Local preservation | PASS | Checkpoints under C:\Users\Maniesh\Documents\RapidTally-Preservation\execution-013A-1\ |
| Off-device replication | NOT TESTED | No destination authorized |

---

## 8. Preservation Limitations

- One local preservation copy exists; off-device replication (F-016) remains outstanding
- Line B preservation state is NOT VERIFIED
- No independent replica has been created and verified

---

## 9. Supersession References

| Obsolete Record | Superseded By | Status |
|---|---|---|
| AGENTS.md (Draft 1.0 references) | AGENTS.md (Version 1.0 ratified) | Updated in commit b1d72ae |
| AI_AGENT_GOVERNANCE.md (Draft 1.0 references) | AI_AGENT_GOVERNANCE.md (Version 1.0 ratified) | Updated in commit b1d72ae |
| CHARTER_COMPLIANCE_AUDIT.md ("Not yet ratified") | CURRENT_GOVERNANCE_STATE.md | Historical record preserved; not silently rewritten |
| CHARTER_RATIFICATION_PACKAGE.md (Draft 1.0) | CURRENT_GOVERNANCE_STATE.md | Historical record preserved; not silently rewritten |
| VERIFICATION_LOG.md (Draft 1.0 pending) | CURRENT_GOVERNANCE_STATE.md | Historical record preserved; not silently rewritten |

Historical records are preserved through dated supersession entries, not silently rewritten.

---

## 10. Unresolved Charter References

The ratified charter §10 "Related documents" references the following files that are currently **untracked** (absent from Git history):

- `docs/governance/KETRACOPY_SOURCE_STATUS.md`
- `docs/governance/KETRACOPY_INHERITANCE_MATRIX.md`
- `docs/governance/GOVERNANCE_CONFLICT_REGISTER.md`
- `docs/governance/README.md`

These references cannot be made self-contained without tracked inclusion of these documents. Inclusion is a separate owner decision (Execution 13A.1 Workstream E).

---

**End of Current Governance State**

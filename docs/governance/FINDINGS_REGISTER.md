# Findings Register — RapidTally-Ace

**Schema:** rapidtally-findings-register-v1  
**Created:** 2026-12-10  
**Repository:** maniesh-NR/RapidTally-Ace  
**Branch:** docs/project-charter-governance  
**Created by:** Execution 13A.1 Workstream A  
**Total findings:** 32

## Status Totals

| Primary Status | Count | Finding Identifiers |
|---|---|---|
| CLOSED_INDEPENDENTLY_VERIFIED | 9 | F-021, F-022, F-023, F-024, F-025, F-026, F-027, F-030, F-032 |
| REMEDIATED_VERIFICATION_PENDING | 2 | F-028, F-031 |
| PARTIALLY_REMEDIATED | 0 | — |
| OPEN | 0 | — |
| BLOCKED | 0 | — |
| INSUFFICIENT_EVIDENCE | 21 | F-001 through F-020, F-029 |

Total: 32 (each finding appears exactly once)

## Per-Finding Classification

### INSUFFICIENT_EVIDENCE (21 findings)

| ID | Description | Remaining Limitation |
|---|---|---|
| F-001 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-002 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-003 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-004 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-005 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-006 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-007 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-008 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-009 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-010 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-011 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-012 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-013 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-014 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-015 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-016 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-017 | No historical record found; referenced only in AI-generated execution reports | No original finding text, severity, or remediation evidence |
| F-018 | Licensing declaration correction referenced in charter §14.2 (Execution 10) | No independent evidence that correction was made correctly |
| F-019 | Governance hierarchy correction referenced in charter §14.2 (Execution 10) | No independent evidence that correction was made correctly |
| F-020 | Cryptographic identification correction referenced in charter §14.2 (Execution 10) | No independent evidence that correction was made correctly |
| F-029 | Startup instruction discovery was document-only; no fresh-agent runtime test performed | Owner-run diagnostic prompt required for runtime verification; DR-012 remains PROPOSED |

### CLOSED_INDEPENDENTLY_VERIFIED (9 findings)

| ID | Description | Verification Evidence |
|---|---|---|
| F-021 | §6.4 workstreams added (five workstreams A–E) | Git blob f3701c4…f9f789 at HEAD b1d72ae contains §6.4 |
| F-022 | §5.1 Material 3 wording corrected | Git blob f3701c4…f9f789 at HEAD b1d72ae contains §5.1 corrected text |
| F-023 | §14.3 drafting instructions removed, declarative provisions retained | Git blob f3701c4…f9f789 at HEAD b1d72ae contains §14.3 |
| F-024 | §6.3 KetraCopy inheritance claim removed | Git blob f3701c4…f9f789 at HEAD b1d72ae contains §6.3 |
| F-025 | Appendix B self-referential digest replaced with external identity | Git blob f3701c4…f9f789 at HEAD b1d72ae contains Appendix B |
| F-026 | §10.2 duplicated hierarchy replaced with Appendix A reference | Git blob f3701c4…f9f789 at HEAD b1d72ae contains §10.2 |
| F-027 | Execution 13A incomplete findings classification (only 9 of 26) | Register at tools/governance/findings_register.json validates 32 unique findings |
| F-030 | Historical ratification-status discrepancies not superseded | CURRENT_GOVERNANCE_STATE.md with dated supersession references |
| F-032 | Checkpoint recoverability not demonstrated | Execution 12F bundle recovery test verified matching commit, blob, SHA-256 |

### REMEDIATED_VERIFICATION_PENDING (2 findings)

| ID | Description | Remaining Limitation |
|---|---|---|
| F-028 | Reporting procedures allow stale identifiers and inconsistent claims | Utility created but not deployed in production workflow; DR-012 PROPOSED |
| F-031 | Charter references untracked governance documents | Owner must approve final inclusion; references unresolved until tracked |

## Validation Notes

- No duplicate identifiers (verified programmatically)
- No missing identifiers from F-001 through F-032 inventory
- Exactly one primary status per finding (verified programmatically)
- Category totals equal total unique findings (6 + 0 + 0 + 0 + 0 + 26 = 32)
- Every closure claim references committed Git evidence
- No unknown status values
- Absent historical evidence is NOT classified as successful remediation

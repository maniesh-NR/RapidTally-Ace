# RapidTally Ace — AI Agent Instructions

## Mandatory startup procedure

Before beginning any substantial work, complete steps 1–11:

1. **Identify the actual Git root and repository**
   - `git rev-parse --show-toplevel` — confirm repository root
   - `git rev-parse --git-dir` — confirm Git directory
   - Check for nested `.git` directories
   - `pwd` — confirm absolute working directory

2. **Identify the development line using provenance and Git evidence**
   - `git branch --show-current` — confirm current branch
   - `git rev-parse HEAD` — confirm actual HEAD SHA
   - Consult `docs/governance/DEVELOPMENT_LINES.md` to identify which development line(s) apply
   - Do not assume only one development line exists; line B (GLM sandbox) is registered as LAST KNOWN / CURRENT STATE NOT VERIFIED

3. **Detect unexpected environment changes or sandbox recycling**
   - `git status --porcelain=v1` — confirm working tree status
   - Compare HEAD and branch against known state
   - Report any discrepancy before proceeding

4. **Read PROJECT_CHARTER.md**
   - Confirm it is Version 1.0, ratified
   - Ratified provisions are binding within legal and licensing boundaries
   - G0 remains BLOCKED; ratification does not authorize G1 or Phase 1

5. **Read AI_AGENT_GOVERNANCE.md**
   - Located at `docs/governance/AI_AGENT_GOVERNANCE.md`
   - Follow all required behaviors for AI-assisted sessions

6. **Consult DEVELOPMENT_LINES.md**
   - Located at `docs/governance/DEVELOPMENT_LINES.md`
   - Identify which development line(s) apply to the current work

7. **Read CURRENT_GOVERNANCE_STATE.md**
   - Located at `docs/governance/CURRENT_GOVERNANCE_STATE.md`
   - Confirm current charter version, ratification status, and decision statuses
   - Obtain current repository identifiers directly from Git; do not rely on embedded HEAD values

8. **Consult DECISION_REGISTER.md**
   - Located at `docs/governance/DECISION_REGISTER.md`
   - Confirm no BLOCKED decision precludes the planned work
   - Confirm no PROPOSED decision is being treated as authorized

8. **Read applicable clean-room and compliance policies**
   - `docs/CLEANROOM.md` (v1.0, mandatory)
   - `docs/governance/CHARTER_COMPLIANCE_AUDIT.md`
   - `SECURITY.md` (repository root)

9. **Check the current roadmap and legal gate status**
   - `docs/ROADMAP.md` — G0 remains blocked; G1 and Phase 1 remain unauthorized
   - Confirm no gate has been silently advanced

10. **Confirm task authorization**
    - Verify the task falls within documented execution parameters
    - Verify the task does not modify application source code, dependencies, toolchains, or licenses
    - Verify the task does not weaken clean-room or security controls
    - Do not push changes without separate authorization

11. **Establish appropriate preservation checkpoints**
    - Before substantial work, create a preservation snapshot outside the volatile project directory
    - Compute SHA-256 hashes of all preserved artifacts
    - Store checkpoints in a persistent location, not a temporary directory
    - Verify artifacts by reading them back
    - Use `tools/governance/execution_report.py` to generate mechanically verified final evidence rather than manually copying historical identifiers

## Escalation

Escalate unresolved conflicts before substantive work:

- Unresolved charter provisions → `docs/governance/DECISION_REGISTER.md`
- Legal questions → `docs/legal/G0_LEGAL_QUESTIONS.md` (for counsel)
- Conflicts between documents → governance hierarchy (`PROJECT_CHARTER.md` §7)
- Cross-line conflicts → project owner for explicit decision

## Restrictions (always in force)

- **G0 remains blocked** - no G1 or Phase 1 implementation
- **Neither development line is authoritative** - do not designate line A or line B as authoritative
- **Repository reconciliation is unauthorized** - do not consolidate development histories
- **Cross-line implementation transfers are unauthorized** - do not transfer code between development lines
- **Remote publication requires separate authorization** - do not push, merge, publish, or release
- **Charter Version 1.0 is ratified** - ratified provisions bind within legal and licensing boundaries; ratification does not authorize G0, G1, Phase 1, or publication

## Repository paths

All paths in this document are relative to the repository root. Do not hardcode absolute Windows paths.

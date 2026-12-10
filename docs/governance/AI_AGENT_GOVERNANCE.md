# AI-Agent Governance Integration — RapidTally-Ace

## Purpose

Procedure ensuring future AI-assisted development sessions respect the RapidTally-Ace Project Charter — Version 1.0 (ratified), clean-room protocol, and all governance requirements. This document updates local AI-agent instructions where authorized, without overwriting existing valid instructions.

**Important:** This charter is Version 1.0, ratified by the project owner on 2026-12-10. Ratification does not authorize substantive work that was previously blocked, does not constitute legal clearance, and does not approve G0, G1, or Phase 1. G0 remains BLOCKED.

---

## Required behaviors for all future AI sessions

Before beginning any substantial work, an AI session must:

### 1. Identify the actual repository and development line

- Determine the absolute repository path and Git root (`git rev-parse --show-toplevel`)
- Confirm the current branch (`git branch --show-current`)
- Confirm the actual HEAD SHA (`git rev-parse HEAD`)
- Check for nested `.git` directories
- Consult `docs/governance/DEVELOPMENT_LINES.md` to identify which development line(s) apply
- Do not assume only one development line exists; line B (GLM sandbox) is registered as LAST KNOWN / CURRENT STATE NOT VERIFIED

### 2. Verify repository integrity

- Confirm working tree status (`git status --porcelain=v1`)
- Check staged, unstaged, and untracked changes
- Verify HEAD matches the expected reference
- Detect potential sandbox recycling by comparing against known state

### 3. Read applicable project governance

- `PROJECT_CHARTER.md` (Version 1.0 - ratified)
- `docs/governance/DEVELOPMENT_LINES.md`
- `docs/governance/DECISION_REGISTER.md`
- `docs/governance/CHARTER_COMPLIANCE_AUDIT.md`
- `docs/CLEANROOM.md` (v1.0, mandatory)
- `docs/ROADMAP.md` (line-specific roadmap)

Distinguish confirmed decisions from proposed provisions. The charter's confirmed jurisdiction (project-wide, both histories) is distinct from provisions awaiting ratification.

### 4. Check existing legal and clean-room restrictions

- G0 remains blocked — no G1/Phase 1 implementation
- No Intuit source code, decompiled binaries, SDK internals, or leaked material
- No real `.QBW`/`.QBB` files or customer data in commits, CI logs, issues, or screenshots
- Synthetic fixtures only for testing
- Clean-room protocol v1.0 is mandatory for every contributor
- AGPL-3.0-or-later license applies to line A; line B historical license is Apache-2.0 (licensing divergence unresolved)

### 5. Consult the decision register

- Review `docs/governance/DECISION_REGISTER.md` before acting
- Confirm no BLOCKED decision precludes the planned work
- Confirm no PROPOSED decision is being treated as authorized
- Record any new decisions in the register

### 6. Confirm task authorization

- Verify the task does not require owner authorization that has not been granted
- Do not push changes without separate authorization
- Do not publish releases
- Do not merge PR #2
- Do not designate either development line as authoritative
- Do not transfer implementation code between development lines
- Do not consolidate development lines

### 7. Establish the current authorized task scope

- Confirm the task falls within documented execution parameters
- Verify the task does not modify application source code, dependencies, or toolchains
- Verify the task does not change existing licenses
- Verify the task does not weaken clean-room or security controls

### 8. Establish preservation checkpoints

- Before substantial work, create a preservation snapshot outside the volatile project directory
- Compute SHA-256 hashes of all preserved artifacts
- Store checkpoints in a persistent location, not a temporary directory
- Verify artifacts by reading them back

### 9. Escalate unresolved conflicts

- Unresolved charter provisions → `docs/governance/DECISION_REGISTER.md`
- Legal questions → `docs/legal/G0_LEGAL_QUESTIONS.md` (for counsel)
- Conflicts between documents → governance hierarchy (`PROJECT_CHARTER.md` §7)
- Cross-line conflicts → project owner for explicit decision

### 10. Report evidence-based results

- Report actual verification results, not assumptions
- Distinguish documented procedures from demonstrated enforcement
- Do not claim compliance solely because documentation exists
- Do not claim actual runtime enforcement by an agent unless demonstrated

---

## What ratification does NOT authorize

A ratified charter (Version 1.0, ratified 2026-12-10) does NOT authorize:

- Substantive work that was previously blocked
- G1 or Phase 1 implementation
- Merging PR #2
- Marking G0 as approved or complete
- Changing licenses or dependencies
- Publishing releases
- Pushing without authorization
- Designating either development line as authoritative
- Transferring code between development lines
- Consolidating development histories

---

## Integration points

| Existing document | AI governance requirement |
|---|---|
| `docs/CLEANROOM.md` | Every AI session must be logged in `docs/evidence/` |
| `CONTRIBUTING.md` | Clean-room protocol read before writing QuickBooks-related code |
| `docs/ROADMAP.md` | G0 gate respected; no G1 work without counsel decision |
| `SECURITY.md` | No real accounting data in bug reports or issues |
| `docs/evidence/README.md` | Append-only entries; one file per entry; never edit/delete |
| `docs/governance/DEVELOPMENT_LINES.md` | Consult before acting; respect both development lines |
| `docs/governance/DECISION_REGISTER.md` | Check before acting; record new decisions |

---

## Environment-independent repository discovery

Since no AGENTS.md, CLAUDE.md, or project memory file exists in this repository, agents must discover repository identity using Git commands:

```bash
# Repository identity
git rev-parse --show-toplevel
git rev-parse --git-dir
git branch --show-current
git rev-parse HEAD

# Remote configuration (credentials redacted)
git remote -v

# Working tree state
git status --porcelain=v1
```

No absolute workspace path is assumed. The repository may exist at any path.

---

## Where to store this document

`docs/governance/AI_AGENT_GOVERNANCE.md` — read by all future AI-assisted sessions before substantial work.

---

## Portable governance-integration procedure for development line B

When the GLM sandbox environment (`/home/z/my-project/rapidtally-ace`) becomes accessible:

1. Copy `docs/governance/` to line B's workspace
2. Update `DEVELOPMENT_LINES.md` with line B's verified current state
3. Repeat the mandatory startup procedure (items 1–10 above) in line B's environment
4. Do not claim line B's startup mechanism has been modified or verified from the Windows workspace

**Status:** Not yet applied — line B environment not accessible from this workspace.

# Portable Governance Adoption Procedure — GLM Sandbox Development Line (dl-glm-sandbox)

## Purpose

Concise procedure for integrating governance documentation into the separate GLM sandbox development line (line B) during a separately authorized future execution.

This document is a proposal only. Do not transfer documents or implementation code into development line B during this execution.

## Historical identity (LAST KNOWN — CURRENT STATE NOT VERIFIED)

| Field | Value |
|---|---|
| Identifier | `dl-glm-sandbox` |
| Historical workspace | `/home/z/my-project/rapidtally-ace` (not accessible in this execution) |
| Historical HEAD | `6502747faad347d7861c091eea2b7ff5bf3bfefb` |
| Historical license | Apache-2.0 |
| Current license | NOT VERIFIED |
| Historical architecture | Single `rapidtally-ace` Rust crate |
| Current architecture | NOT VERIFIED |
| Historical G0 status | Open, not cleared |
| Current G0 status | NOT VERIFIED |
| Relationship to line A | Independent; no shared Git ancestry identified |

Do not assume the historical sandbox state remains current.

## Adoption procedure (for future authorized execution)

### Phase 1 — Repository identity and sandbox recovery

1. **Verify workspace identity**
   - Confirm absolute workspace path
   - Confirm Git root (`git rev-parse --show-toplevel`)
   - Confirm Git directory (`git rev-parse --git-dir`)
   - Check for nested `.git` directories
   - Confirm current branch and HEAD SHA

2. **Recover sandbox state**
   - Locate recovery bundles or preserved archives for line B
   - Verify bundle integrity (`git bundle verify`)
   - Restore to an isolated, non-nested location
   - Verify recovered HEAD matches last-known SHA `6502747faad347d7861c091eea2b7ff5bf3bfefb` or document any deviation

3. **Preserve verified state**
   - Create a preservation snapshot outside the volatile project directory
   - Compute SHA-256 hashes of all preserved artifacts
   - Record repository state, branches, HEAD, remotes, and working-tree status
   - Verify artifacts by read-back

### Phase 2 — Governance document discovery

1. **Copy governance documents**
   - Copy `docs/governance/` to line B's workspace
   - Include `DEVELOPMENT_LINES.md`, `DECISION_REGISTER.md`, `CHARTER_COMPLIANCE_AUDIT.md`, `PROJECT_WIDE_ROADMAP_PROPOSAL.md`, `AI_AGENT_GOVERNANCE.md`, `CHARTER_RATIFICATION_PACKAGE.md`, `VERIFICATION_LOG.md`, `EXECUTION_10_REMEDIATION_REGISTER.md`, `AGENTS.md`
   - Include `PROJECT_CHARTER.md` at repository root

2. **Update line B registry entry**
   - Replace "LAST KNOWN / CURRENT STATE NOT VERIFIED" with verified current state
   - Record current verified HEAD, license, architecture, capabilities, and G0 status
   - Update preservation status
   - Update verification limitations

### Phase 3 — Licensing and provenance review

1. **Document line B license**
   - Historical: Apache-2.0
   - Current: verify actual license file
   - Record licensing divergence from line A (AGPL-3.0-or-later)

2. **Provenance review**
   - Document source of line B code and documentation
   - Identify any shared or derived material between lines A and B
   - Record licensing compatibility findings for owner review

### Phase 4 — Environment-specific instruction mechanisms

1. **Identify supported agent instruction mechanism**
   - Check for AGENTS.md, CLAUDE.md, or project memory support in line B's environment
   - Create appropriate instruction file if supported
   - Use `docs/governance/AI_AGENT_GOVERNANCE.md` as the canonical governance source

2. **Implement mandatory startup procedure**
   - Require agents to verify repository identity, development line, clean-room restrictions, and decision register before substantive work
   - Include G0 blocked status and cross-line restrictions

### Phase 5 — Clean-room separation and G0 restrictions

1. **Confirm clean-room separation**
   - No Intuit source code, decompiled binaries, SDK internals, or leaked material
   - No real `.QBW`/`.QBB` files or customer accounting data
   - Synthetic fixtures only for testing

2. **Confirm G0 remains blocked**
   - G0 legal clearance not recorded for either line
   - No real-file experiments beyond trivial header sniffing
   - No G1 or Phase 1 implementation

### Phase 6 — Verification of successful adoption

1. **Verify all governance documents are present and readable**
2. **Verify line B registry entry reflects verified current state**
3. **Verify licensing divergence is documented**
4. **Verify G0 restrictions remain in force**
5. **Verify no code transfer between lines has occurred**

## Cross-line restrictions (always in force)

- Neither development line is authoritative
- No shared Git ancestry assumed without proof
- No code transfer between development lines
- No repository consolidation without explicit owner approval and 8-step review
- G0 remains blocked for both lines
- Clean-room protocol v1.0 applies to both lines

## Approval boundary

This procedure is a proposal for a separately authorized future execution. It does not authorize any modification to development line B artifacts during this execution.

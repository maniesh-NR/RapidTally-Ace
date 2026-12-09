# RapidTally-Ace Project Charter — Draft 1.0

## Document control

| Field | Value |
|---|---|
| Document | PROJECT_CHARTER.md |
| Version | Draft 1.0 |
| Status | Draft — pending full project-owner ratification |
| Governs | Entire RapidTally-Ace project (all repositories, branches, workspaces, histories, research materials, specifications, and verification evidence) |
| Supersedes | None (first consolidated charter draft) |
| Related documents | `docs/governance/DEVELOPMENT_LINES.md`, `docs/governance/CHARTER_COMPLIANCE_AUDIT.md`, `docs/governance/DECISION_REGISTER.md`, `docs/governance/PROJECT_WIDE_ROADMAP_PROPOSAL.md`, `docs/governance/CHARTER_RATIFICATION_PACKAGE.md`, `docs/governance/AI_AGENT_GOVERNANCE.md`, `docs/governance/VERIFICATION_LOG.md` |

---

## 1. Project identity and jurisdiction

RapidTally-Ace is a single overarching software project that may encompass multiple repositories, development histories, branches, workspaces, experimental implementations, and research environments.

This charter governs the entire project, including:

- The existing local RapidTally-Ace development history.
- The GitHub repository `maniesh-NR/RapidTally-Ace`.
- Associated branches, forks, and experimental implementations.
- Archived and recovered development histories.
- Research materials, specifications, and verification evidence.
- Future repositories and components established under the RapidTally-Ace project.
- All human contributors and AI-assisted development agents.

### Project-wide jurisdiction amendment (confirmed)

The project owner has confirmed that this charter governs the **entire RapidTally-Ace project, including both the existing local and GitHub development histories**. Neither development line has been designated authoritative.

Full Charter 1.0 ratification remains pending. This document is marked **Draft 1.0** until the project owner ratifies it.

---

## 2. Unified governance

All development lines shall follow the same approved project mission, engineering principles, clean-room requirements, quality standards, and decision-making procedures.

Individual development lines may retain different architectures, implementation strategies, and experimental objectives where explicitly documented.

---

## 3. Preservation of independent histories

Adoption of this charter does not:

- Establish either development history as authoritative.
- Authorize merging or rewriting repository histories.
- Resolve existing licensing differences.
- Authorize transferring code between development lines.
- Supersede existing legal or compliance restrictions.
- Constitute approval of G0 or any subsequent decision gate.

Both development histories must be preserved in their entirety until the project owner approves a documented reconciliation strategy.

---

## 4. Future consolidation

Any proposed consolidation must undergo:

1. Repository integrity and preservation verification.
2. Comparative technical assessment.
3. Licensing compatibility and provenance review.
4. Clean-room compliance assessment.
5. Identification of functionality that should be retained from each development line.
6. Development of a reversible consolidation or reconciliation strategy.
7. Explicit project owner approval.
8. Independent post-reconciliation verification.

---

## 5. Confirmed owner decisions

The following decisions are confirmed by explicit project-owner authorization:

| Decision | Description | Authority | Status |
|---|---|---|---|
| Project-wide charter jurisdiction | Charter governs the entire RapidTally-Ace project, including both local and GitHub development histories | Project owner | CONFIRMED |
| Preservation of both development histories | Both histories must be preserved in entirety until a documented reconciliation strategy is approved | Project owner | CONFIRMED |
| G0 remains blocked | G0 legal clearance is required before any experiment on real `.QBW`/`.QBB` files beyond trivial header sniffing | Project owner (via roadmap gate) | CONFIRMED |
| No G1/Phase 1 implementation | No G1 or Phase 1 work may begin without a recorded G0 decision | Project owner | CONFIRMED |
| License AGPL-3.0-or-later | Project code and docs licensed under GNU AGPL v3.0 or later | Project owner | CONFIRMED |
| Clean-room protocol v1.0 | `docs/CLEANROOM.md` v1.0 is mandatory for every contributor | Project owner | CONFIRMED |
| PR #2 remains open | PR #2 (docs/g0-legal-review-preparation) is a documentation-only proposal; it does not merge any PR | Project owner | CONFIRMED |

---

## 6. Proposed provisions (not yet ratified)

The following provisions are proposed in Draft 1.0 and remain pending ratification:

- A Ketracopy-style governance framework for decision-making.
- A project-wide development-line registry (`docs/governance/DEVELOPMENT_LINES.md`).
- A charter compliance audit (`docs/governance/CHARTER_COMPLIANCE_AUDIT.md`).
- A project-wide roadmap alignment proposal (`docs/governance/PROJECT_WIDE_ROADMAP_PROPOSAL.md`).
- A governance decision register (`docs/governance/DECISION_REGISTER.md`).
- AI-agent governance procedures.

**None of these proposed provisions authorizes substantive work that was previously blocked.** In particular, they do not constitute approval of G0, G1, or Phase 1.

---

## 7. Governance hierarchy

The following hierarchy governs decision-making, from highest to lowest authority:

1. **Project owner** — explicit owner decisions are final.
2. **Approved charter provisions** — once ratified, bind all development lines.
3. **Applicable legal and licensing restrictions** — cannot be overridden by charter or roadmap amendments.
4. **Clean-room and compliance policies** — `docs/CLEANROOM.md` v1.0 and related policies.
5. **Architecture and technical decision records** — documented technical decisions.
6. **Project-wide roadmap and decision gates** — `docs/ROADMAP.md` and any project-wide roadmap.
7. **Development-line-specific roadmaps** — per-line planning documents.
8. **Execution plans and task instructions** — per-execution directives.
9. **Implementation and verification evidence** — test results, CI runs, evidence-log entries.

### Conflict escalation

When documents conflict:

1. Identify the conflicting provisions and the documents they appear in.
2. Apply the governance hierarchy above — higher-authority documents prevail.
3. If the conflict cannot be resolved by hierarchy, escalate to the project owner for an explicit decision.
4. No existing requirement may be silently removed during conflict resolution.
5. All conflicts and their resolutions must be recorded in the decision register.

---

## 8. Version history and amendment procedures

### Version history

| Version | Date | Description | Author |
|---|---|---|---|
| Draft 1.0 | 2026-12-09 | Initial consolidated charter draft; incorporates project-wide jurisdiction amendment | Execution 8 (AI-assisted), under project-owner direction |

### Amendment procedures

1. Any contributor may propose an amendment.
2. Amendments must be documented in writing, identifying the provision being changed and the rationale.
3. Amendments that affect legal obligations, licensing, clean-room controls, or decision gates require explicit project-owner approval.
4. Amendments cannot override applicable legal and licensing restrictions.
5. Amendments cannot remove existing requirements without explicit owner authorization.
6. Ratified amendments increment the charter version and are recorded in this version-history table.

---

## 9. Ratification status

**This charter is Draft 1.0.** It is not ratified. Full Charter 1.0 ratification requires:

1. Project-owner review of the consolidated charter and all governance documents.
2. Explicit owner authorization of charter jurisdiction and confirmed decisions.
3. Resolution or documented deferral of outstanding decisions (see `docs/governance/DECISION_REGISTER.md`).
4. Owner sign-off recorded in the decision register.

Until ratification, this document governs process only; it does not resolve legal restrictions, licensing divergence, or repository divergence, and it does not authorize any previously blocked work.

# RapidTally-Ace Project Charter — Version 1.0

## Document control

| Field | Value |
|---|---|
| Document | PROJECT_CHARTER.md |
| Version | 1.0 |
| Status | Ratified |
| Governs | Entire RapidTally-Ace project (all repositories, branches, workspaces, histories, research materials, specifications, and verification evidence) |
| Supersedes | Nine-section PROJECT_CHARTER.md (Execution 8/10), preserved in Git history and preservation checkpoints |
| Related documents | `docs/governance/DEVELOPMENT_LINES.md`, `docs/governance/CHARTER_COMPLIANCE_AUDIT.md`, `docs/governance/DECISION_REGISTER.md`, `docs/governance/PROJECT_WIDE_ROADMAP_PROPOSAL.md`, `docs/governance/CHARTER_RATIFICATION_PACKAGE.md`, `docs/governance/AI_AGENT_GOVERNANCE.md`, `docs/governance/VERIFICATION_LOG.md`, `docs/governance/EXECUTION_10_REMEDIATION_REGISTER.md`, `docs/governance/GLM_SANDBOX_ADOPTION.md`, `docs/governance/PRESERVATION_REDUNDANCY.md`, `docs/governance/KETRACOPY_SOURCE_STATUS.md`, `docs/governance/KETRACOPY_INHERITANCE_MATRIX.md` |

**Source reconstruction note:** The authoritative KetraCopy Project Charter — Draft 1.0 was not recovered (see `docs/governance/KETRACOPY_SOURCE_STATUS.md`). No provision is represented as verified inheritance from that unavailable document. The restored charter below reconstructs the originally proposed eighteen-section structure from the available draft at `docs/governance/RAPIDTALLY_ACE_PROJECT_CHARTER_DRAFT_1_0.md`, integrated with the governance provisions of the earlier nine-section PROJECT_CHARTER.md. Where exact original text is unavailable, provisions are reconstructed proposals and are explicitly labeled as such.

**Drafting is not adoption.** This charter does not approve G0, G1, Phase 1, real-file experiments, roadmap status changes, code transfer, commits, pushes, merges, releases, or publication.

---

## 1. Project identity, vision, and success

### 1.1 Purpose and intended users

RapidTally-Ace is an independent, clean-room accounting project for individuals and small businesses that want durable local ownership of their accounting data. Its interoperability objective is to read and, in authorized future phases, export data from legally owned Intuit QuickBooks Desktop `.QBW` and `.QBB` files without requiring proprietary lock-in.

RapidTally-Ace is not affiliated with, endorsed by, or sponsored by Intuit Inc. QuickBooks is a trademark of Intuit Inc.

### 1.2 Long-term vision

Provide a maintainable, cross-platform accounting suite that combines:

- Correct, explainable accounting behavior and reversible data handling.
- Independent, clean-room interoperability based only on permitted evidence.
- Local-first privacy, explicit protection against data loss, and recoverable operation.
- Original accessible user experiences rather than copied trade dress.
- Reproducible builds, honest platform declarations, and durable project evidence.

### 1.3 Core objectives

1. Preserve user data and never silently modify original QuickBooks files.
2. Establish a legally reviewed, evidence-led read path before semantic implementation.
3. Deliver accounting capabilities only through the approved roadmap and verified specifications.
4. Provide useful open exports, initially CSV/QIF as recorded in the existing roadmap.
5. Maintain resource efficiency and the existing Windows 7 compatibility objective without equating build artifacts with runtime proof.
6. Preserve all development histories and their provenance unless the owner approves a documented reconciliation.

### 1.4 Definitions of success

Success is demonstrated, not inferred from document existence or feature count.

| Area | Evidence required for success |
|---|---|
| Legal readiness | Applicable written G0 decision and maintainer record, with conditions mapped to the affected stage. No unresolved legal uncertainty is described as a legal conclusion. |
| Read-path fidelity | The existing G1 target of at least 95% across a legally obtained ground-truth corpus, with corpus provenance, scoring method, error classes, and independent report defined before measurement. |
| Accounting correctness | Approved specifications, golden cases, invariants, regression evidence, and independent review appropriate to each capability. |
| Data integrity | No unintended source mutation, deterministic failure behavior, recovery testing, and no unexplained loss or corruption. |
| Privacy and clean room | No prohibited source material or real customer accounting data in Git, CI logs, issues, screenshots, or preservation packages; complete AI/research provenance. |
| Compatibility | Claims tied to exact file/version/platform evidence. Build success alone is not runtime compatibility. |
| Recoverability | Preservation manifests verify by independent read-back, and recovery instructions identify repository identity, remaining work, and non-nested restoration. |
| Governance | Required decisions and acceptance evidence are recorded before stage completion; owner ratification is explicit. |

No success criterion in this table is declared achieved by this draft.

---

## 2. Scope, compatibility objectives, and non-goals

### 2.1 Current implemented scope

The reviewed line-A repository contains the Phase-0 structural probe and release scaffolding. It performs signature/marker inspection, candidate page-size analysis, entropy mapping, a limited hex dump, and low-confidence heuristic classification. It does **not** parse or export accounting transactions, accounts, customers, vendors, invoices, payments, journals, or ledgers.

All reviewed tests use synthetic fixtures. Illustrative probe output is not a verified QuickBooks parse.

### 2.2 Planned scope, subject to gates

- G0: qualified legal review and a recorded decision.
- G1: verified page/catalog read-path fidelity on legally obtained samples after G0.
- Phase 1: chart of accounts, journal entry, general ledger, trial balance, and CSV/QIF export.
- Phases 2-4: original desktop/mobile shells, backup read path, multi-currency, packaging, and hardening as separately authorized.

### 2.3 Explicit non-goals unless separately approved

- QuickBooks write support, database repair, or modification of originals.
- Circumvention, decompilation, disassembly, non-public SDK use, leaked material, or copied Intuit expression.
- Real customer data in the repository or public diagnostics.
- Claiming QuickBooks accounting compatibility, legal clearance, or platform support without evidence.
- Automatic consolidation, history rewriting, code transfer, license harmonization, or designation of an authoritative development line.
- Feature expansion to satisfy schedule, convenience, or a drafting milestone.

### 2.4 Compatibility objective

The long-term objective is evidence-based QuickBooks Desktop interoperability. The current state is a structural probe only. The future G1 fidelity target is not a current compatibility claim.

---

## 3. Foundational engineering principles

1. **Correctness before expansion.** New behavior requires a specification, acceptance criteria, and evidence before dependent work begins.
2. **Data integrity first.** Prefer read-only operation, explicit backups, bounded writes, atomic replacement where relevant, deterministic failure, and tested recovery.
3. **Security and privacy by design.** Minimize collection and exposure, keep accounting data local by default, exclude secrets, and treat unexpected writes/network activity as high-priority defects.
4. **Reliability and recoverability.** Interruptions, malformed input, resource limits, and partial completion must fail safely and leave a documented recovery path.
5. **Maintainable modular architecture.** Separate format knowledge, accounting semantics, interfaces, and platform integration; avoid hidden coupling and unnecessary architectural layers.
6. **Resource efficiency.** Bound memory and input sizes, measure performance against reproducible baselines, and avoid unsupported optimization claims.
7. **Accessibility and usability.** Original information architecture must be reviewed for keyboard operation, readability, error comprehension, accessibility, and platform conventions before user-facing acceptance.
8. **Evidence-based decisions.** Distinguish Observed, Inferred, Unknown, Contradicted, and NOT TESTED where useful. Do not turn a bounded search into global proof.
9. **Dependency restraint.** Preserve the Phase-0 zero-third-party-Rust-dependency posture unless an approved ADR establishes need, provenance, licensing, maintenance cost, and verification impact.
10. **Toolchain and platform honesty.** Changes to Rust 1.77.2, Qt, Android API/ABI, packaging, or supported-platform claims require explicit review rather than incidental upgrades.

---

## 4. Legal and clean-room governance

### 4.1 G0 is binding

G0 remains a hard prerequisite. Preparatory legal documents are not legal advice, clearance, or approval. Only the recorded process involving an appropriately qualified legal reviewer and the maintainer can change G0 status.

Until then, the following remain blocked:

- Experiments on real `.QBW`/`.QBB` files beyond the existing trivial-header-sniffing boundary.
- G1 and semantic account/transaction/customer/vendor/ledger/invoice/payment parsing.
- Accounting-data extraction, conversion, or export.
- Write support, repair, or modification of QuickBooks files.
- Any weakening of the clean-room methodology.

Roadmap editing, owner silence, technical feasibility, or charter ratification cannot bypass these restrictions.

### 4.2 Permitted activities within current scope

- Governance, planning, legal-review preparation, and documentation that does not introduce new format knowledge.
- Public-documentation review and synthetic, independently generated test fixtures within the existing clean-room protocol.
- Maintenance and verification of existing Phase-0 behavior without real-file experimentation or semantic expansion.
- Preservation, recovery, licensing review, and evidence organization.

An activity not clearly permitted is escalated, not assumed allowed.

### 4.3 Source and material-channel separation

`docs/CLEANROOM.md` controls permitted and tainted sources. Research observations and implementation specifications remain separate dated artifacts. Implementation tasks cite permitted specifications, not raw research. Every AI session is logged in `docs/evidence/` with inputs, work, changed files, validation, and limitations.

No Intuit source code, decompiled/disassembled binaries, non-public SDK internals, leaked specifications, or contaminated derivative analysis may inform implementation. A person or session exposed to tainted material follows the recorded quarantine/re-entry process rather than self-declaring eligibility.

### 4.4 Evidence, privacy, and incidents

- Real `.QBW`/`.QBB` files and real customer accounting data are never committed or attached to public diagnostics.
- Evidence entries are append-only and cite hashes rather than real data.
- Suspected contamination, accidental real-data publication, or loss of provenance suspends the affected work and follows `docs/CLEANROOM.md` and `SECURITY.md`.
- Historical evidence is corrected by attribution and supersession, not concealed.

### 4.5 Intellectual property and licensing

Line A is recorded as AGPL-3.0-or-later (`LICENSE`, `Cargo.toml` SPDX `AGPL-3.0-or-later`). OpenQBW is prior-art reading only unless a separately approved reuse plan preserves its Apache-2.0 license and NOTICE obligations. Logo, AI attribution, trademark, and third-party notices remain accurate.

Line B is recorded only as historically Apache-2.0, with current state NOT VERIFIED (see `docs/governance/KETRACOPY_SOURCE_STATUS.md` and `docs/governance/DEVELOPMENT_LINES.md`). The licensing divergence between line A and line B is unresolved; charter adoption does not change either line's license, and no assumption of license compatibility may be made.

---

## 5. Platform and compatibility strategy

Support claims distinguish **intended**, **implemented in build/release configuration**, **tested**, and **officially declared for a release**. A released artifact is not proof of runtime behavior on every named OS version.

| Platform objective | Implemented/release evidence reviewed | Test/support boundary for this charter |
|---|---|---|
| QuickBooks Desktop `.QBW`/`.QBB` | Phase-0 structural probe; low-confidence heuristics | Verified accounting read compatibility: **NOT TESTED / not implemented**. G1 is future and G0-blocked. |
| Windows 7 SP1+ x86/x64 | Pinned Rust/static-CRT configuration and named release artifacts | Windows 7 runtime: **NOT TESTED** in reviewed evidence. CI on Windows 2022 is not Windows 7 proof. |
| Later Windows versions | Windows CI build/test history and release artifacts | Support declarations must identify tested Windows version and artifact; not every later release is independently tested. |
| macOS Catalina+ Intel; macOS 11+ universal | Build/release configuration and ad-hoc-signed artifacts | Catalina and universal-runtime behavior: **NOT TESTED** beyond recorded CI environment. Gatekeeper limitations remain disclosed. |
| Linux Mint/Debian/Ubuntu and other x86_64 Linux | Ubuntu CI, static musl, `.deb`, and Flatpak build configuration | Other distributions/desktop editions: **NOT TESTED** unless separately evidenced. "Any distro" is not an unconditional guarantee. |
| Android 8.0/API 26+ armv7/arm64 | Cross-build validation artifacts containing CLI/JNI components | On-device runtime: **NOT TESTED** in reviewed evidence. No user-facing Android app or official app-support claim in Phase 0. |

Future platform acceptance requires exact OS/architecture, toolchain, artifact hash, test environment, result, limitations, and independent verification. Platform support may be declared only for the capability actually tested.

### 5.1 Technical direction

**Shared Rust core.** The project is built as a Rust workspace using Rust 1.77.2 as the pinned toolchain. Qt 5.15 is the designated desktop application direction; Kotlin and Jetpack Compose are the Android application direction. Original Material 3-inspired interfaces are intended future designs rather than currently implemented interfaces. These interfaces must not copy Intuit assets or trade dress. External dependencies are minimized.

**Verified current implementations.** The current implementation includes the Phase-0 structural probe (format marker scanning, candidate page-size analysis, Shannon entropy mapping, hex dump, heuristic classification, minimal C ABI) and release scaffolding.

**Proposed future architecture.** Future architecture decisions require documented justification, compatibility analysis, and appropriate owner approval before implementation.

**No authoritative development line.** Neither development line has been designated authoritative. Technical direction reflects the current local workspace state only; it does not override or supersede the separate GLM sandbox line or its independent technical trajectory.

---

## 6. Development lifecycle

### 6.1 Hierarchy

**Project → Phase → Stage → Execution → Task**

- **Project:** RapidTally-Ace and its approved long-term objectives.
- **Phase:** A coherent product/governance outcome such as Phase 0 or Phase 1.
- **Stage:** A gated unit within or across phases, such as G0 or G1.
- **Execution:** One authorized, preservation-enabled work session with explicit inputs and outputs.
- **Task:** A checkable atomic action within an execution.

A lower-level completion claim cannot imply completion of a higher level.

### 6.2 Required stage contract

Every phase/stage/execution record must define:

| Element | Requirement |
|---|---|
| Entry criteria | Prior gate/approvals, repository identity, legal status, required specifications, accessible dependencies, and preservation checkpoint. |
| Exit criteria | Objective measurable outcomes and all blocking conditions resolved or explicitly escalated. |
| Deliverables | Named documents, specifications, evidence, implementation artifacts where authorized, and preservation manifest. |
| Dependencies | Legal, technical, data, owner, platform, and cross-development-line dependencies with responsible authority. |
| Acceptance criteria | Measurable correctness, fidelity, integrity, usability, performance, and documentation requirements as applicable. |
| Verification | Commands/review methods, environment, expected/actual results, independent verification, and reproducible evidence. |
| Stop conditions | Gate failure, legal uncertainty, contamination, data-loss risk, unresolved conflict, missing source/provenance, unrecoverable preservation, or unauthorized scope. |
| Escalation | Named owner, counsel, maintainer, security, or technical authority and the exact decision/evidence required to resume. |

### 6.3 Gate rules

- No stage starts without its required prior approval and entry evidence.
- No stage completes on narrative alone; artifacts and verification must exist and be readable.
- Substantive technical stages require independent review appropriate to their risk. A proposed multi-perspective review framework may include Red Team, Auditor and Strategist roles, with documented evidence and findings. A blocking finding suspends progression until appropriately resolved and verified. This framework is a RapidTally-Ace governance proposal and is not represented as verified inheritance from the unavailable KetraCopy charter.
- G0 is decided through its legal process, never by an AI panel.
- Environmental limits are recorded as NOT TESTED or BLOCKED, not silently converted to PASS.
- Administrative roadmap edits do not change legal or technical authorization.

### 6.4 Proposed project-wide workstreams

**Workstream A — Research and Technical Reconnaissance**

Responsibilities:

- Permitted technical research.
- Evidence management.
- Reproducible observations.
- Hypothesis evaluation.
- Approved technical specifications.
- Feasibility assessment.

Deliverables: research reports, evidence records, specifications and feasibility assessments.

**Workstream B — Core Engine and Compatibility**

Responsibilities:

- File identification and format readers.
- Data extraction within legally approved scope.
- Parser and reader correctness.
- Interoperability.
- Compatibility validation.

Deliverables: core libraries, parsers, tests and compatibility reports.

**Workstream C — Accounting Functionality**

Responsibilities:

- Chart of accounts.
- Journal entries.
- General ledger.
- Trial balance.
- Financial statements.
- Transaction management.
- Accounting correctness, monetary precision and financial invariants.

Deliverables: accounting engine, transaction-management capabilities, reports and verification evidence.

**Workstream D — User Applications and Platform Support**

Responsibilities:

- Command-line interface.
- Original desktop application.
- Android application.
- Shared core functionality.
- Accessibility.
- Cross-platform consistency.

Deliverables: applications, packages, platform acceptance reports and user documentation.

**Workstream E — Quality, Security and Project Infrastructure**

Responsibilities:

- Testing.
- CI/CD.
- Independent verification.
- Legal and clean-room compliance.
- Security.
- Backup and recovery.
- Release verification.
- Technical debt and risk management.

Deliverables: infrastructure, audits, verification reports, release documentation and recovery records.

**Workstream organization remains a proposed organizational framework.** It does not replace existing approved line-specific roadmaps, reorder legal or technical gates, or authorize blocked work. Operational adoption remains subject to applicable owner decisions.

### 6.5 Proposed overarching development stages

| Stage | Objective | Acceptance milestone |
|---|---|---|
| 0 | Foundation and infrastructure | Verified development foundation and applicable Phase-0 release |
| 1 | Legal clearance and research readiness | Recorded G0 clearance and associated conditions |
| 2 | File-format understanding and compatibility | Independently verified G1 report |
| 3 | Accounting engine vertical slice | Verified approved accounting capabilities |
| 4 | Desktop and mobile applications | Applicable platform acceptance tests |
| 5 | Hardening and public release | Approved release acceptance requirements satisfied |

**The workstream organization and overarching stages are proposed organizational frameworks.** They do not replace existing approved line-specific roadmaps, reorder legal or technical gates, or authorize blocked work. Operational adoption remains subject to applicable owner decisions.

---

## 7. Decision-making and governance

### 7.1 Owner authority

The owner ratifies the charter, approves product direction and substantive scope, selects or rejects reconciliation strategies, accepts explicitly identified non-legal project risks, and records approvals in the decision register. Owner authority does not create legal clearance or permit representation of unknown facts as verified.

### 7.2 Agent authority and limitations

Agents may perform only the authorized execution scope, preserve evidence, propose decisions, and report uncertainty. Agents must not:

- Infer owner approval from silence, convenience, prior proposals, or technical feasibility.
- Ratify their own charter, approve G0, expand scope, accept material risk, or waive a gate.
- Commit, push, merge, publish, deploy, release, rewrite history, or consolidate development lines without separate explicit authorization.
- Modify binding decisions silently or delete historical evidence.

### 7.3 Architectural and governance decision records

An ADR or decision-register entry is required for architecture/toolchain changes, new dependencies, supported-platform changes, data-format evolution, legal/clean-room changes, scope expansion, development-line reconciliation, and material exceptions. Each records context, options, decision, authority, evidence, consequences, verification, and rollback/reconsideration conditions.

### 7.4 Scope, risk, exception, and waiver procedures

- **Scope change:** written proposal, impact/dependency/legal review, owner approval, and roadmap/decision updates before work.
- **Risk acceptance:** exact residual risk, affected users/data, evidence, alternatives, duration, controls, and authorized owner acceptance. Legal approval cannot be replaced by generic risk acceptance.
- **Exception/waiver:** identify the rule, authority permitted to waive it, bounded scope/time, compensating controls, verification, and expiration. G0 and non-waivable legal/privacy restrictions remain binding.
- **Conflict resolution:** preserve both texts, register the conflict, apply the precedence in §10, and escalate unresolved authority or evidence questions. Never resolve conflict by silent deletion.
- **Suspension:** stop on missing authority, source/provenance failure, contamination, data-loss/security risk, failed preservation, material contradiction, or inability to verify a critical claim.

---

## 8. Quality assurance and evidence

### 8.1 Required verification coverage

Apply each relevant category at the stage where it becomes applicable; blocked categories remain NOT TESTED or BLOCKED rather than fabricated passes.

| Category | Minimum expectation |
|---|---|
| Unit testing | Boundary, malformed input, invariants, error codes, and deterministic synthetic fixtures. |
| Integration testing | Real interfaces between format, accounting, CLI/UI, platform, and export components as introduced. |
| Regression testing | Fixed defects receive durable reproducers; prior critical suites remain green or failures are explained without weakening tests. |
| Compatibility testing | Exact QuickBooks sample/version and OS/architecture matrix after G0, with provenance and measured results. |
| Data-integrity testing | Source immutability, round trips where applicable, corruption/truncation handling, deterministic failures, and no silent data loss. |
| Security testing | Secrets/data scanning, dependency/provenance review, unsafe input/resource tests, and unexpected write/network checks. |
| Performance testing | Reproducible corpus, environment, baseline, resource bounds, and measured deltas; no unsupported absolute claims. |
| Failure-recovery testing | Interrupted execution, partial output, missing files/tools, checkpoint read-back, and documented restoration. |
| Independent verification | Reviewer/process separate from the claim author where risk warrants, with findings and unresolved limitations recorded. |
| Reproducible evidence | Commands, inputs/provenance, environment, expected/actual results, logs, hashes, and durable paths sufficient for independent repetition. |

### 8.2 Status vocabulary

- **PASS:** The stated criterion was executed/verified and met in the recorded scope.
- **FAIL:** The criterion was executed/verified and not met; preserve output and cause classification honestly.
- **BLOCKED:** A required precondition prevents execution or progression.
- **NOT TESTED:** No verification was performed; no result is implied.
- **INSUFFICIENT EVIDENCE:** Available material cannot support the requested conclusion, including global absence, independence, compatibility, or legal clearance.

A green build does not make every quality category PASS. A documented environmental limitation does not make a missing test PASS.

---

## 9. Sandbox resilience and preservation

Every substantial execution must be interruption-tolerant.

### 9.1 Checkpoint procedure

1. Verify repository root, nested-repository risk, branch, HEAD, sanitized remote, and tracked/untracked status.
2. Create an **early** checkpoint before the first project edit and additional checkpoints at significant milestones and final handoff.
3. Preserve all tracked and untracked non-ignored work, relevant ignored research where lawful and necessary, staged/unstaged diffs, status/log/branch state, research evidence, execution state, and remaining work.
4. Exclude credentials, real accounting data, prohibited material, and secrets. Never treat preservation as permission to publish.
5. Store checkpoints outside the volatile working tree where possible and avoid temporary-only locations for the sole durable copy.
6. Generate SHA-256 and byte sizes for preserved artifacts; do not rely on a self-written manifest without read-back.
7. Independently read artifacts back and verify hashes, sizes, recovery instructions, and execution state.
8. Record exact non-nested recovery steps and the next unauthorized/remaining actions. A checkpoint is not owner approval.

### 9.2 Recycling and nested Git loss

After interruption, do not assume Git commands target the intended repository. Re-run root/prefix/remote/HEAD checks before writing. If `.git` disappears, an outer repository may capture commands. If a tree is damaged, inspect status and diffs before staging; never use blind `git add -A` as recovery.

Restore working content into an empty, non-nested location, verify the preservation manifest, and reconstruct Git metadata only under authorized recovery instructions. Preserve all development lines and do not assume shared ancestry.

---

## 10. Documentation and evidence governance

### 10.1 Authoritative locations

| Record | Location |
|---|---|
| Project charter | `PROJECT_CHARTER.md` (draft until ratified) |
| Roadmap | `docs/ROADMAP.md`; project-wide proposal remains separate until approved |
| Project/development-line memory | `docs/governance/DEVELOPMENT_LINES.md` and dated execution records; no separate current project-memory file is presumed |
| Decisions/ADRs | `docs/governance/DECISION_REGISTER.md` and future named ADRs |
| Research and AI-session evidence | `docs/evidence/` append-only |
| Legal assessment | `docs/legal/`; only a recorded qualified decision changes G0 |
| Risk and governance conflicts | `docs/governance/GOVERNANCE_CONFLICT_REGISTER.md` plus decision register |
| Execution reports | `docs/evidence/` and applicable `docs/governance/` proposals |
| Verification reports | `docs/governance/CHARTER_COMPLIANCE_AUDIT.md` and future stage-specific records |
| Preservation manifests | External preservation root recorded in the applicable execution/verification report |

### 10.2 Precedence and conflict resolution

For execution purposes, the single canonical governance hierarchy is defined in Appendix A. All conflict-resolution questions are resolved by reference to that appendix.

A more specific binding restriction controls over a general convenience provision. Unresolved conflicts go to the conflict register and owner/counsel as appropriate. Existing evidence-log entries are never edited; other historical errors receive dated corrections and supersession trails.

---

## 11. Release governance

A release requires:

- Explicit owner/maintainer authorization and all applicable legal/stage gates.
- Green required CI and independent release-readiness review on the exact release commit.
- SemVer with phase labels; tag version matches workspace metadata and release notes.
- Platform declarations limited to tested capabilities, with NOT TESTED items and known issues disclosed.
- Reproducible/pinned build procedure, dependency provenance, artifact inventory, and independent rebuild or documented reproduction limits.
- `SHA256SUMS.txt` or equivalent verification for every artifact, plus license/NOTICE inclusion.
- No release-blocking data loss, corruption, security, legal, privacy, or truthful-compatibility defects.
- Rollback/recovery procedure, prior-artifact availability, and a verified way to communicate and remediate a defective release.

The release workflow's build/publish success is not independent release approval. Manual-dispatch behavior, action pinning, signing, runtime coverage, and reproducibility limitations must be reviewed before future readiness claims rather than assumed resolved.

---

## 12. Long-term maintenance

- Review dependencies, toolchain, CI actions, licenses, and security advisories on a recorded cadence and before releases; updates require regression evidence and an ADR for material changes.
- Maintain a technical-debt register with evidence, impact, owner decision, and closure verification; do not hide debt by reclassification.
- Preserve backward compatibility or document versioned migration, refusal behavior, and rollback. Never silently change accounting semantics or data formats.
- Version data formats and specifications, test old/new boundaries, and retain provenance for ground-truth changes.
- Keep charter, roadmap, decisions, evidence, platform declarations, and recovery instructions synchronized with observed reality.
- Revisit architecture at stage transitions to control duplication, coupling, dependency growth, and development-line divergence.
- Plan sustainability through documented ownership, reproducible builds, accessible preservation, security reporting, and the ability to recover without a single sandbox or individual.

---

## 13. Development lines and future consolidation

`docs/governance/DEVELOPMENT_LINES.md` records line A and line B. The Windows working copy and GitHub remote are one line; the GLM sandbox is a separate historical line whose current state is NOT VERIFIED. Neither is designated authoritative, and no shared ancestry is assumed without proof.

Adoption does not merge histories, resolve licensing, transfer code, or choose a line. Any consolidation requires preservation, comparative technical assessment, licensing/provenance and clean-room review, retained-function analysis, a reversible strategy, explicit owner approval, and independent post-reconciliation verification.

---

## 14. Amendment and ratification

### 14.1 Amendments

Proposed amendments identify affected provisions, rationale, legal/governance impact, evidence, and verification. Legal, licensing, clean-room, gate, scope, or platform changes require explicit owner approval and any additional counsel/technical review. Amendments cannot conceal prior errors or remove binding requirements silently.

### 14.2 Version history

| Version | Date | Record |
|---|---|---|
| Draft 1.0 — Execution 8 | 2026-12-09 | Initial consolidated charter draft; incorporates project-wide jurisdiction decisions; later audit findings remain preserved. |
| Draft 1.0 — Execution 10 | 2026-12-09 | Development-line, compliance, preservation, verification, and startup-instruction corrections; external commits `c9429f6e2ec7463d271052db681ced39f70303ec` and `a7ab4424e19f40796f93d62a3e9e00a466364fc6`. |
| Draft 1.0 — restored consolidated draft | 2026-12-09 | Restores eighteen-section substantive coverage from `docs/governance/RAPIDTALLY_ACE_PROJECT_CHARTER_DRAFT_1_0.md`, integrates governance provisions from the earlier nine-section draft, corrects licensing declaration (F-018), governance hierarchy (F-019), and cryptographic identification (F-020). KetraCopy Draft 1.0 inheritance remains BLOCKED because the source was not recovered. |
| Draft 1.0 — Execution 12E corrections | 2026-12-09 | Executes owner-authorized final charter corrections F-021 through F-026: §5.1 technical direction wording, §6.3 Red Team/Auditor/Strategist terminology restored, §10.2 hierarchy replaced by Appendix A reference, §14.2 version history, §14.3 reference baseline and ratification declarative provisions, §18 outstanding decisions. Commits: 49ea6dbac7b8d6c2d6ae75dc6c6a6aa1113a32dc, 4362bb01169ccfe313cf242545e9145345abe4c8. |
| Version 1.0 — Ratified | 2026-12-10 | Formal Charter 1.0 ratification recorded per owner authorization of Execution 12F (2026-12-10). DR-001 CONFIRMED; DR-008 CONFIRMED. Charter applies project-wide to both development histories; neither line designated authoritative. All existing legal, clean-room, licensing and publication restrictions remain in force. G0 remains BLOCKED. |

### 14.3 Reference baseline and ratification

The RapidTally-Ace charter is a standalone reconstructed project charter informed by documented project requirements and governance proposals.

The original KetraCopy Project Charter — Draft 1.0 was not recovered. No provision is represented as verified inheritance from that unavailable document.

The project owner has explicitly adopted the standalone RapidTally-Ace charter as an alternative governance baseline without recovering the original KetraCopy document.

Formal ratification is governed by §17.2 and requires:

- Explicit approval of the exact complete charter.
- Recording the actual ratification date.
- Recording DR-008 as CONFIRMED only following approval.
- Documented deferral of unresolved non-blocking decisions.
- Preservation of the reviewed draft's identity and approval evidence.

The unavailable KetraCopy source is a disclosed provenance limitation, not an unconditional ratification blocker.

---

## 15. Project Risks

Maintain a risk register addressing:

- Legal uncertainty.
- Clean-room contamination.
- Incorrect format assumptions.
- Accounting inaccuracies.
- Platform incompatibilities.
- Legacy-platform security and maintenance limitations.
- Architectural complexity.
- AI-generated errors.
- Repository loss.
- Licensing divergence.
- Uncontrolled scope expansion.

For individual risks, record severity, mitigation, evidence, and status.

---

## 16. Decision-Making Authority

The owner is responsible for approving:

- Mission and scope.
- Technical direction.
- Project governance.
- Roadmaps.
- Architecture changes.
- Repository governance.
- Release authorization.

The owner's authority is subject to applicable law, binding contractual obligations, licensing requirements, and existing legal-clearance procedures.

Independent reviewers provide assessments but do not assume ownership.

Required legal clearance must come through the applicable qualified legal-review process.

---

## 17. Charter Approval and Amendment

### 17.1 Approval

Once ratified, the charter becomes the governing project document within applicable legal and licensing boundaries.

Conflicts must be documented and resolved explicitly.

Amendments require:

- Written proposal.
- Rationale.
- Impact assessment.
- Appropriate owner approval.
- Version update.
- Change history.

No substantive charter amendment may be silently introduced.

### 17.2 Ratification prerequisites

Before Charter 1.0 may be ratified:

1. The owner reviews and explicitly approves the complete charter text.
2. DR-008 (Full Charter 1.0 ratification) is recorded as CONFIRMED in `docs/governance/DECISION_REGISTER.md`.
3. The ratification date is recorded in the version-history table (§14.2).
4. Outstanding decisions required for ratification are resolved or explicitly deferred (see `docs/governance/DECISION_REGISTER.md`).

Ratification does not:

- Approve G0 (remains blocked).
- Authorize G1 or Phase 1 implementation.
- Approve the proposed technical roadmap.
- Reconcile licensing divergence (DR-005 remains PENDING).
- Authorize repository consolidation.
- Authorize cross-line code transfer.
- Authorize remote publication.
- Authorize release.

---

## 18. Outstanding Maintainer Decisions

The following decisions remain unresolved, deferred, or blocked as applicable. Ratification does not approve them.

- DR-004: Authoritative development-line selection — PENDING.
- DR-005: Licensing divergence — PENDING.
- DR-006: Reconciliation strategy — PENDING.
- DR-007: G0 legal clearance — BLOCKED.
- DR-009: Project-wide roadmap approval — PENDING.
- DR-010: Workstream approval — PENDING.
- DR-011: Development-stage approval — PENDING (blocked by G0).
- DR-012: Operational AI-agent governance adoption — PROPOSED.
- F-016: Independent backup replication — pending owner action.
- Remote publication authorization — pending owner action.

DR-008 (Full Charter 1.0 ratification) is CONFIRMED and no longer appears as pending.

Ratification does not automatically authorize technical implementation, code transfer, license reconciliation, repository consolidation, publication, or release.

---

## Appendix A: Governance hierarchy (corrected)

For execution purposes, the precedence order is:

1. Applicable law and binding contractual and licensing obligations; no generic decision substitutes for required counsel.
2. Explicit project-owner decisions within those obligations.
3. Ratified charter provisions.
4. Mandatory clean-room, security, and compliance policies (`docs/CLEANROOM.md`, `SECURITY.md`, and related policies).
5. Approved architecture and technical decision records.
6. Approved project-wide roadmap and decision gates (`docs/ROADMAP.md` and any project-wide roadmap).
7. Development-line-specific roadmaps (per-line planning documents).
8. Authorized execution plans and task instructions (per-execution directives).
9. Implementation and verification evidence (test results, CI runs, evidence-log entries), which can disprove claims but does not itself authorize work.

Evidence cannot be overridden by an instruction or authority declaring an unsupported result. Owner decisions cannot substitute for required legal clearance. No conflict-resolution mechanism may silently remove mandatory existing restrictions.

---

## Appendix B — Document identity and ratification verification

Each reviewed charter revision must have an external identity record containing:

- Git commit identifier.
- Git blob object identifier and object hash algorithm.
- SHA-256 digest of the exact committed charter bytes.
- Byte and line counts.
- SHA-256 digest of any exported review copy.
- Export or line-ending transformation details, where applicable.

The external identity record and preservation manifest must be independently readable and verifiable.

Before ratification, verify the exact reviewed draft against its recorded identity.

After explicit owner approval, modify only authorized ratification metadata and related status references. Verify the complete diff and confirm that substantive approved provisions have not changed.

Record the ratified document's new identity externally, preserving both the approved draft and the ratified version.

Document hashes and Git blob identifiers are expected to change when document bytes change. They must not be embedded self-referentially as the document's own current digest.

---

**End of charter — Draft 1.0 (restored consolidated draft)**

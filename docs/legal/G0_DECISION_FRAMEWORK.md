# G0 Decision Framework

> **Status of this document:** preparatory material for a qualified legal
> reviewer. It is **not legal advice, not legal clearance, and not evidence
> of approval**. G0 remains blocked until an appropriately qualified legal
> reviewer provides and the maintainer records a decision.

## Possible outcomes

| Outcome | Meaning for the roadmap |
|---------|-------------------------|
| **Approved** | Specified activities may proceed under documented conditions. G1 (verified page parser on legally obtained samples) and Phase 1 (accounts/journal/ledger/trial balance, CSV/QIF export) may proceed per `docs/ROADMAP.md`. |
| **Approved with restrictions** | Proceed only within explicitly defined boundaries (e.g., read-only on legally owned files, no write/repair, specific testing-material conditions, separate research/implementation channels, expanded evidence logging). Any boundary crosses into a new G0 review. |
| **More information required** | Remain at current scope (trivial file sniffing and structural inspection only) until outstanding questions in `G0_LEGAL_QUESTIONS.md` are answered and any missing evidence in `G0_EVIDENCE_CHECKLIST.md` is supplied. G1 stays blocked. |
| **Not approved** | Do not proceed with the proposed activities. The project remains at Phase 0 structural inspection only; G1 and Phase 1 remain blocked indefinitely or until the legal position changes. |

## Conditions for proceeding (illustrative, to be refined by counsel)

If G0 is approved or approved with restrictions, likely conditions include:

- Clean-room protocol remains in force and is not weakened (`docs/CLEANROOM.md`).
- No real `.QBW`/`.QBB` files beyond those counsel explicitly permits;
  testing uses synthetic fixtures unless counsel authorizes otherwise.
- Evidence log entries are appended for every format-related session and
  observation, citing sample hashes only — never real customer data.
- Research and implementation material channels remain separate per
  `docs/CLEANROOM.md` §2.
- AI-assisted work continues to be logged per `docs/CLEANROOM.md` §2.3.
- No Intuit source code, SDK internals, decompiled/disassembled material, or
  leaked specifications are used.
- Distribution disclaimers (no affiliation with Intuit; "QuickBooks" is a
  trademark of Intuit Inc.) remain accurate.

## Activities prohibited until G0 approval

All of the following remain blocked until an appropriately qualified legal
reviewer provides a decision and the maintainer records it:

- Any experiment on real `.QBW`/`.QBB` files beyond trivial header sniffing
  (`docs/ROADMAP.md` G0 gate).
- Implementation of transaction/account/customer/vendor/ledger/invoice/payment
  parsing.
- Data extraction, conversion, or export of accounting data.
- Write support, database repair, or modification of QuickBooks files.
- Any change to the clean-room methodology that would weaken it.

## Relationship between G0 and G1

G0 is a hard precondition for G1. Per `docs/ROADMAP.md`: "G0 memorandum
approved" is the exit gate for the legal-opinion phase; G1 ("verified page
parser ... fidelity report") may not begin until G0 is approved. No G1 work
has been started, and none may start without a recorded G0 decision.

## Who decides

The legal reviewer determines the actual outcome. The maintainer records the
decision in the repository. This framework assigns no approval status.

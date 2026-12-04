# G0 Legal Questions for Qualified Counsel

> **Status of this document:** preparatory material for a qualified legal
> reviewer. It is **not legal advice, not legal clearance, and not evidence
> of approval**. G0 remains blocked until an appropriately qualified legal
> reviewer provides and the maintainer records a decision.
>
> All answers must come from counsel. Where jurisdiction matters, state the
> jurisdiction relied upon and identify materially different regimes.

## Context

RapidTally Ace is an independent, clean-room project seeking interoperability
with Intuit QuickBooks Desktop database files (`.QBW` / `.QBB`). Current scope
is purely structural (signatures, page-size candidates, entropy, hex dump);
semantic accounting-data parsing, extraction, export, conversion, and write
support are proposed future functionality awaiting G0.

## 1. Reverse engineering and interoperability

1.1 In each relevant jurisdiction, which forms of file-format investigation of
a user's own legally obtained `.QBW`/`.QBB` files are legally permissible
without Intuit's permission? E.g., observing signatures, headers, metadata,
page structure, and entropy?

1.2 What activities may be undertaken for the purpose of interoperability
with a lawfully acquired program/file format? Are there limits on the nature
of information that may be derived (structure vs. semantics)?

1.3 Are there restrictions on analyzing file structures, signatures, headers,
or metadata that go beyond copyright (e.g., contract, anti-circumvention,
computer fraud)?

1.4 What additional restrictions apply when moving from structural inspection
to semantic parsing (identifying accounts, transactions, amounts)?

1.5 Does black-box analysis of files the user owns (no decompilation, no
disassembly, no Intuit SDK) carry materially different legal risk than
source-level reverse engineering? Under which doctrines (e.g., fair use,
interoperability exception, decompilation for interoperability)?

## 2. Copyright and trade secrets

2.1 Which elements of a proprietary file format may be protected (e.g.,
selection/arrangement of data structures, specific field meanings, bit
layouts, header magic values)?

2.2 What is the legally significant distinction between independently
developed interoperability code and reproduction of protected implementation
details? At what point does documentation of an observation become a
derivative work?

2.3 What information must not be copied or incorporated into the project
(e.g., Intuit source code, SDK internals, decompiled/disassembled output,
leaked specifications)?

2.4 What precautions should be taken when documenting observations (dated
evidence log, hashes, hypotheses, validations, clean-room separation)?

2.5 Is describing or publishing structural observations about a format (e.g.,
"this offset contains a page-size candidate") itself restricted?

## 3. Clean-room methodology

3.1 Is the current methodology in `docs/CLEANROOM.md` sufficient to support
an abstraction-filtration / independent-development defense? What controls
are missing?

3.2 Should research (specification authoring) and implementation be performed
by separate individuals (or separate AI-material channels)? Is the current
single-AI-assisted model adequate, or should material channels be separated?

3.3 What documentation is required to demonstrate independent development if
challenged? Is the append-only evidence log in `docs/evidence/` adequate in
form and content?

3.4 How should AI-assisted research and coding be treated? Does AI output
change the provenance analysis? Should AI inputs/session logs be retained as
they are today?

3.5 What additional controls should be introduced before moving beyond
structural inspection (e.g., written specs derived from permitted sources
only, no sharing of research notes with implementers)?

3.6 How should potentially contaminated information (anyone exposed to Intuit
source/SDK/decompiled material) be handled per `docs/CLEANROOM.md` §2.2 /
§8? Is the incident procedure adequate?

## 4. Testing materials

4.1 Can synthetic files be used to test independently developed structures
without creating legal exposure? Are there constraints on how synthetic
fixtures are derived?

4.2 Under what conditions may genuine `.QBW`/`.QBB` files be used for
testing? Is ownership by the project owner sufficient? Does the QuickBooks
EULA or license agreement impose restrictions?

4.3 What restrictions apply to customer-provided files (privacy,
confidentiality, contractual)?

4.4 Are there additional privacy/data-protection considerations when handling
a user's accounting data locally (no network, read-only)?

4.5 Does committing test outputs or sample hashes (never real files) create
any risk?

## 5. Distribution and interoperability

5.1 What restrictions apply to distributing the software (source and binaries)
under AGPL-3.0-or-later combined with interoperability-derived knowledge?

5.2 Could the project create trademark, branding, or implied-affiliation
concerns given its stated compatibility goal with QuickBooks? Are current
disclaimers (`NOTICE.md`, README, `SECURITY.md`) sufficient?

5.3 Are there restrictions on compatibility claims (e.g., "reads QuickBooks
files", "QuickBooks-compatible")?

5.4 What additional considerations apply to distributing binaries for
Windows, Linux, macOS, and Android (export controls, app-store terms, signed
binary requirements)?

5.5 Does distributing an ad-hoc-signed (not Developer ID-signed) macOS
binary create any distinct legal or platform-policy issue?

## 6. Future functionality

For each proposed capability, what legal conditions must be satisfied before
implementation:

6.1 Read-only accounting-data extraction (chart of accounts, journal entries,
general ledger, trial balance).

6.2 Transaction and account parsing.

6.3 Data export and conversion (CSV/QIF).

6.4 Write support, database repair, or modification of QuickBooks files
(currently only a question, not a committed feature).

6.5 `.QBB` backup read path (Phase 4).

## 7. Jurisdiction

7.1 Which jurisdictions should be considered based on maintainer location,
contributor locations, intended user locations, and distribution locations?

7.2 Are there materially different interoperability or reverse-engineering
exceptions between those jurisdictions?

7.3 Does distribution across multiple jurisdictions introduce additional
risks, and if so, how should the project scope or documentation adapt?

## 8. G0 outcome (to be determined by counsel)

Which G0 outcome applies (per `G0_DECISION_FRAMEWORK.md`): approved /
approved with restrictions / more information required / not approved — and
for which activities? Counsel determines; this repository assigns no status.

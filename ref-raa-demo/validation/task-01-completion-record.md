# Task 01 — Execution and Completion Record

| Field | Value |
|---|---|
| Task | Task 01 — Business Problem, Intent and Value Model |
| Project | AI-Native Customer Onboarding Application |
| Record status | COMPLETED — READY FOR HUMAN REVIEW (not approved) |
| Executed | 2026-10-31 |
| Executed by | Claude Code (AI-assisted). No human review or approval has taken place yet. |
| Validation evidence | `validation/task-01-validation-report.md` |

> **Approval gate.** Completing this task does **not** mean the business case is approved. Every artifact is **DRAFT**. No stakeholder approval or external confirmation has been obtained or implied. Task 02 must not start without explicit human approval.

---

## 1. Execution log

| # | Stage | Status | Notes |
|---|---|---|---|
| 1 | Workspace verification | COMPLETED | Evidence in §2. |
| 2 | Business discovery and analysis | COMPLETED | BIZ-001 §2.3 covers all 11 business areas. |
| 3 | Problem and intent definition | COMPLETED | BIZ-001 §3 – §7. |
| 4 | Stakeholders, objectives, KPIs | COMPLETED | BIZ-003 (20 stakeholders), BIZ-004 (8 objectives, 25 KPIs). |
| 5 | Customer onboarding journey | COMPLETED | BIZ-006 plus 2 Mermaid diagrams. Current state is PROVISIONAL / ILLUSTRATIVE. |
| 6 | AI opportunity assessment | COMPLETED | BIZ-007: 13 activities assessed, 9 AI opportunities, 5 rejected or deferred uses. |
| 7 | Scope, assumptions, constraints, risks | COMPLETED | BIZ-008, BIZ-005. |
| 8 | Business case consolidation | COMPLETED (methodology only) | BIZ-002. No monetary values, by design (CON-006). |
| 9 | Validation | COMPLETED with stated limitations | 87 automated checks, all PASS. No Mermaid renderer available (see validation report §2.2). |

## 2. Stage 1 — Workspace verification evidence

- Working directory: `C:\Users\LBALASURIYA\Documents\2026\ai-native-customer-onboarding-banking`
- Contents before work: empty (no files, no hidden files).
- Git: `git rev-parse --show-toplevel` → `fatal: not a git repository (or any of the parent directories)`. The directory is not inside any repository. No repository was initialised (not authorised).
- The directory was created 2026-10-31. It is a sibling of other unrelated project folders and is not nested inside a previous project. No files outside this directory were read or modified.
- The directory itself is the project root, so no nested `ai-native-customer-onboarding/` folder was created.
- Helper scripts used for validation (a YAML/traceability validator and a BIZ-006 diagram-embedding script) were kept in the session scratchpad, outside the project, so that no source code entered the project (CON-007).

## 3. Deliverables

| Artifact | Path | Status |
|---|---|---|
| Project README | `README.md` | DRAFT |
| Business context and problem statement | `docs/business/BIZ-001-business-context-and-problem-statement.md` | DRAFT |
| Business case and value model | `docs/business/BIZ-002-business-case-and-value-model.md` | DRAFT |
| Stakeholder register | `docs/business/BIZ-003-stakeholder-register.yaml` | DRAFT |
| Objectives and KPI catalogue | `docs/business/BIZ-004-business-objectives-and-kpi-catalogue.yaml` | DRAFT |
| Assumptions, constraints and risks (plus hypotheses, dependencies, decisions, questions) | `docs/business/BIZ-005-assumptions-constraints-and-risks.yaml` | DRAFT |
| Customer onboarding journey | `docs/business/BIZ-006-customer-onboarding-journey.md` | DRAFT |
| AI opportunity assessment | `docs/business/BIZ-007-ai-opportunity-assessment.yaml` | DRAFT |
| Scope and boundaries | `docs/business/BIZ-008-scope-and-boundaries.yaml` | DRAFT |
| Current-state journey diagram | `docs/diagrams/current-state-journey.mmd` | DRAFT — PROVISIONAL |
| Future-state journey diagram | `docs/diagrams/proposed-future-state-journey.mmd` | DRAFT — PROPOSED |
| Validation report | `validation/task-01-validation-report.md` | Final for this execution |
| This record | `validation/task-01-completion-record.md` | Final for this execution |

## 4. Acceptance criteria status

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Business context documented | MET | BIZ-001 §2 |
| 2 | Business problem clearly articulated | MET (draft) | BIZ-001 §3; BP-001 – BP-008 |
| 3 | Business intent and value proposition defined | MET (draft) | BIZ-001 §5 – §7 |
| 4 | Stakeholders identified | MET (draft) | BIZ-003; STK-001 – STK-020 |
| 5 | Business objectives documented | MET (draft) | BIZ-004; BO-001 – BO-008 |
| 6 | KPIs and measurement approaches established | MET; baselines and targets NOT established (by design) | BIZ-004; KPI-001 – KPI-025 |
| 7 | Customer onboarding journey modelled | MET; current state is provisional | BIZ-006 and diagrams |
| 8 | AI opportunities assessed | MET (draft) | BIZ-007; AI-001 – AI-009 |
| 9 | Initial scope and boundaries documented | MET (draft) | BIZ-008; SCP-IN, SCP-OUT, AIB |
| 10 | Assumptions, constraints, risks, dependencies registered | MET | BIZ-005 |
| 11 | Structured artifacts created | MET | 5 YAML, 3 Markdown business documents, 2 Mermaid diagrams |
| 12 | Validation completed or limitations reported | MET with limitation | Validation report; no Mermaid renderer |
| 13 | Outstanding decisions clearly identified | MET | §5 below |
| 14 | Readiness for Task 2 assessed | MET | §7 below |

## 5. Outstanding items

### 5.1 Open decisions

| ID | Decision | Owner | Blocks business-case approval? |
|---|---|---|---|
| DEC-001 | Target jurisdiction(s) | STK-001 | Yes |
| DEC-002 | Initial customer segment and eligible customer types | STK-001 | Yes |
| DEC-003 | Initial product scope | STK-015 | Yes |
| DEC-004 | Channels in scope | STK-002 | Yes |
| DEC-005 | Human approval matrix; any rules-only approval path | STK-002 | No (needed before detailed design) |
| DEC-006 | Permissibility of AI assistance in screening alert review | STK-008 | No (AI-004 is held until decided) |
| DEC-007 | AI risk appetite and classification of AI-001 – AI-009 | STK-010 | Yes |
| DEC-008 | Build vs buy vs reuse (later task) | STK-014 | No |
| DEC-009 | KPI definitions, baseline period and targets | STK-001 | Yes |
| DEC-010 | Risk-rating methodology ownership and change governance | STK-007 | No |
| DEC-011 | Data residency and hosting constraints for AI processing | STK-012 | No (needed before AI service selection) |
| DEC-012 | Conditional activation permissibility (default: not permitted) | STK-007 | No |
| DEC-013 | Business case approval authority and evaluation method | STK-001 | Yes |

### 5.2 Questions to answer before final business-case approval

Questions marked **blocking** must be answered before approval. The others must be answered before detailed design.

| ID | Question (summary) | Directed to | Blocking |
|---|---|---|---|
| OQ-001 | Confirmed sponsor and owner; endorsement of vision, intent and problem statement | STK-001 | **Yes** |
| OQ-002 | Applicable regulatory obligations in the target jurisdiction | STK-007, STK-017 | **Yes** |
| OQ-003 | Bank data confirming BP-001 – BP-008 and their relative severity | STK-002, STK-018 | **Yes** |
| OQ-004 | Accepted identity and supporting documents | STK-007 | No |
| OQ-005 | Governance structure and RACI confirmation | STK-001 | **Yes** |
| OQ-006 | Existence of a model risk / AI governance framework and classification scheme | STK-010, STK-009 | **Yes** |
| OQ-007 | Identity verification and screening providers and their capabilities | STK-014, STK-008 | No |
| OQ-008 | Volumes, channel mix and seasonality | STK-018 | **Yes** |
| OQ-009 | Current exception categories, ownership and SLAs | STK-002, STK-006 | No |
| OQ-010 | Availability of customer research | STK-002, STK-015 | No |
| OQ-011 | Record-retention requirements for evidence and AI logs | STK-007, STK-012 | No |
| OQ-012 | Approved financial parameters | STK-001 | **Yes** |
| OQ-013 | Use and consent basis of biometric verification | STK-012, STK-008 | No |
| OQ-014 | Approved communication channels and templates | STK-002 | No |
| OQ-015 | Onboarding fraud experience and current fraud controls | STK-008 | No |
| OQ-016 | Overlapping transformation programmes | STK-014, STK-001 | No |

### 5.3 Assumptions awaiting validation

All 14 assumptions are unvalidated. Those PENDING_EXTERNAL_CONFIRMATION are ASM-001 (individual retail segment), ASM-007 (documented CDD policy and risk methodology), ASM-009 (bank permits AI use) and ASM-013 (legal acceptability of electronic onboarding). The others are NOT_VALIDATED: ASM-002, ASM-003, ASM-004, ASM-005, ASM-006, ASM-008, ASM-010, ASM-011, ASM-012 and ASM-014. Details are in BIZ-005.

### 5.4 Confirmation required by party

| Confirming party | Items |
|---|---|
| Business owner / sponsor (STK-001, STK-002) | BP-001 – BP-008, vision and intent, BO-001 – BO-008, KPI definitions, scope (BIZ-008), DEC-002 – DEC-005, DEC-009, DEC-013 |
| Banking domain / operations (STK-005, STK-006, STK-015) | Current-state journey (BIZ-006), HYP-001 – HYP-008, exception taxonomy (OQ-009) |
| Compliance and financial crime (STK-007, STK-008) | DEC-001, OQ-002, CDD and screening treatment (JS-07, JS-08), AIB-003, DEC-006, DEC-010, DEC-012 |
| AI governance, risk, privacy, security (STK-009 – STK-012) | BIZ-007, AIB-001 – AIB-010, DEC-007, DEC-011, risk ratings in BIZ-005 |
| Regulatory | No direct engagement. All regulatory matters go through Compliance (STK-007). |

## 6. Issues encountered during execution

| # | Issue | Resolution |
|---|---|---|
| 1 | BIZ-004 YAML failed to parse because a list item began with a quoted word followed by plain text. | Rewrote the item as a plain scalar. Re-validated: PASS. |
| 2 | AI-007 listed JS-11 as a stage, but the activity assessment ACT-11 did not reference it. | Added AI-007 (context only) to ACT-11 with an explicit rationale. Re-validated: PASS. |
| 3 | Mermaid text-style edge labels containing hyphens (e.g. `-- re-capture needed -->`) were ambiguous. | Converted all edge labels to `-->\|label\|` syntax. Regenerated BIZ-006 so it embeds the diagram sources verbatim. |
| 4 | The oversight text for AI-004 and AI-007 did not say explicitly that the decision-maker is human. | Reworded to "authorised human reviewer". |

## 7. Readiness recommendation for Task 02

**Recommendation: CONDITIONALLY READY.** Task 02 (capability modelling) can start once a human reviewer has:

1. reviewed BIZ-001, BIZ-007 and BIZ-008 and accepted them as the **working baseline**, even though they remain unapproved;
2. accepted the provisional working assumptions for DEC-002 (individual retail), DEC-003 (deposit products) and DEC-004 (channels), or replaced them; and
3. confirmed that the AI and automation boundaries AIB-001 – AIB-010 are binding design principles.

Task 02 outputs will inherit every PENDING_EXTERNAL_CONFIRMATION item. **Final business-case approval remains blocked** by the blocking questions in §5.2 and the blocking decisions in §5.1.

**Status: STOPPED. Awaiting explicit human approval before proceeding to Task 02.**

---

## Addendum A — 2026-11-02 Task 01 baseline update (PCR-010 – PCR-016, HRD-004)

> The sections above are the **original 2026-10-31 completion snapshot** and have not been changed. This addendum records the controlled baseline update of 2026-11-02 only. It does not approve the business case or change any artifact status (all Task 01 artifacts remain DRAFT).

### A.1 Authority and scope

| Item | Value |
|---|---|
| Decision record | GOV-001 HRD-004 (also HRD-002 and HRD-003 for the jurisdiction decision) |
| Accepted and applied | PCR-010 (BIZ-001), PCR-011 (BIZ-002), PCR-012 (BIZ-003), PCR-013 (BIZ-005), PCR-014 (BIZ-008), PCR-015 (this addendum and the validation report addendum), PCR-016 (README, CLAUDE.md) |
| Rejected | PCR-017 (BIZ-006 disclaimer). The journey is already generic and illustrative. BIZ-006 is unchanged. |
| Not changed | BIZ-004, BIZ-006, BIZ-007, all diagrams, all Task 02 artifacts and Task 02 validation files |
| Evidence | Before and after SHA-256 hashes for each file in GOV-002; validator output in `task-01-validation-report.md` Addendum A |

### A.2 Project context after the update

| Attribute | Position | Reference |
|---|---|---|
| Jurisdiction | Sri Lanka | DEC-001 DECIDED (HRD-002) |
| Primary banking regulator | Central Bank of Sri Lanka (CBSL) | HRD-002; BIZ-003 STK-020 |
| Institution model | Generic licensed banking institution | CON-001 |
| Specific bank | Not selected | CON-001 |
| Licence category | Unresolved: LCB or LSB | OQ-017 (open) |
| Initial customer segment | Individual retail customers, provisional | ASM-001 PENDING_EXTERNAL_CONFIRMATION |

No CBSL or other regulatory instrument has been reviewed or validated. No compliance claim is made.

### A.3 Changes to outstanding items

These rows supersede the matching rows in §5 for current status. The original rows above are kept as the 2026-10-31 record.

| ID | Change | Status now | Blocks business-case approval? |
|---|---|---|---|
| DEC-001 | Decided: Sri Lanka, primary regulator CBSL (HRD-002, PCR-007) | DECIDED | No longer blocking |
| OQ-002 | Reworded for Sri Lanka (PCR-007); research areas added (PCR-013). Areas are not confirmed applicability. | OPEN | **Yes** |
| OQ-017 | New: LCB or LSB licence category for the hypothetical institution (PCR-013) | OPEN | **Yes** |
| CON-001 | Restated for the generic Sri Lankan institution; previous statement kept in `history` | Active | — |
| ASM-013 | "target jurisdiction" became "Sri Lanka"; previous statement kept in `history` | PENDING_EXTERNAL_CONFIRMATION | — |
| RSK-005 | Reworded for Sri Lanka and licence category; build gate now on OQ-002 and OQ-017 | OPEN | — |

Confirming parties for OQ-017: STK-001, STK-007, STK-017. Regulatory: there is still no direct engagement. All regulatory matters go through Compliance (STK-007).

### A.4 Known limitations and deferred items

| # | Item | Decision |
|---|---|---|
| R-1 | The Task 02 validator (`validate_task02.py`) fails 4 checks. These come from historical validation assumptions hard-coded at Task 02 completion, which no longer hold after the approved commit 3342890 (PCR-007 – PCR-009) and this update. They are **not** Task 01 content defects. | DEFERRED (HRD-004). Validator not modified. |
| R-2 | Both validators are stored outside the repository, in a temporary session scratchpad of the 2026-10-31 session (`.../4552d70e-.../scratchpad/`). Operating-system temp cleanup could delete them, which limits reproducibility. | DEFERRED (HRD-004). Not moved into the repo. |
| R-6 | Task 02 references needing review: ARC-001 BAP-08 cites CON-001, whose wording has changed. ARC-001 (BC-01.04 rationale) and ARC-008 (DEC-001 effect line) say content depends on DEC-001, which should now point to OQ-002 and OQ-017. | Recorded for the future Task 02 review. No Task 02 change. |

### A.5 Status

**Task 01:** accepted working baseline (HRD-001), updated under HRD-004. Business case **not** approved.
**Task 02:** awaiting human review. **Task 03 – 15:** not authorised.

**Status: STOPPED. Awaiting human review of the 2026-11-02 baseline update.**

---

## Addendum B — 2026-11-07 Task 01 artifact updates made during Task 02 source implementation (HRD-008, AUTH-018)

> Everything above this addendum, including Addendum A, is unchanged. This addendum records changes to two Task 01 artifacts that were made under GOV-001 AUTH-018 to implement accepted Task 02 change proposals. It does not change any Task 01 decision, assumption, risk or open item, and it is not a formal approval of the business case.

### B.1 Authority

| Item | Reference |
|---|---|
| Human decisions | GOV-001 HRD-008 (2026-11-06) |
| Implementation authorisation | GOV-001 AUTH-018 (2026-11-07) |
| Change records | GOV-002 PCR-001, PCR-003, PCR-006 and PCR-032 |

### B.2 Changes

| Artifact | Change | PCR | SHA-256 before | SHA-256 after |
|---|---|---|---|---|
| `docs/business/BIZ-008-scope-and-boundaries.yaml` | `document.notes`: navigational note that CAP-001 to CAP-013 are refined in ARC-002, with the crosswalk in ARC-006 §5. CAP identifiers are kept. | PCR-001 | `ab3ce443304a448432f62bf7d32e4ade720dd1d505bbe8f8c469ac81e034c6f9` | `84bf1ea84bfe31cf7b3abcf6cad227653d57a4462892b0be1c2f837a043388aa` |
| same | CAP-003 `supports_objectives`: BO-001 added, giving [BO-001, BO-002, BO-003, BO-005]. | PCR-006 | `84bf1ea84bfe31cf7b3abcf6cad227653d57a4462892b0be1c2f837a043388aa` | `d5b37994a0758c955a69f8972be634d5d1e340593e9de330e9d2befb30dcdec7` |
| `docs/business/BIZ-005-assumptions-constraints-and-risks.yaml` | `document.notes`: navigational reference to the separate Task 02 register ARC-008. No entry added, merged, duplicated or renumbered. | PCR-003 | `19c247c2dc478ae22a03492aa7c5c300c0a31d97d06b96ac9bb9bab9c2cfa3fb` | `7439266b7c56cb3c265084467cdb13533af7fce99ed28650f07bb2362dabe537` |
| same | `document.notes`: definition of `blocks_approval` (formal business-case approval only). The `blocks_approval` values of the Task 01 open questions are unchanged. | PCR-032 | `7439266b7c56cb3c265084467cdb13533af7fce99ed28650f07bb2362dabe537` | `ba00c1efc7aedfdf69d49695c3be483d2fa567cf7071e4e8d5df01f98dbe9a1c` |

No other Task 01 artifact changed. BIZ-007 is byte-identical: the additional capability mapping proposed by PCR-005 is deferred.

### B.3 Effect on outstanding items

None. All open decisions, open questions and unvalidated assumptions listed in §5 and Addendum A keep their statuses.

### B.4 Status

**Status: STOPPED. The changes are not committed. Task 02 is not approved. Task 03 – 15 are not authorised.**

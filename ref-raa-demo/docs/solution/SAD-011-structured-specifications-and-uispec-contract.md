# SAD-011 — Structured Specifications and UISpec Contract

| Attribute | Value |
|---|---|
| Document ID | SAD-011 |
| Version | 0.1.0 |
| Status | DRAFT — for human review. Not VALIDATED or APPROVED (README §3). |
| Date | 2026-11-30 |
| Authority | Task 06 analysis and proposed specification design under AUTH-034 (decision HRD-021). Files authorised by the reviewer on 2026-11-30 ("explicitly allows them"; option "SAD-011 md + SAD-012 yaml"), recorded as HRD-022 and AUTH-035 in GOV-001. |
| Baseline | `main` at `4e9a21f`, plus the uncommitted HRD-021 / AUTH-034 entries in GOV-001 |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Proposed reviewers | STK-002, STK-007, STK-008, STK-010, STK-012, STK-014 (proposed only; not confirmed) |
| Knowledge classification | Working specification structure and UISpec contract. No UI library, framework, schema language, vendor, model, protocol, database or hosting is selected. No field list, threshold, outcome category, approval limit, retention period, template text or regulatory obligation is defined. |
| Companion | SAD-012 (structured catalogue). Inputs: SAD-010, OPS-002 to OPS-007, ARC-004, ARC-005, BIZ-004, BIZ-007, BIZ-008, SAD-004 |

**Session label.** "Task 6 — Structured Specifications and UISpec Contract" is roadmap Task 06 (CLAUDE.md §3).

**Identifiers.**
- **Document-local labels.** T6-MM (metamodel element types), T6-LNK (link types), T6-SF (specification families), T6-HDR (header), T6-UIC (contract), T6-INV (invariants), T6-CMP (components), T6-ACT (actions), T6-UV (views), T6-VC (validation checks) and T6-OI (open items) are defined in SAD-012 and used in SAD-011 and SAD-012 only. They are **not** repository-wide identifiers (README §5) and imply no approval. Registering a prefix needs a PCR (T6-OI-08).
- **Labels from other SAD documents** (T5-, C-nn, LOCAL-Q-nn, CF-nn) are cited by reference.
- **Every other identifier** is an existing baseline ID.

**Evidence labels.** **C** = confirmed; **W** = working baseline; **A** = assumption; **G** = information gap; **D** = decision requiring approval; **P** = proposed interpretation (not a baseline class). These are the same labels as SAD-010 §4.

---

## 1. Executive Summary

**What Task 06 adds.** Tasks 01 to 05 define *what* must happen: rules (BR), decisions (BD, DR), requirements (REQ), controls (CTL), information concepts (INF) and AI boundaries (AIB). Task 06 proposes *how these are written down as structured specifications*, and how a user interface is described as a **UISpec**: a declarative, technology-neutral contract that a later controlled renderer would consume without adding behaviour of its own.

**Deliverables**

| Part | Content | Where |
|---|---|---|
| Metamodel | 13 reused element types, 8 new (P) element types, 8 link types | §5; SAD-012 `metamodel` |
| Taxonomy | 5 specification levels (L0 to L4) and 9 specification families with readiness | §6; SAD-012 `specification_families` |
| UISpec contract | View structure, 17 invariants, closed vocabularies of 14 components and 11 permitted + 6 prohibited actions | §7; SAD-012 `uispec_contract` |
| View catalogue | 25 views: 6 applicant, 12 operations, 7 governance and assurance; 4 exclusions | §8; SAD-012 `views` |
| Validation approach | 14 checks (not implemented) | §9; SAD-012 `validation_checks` |

**Key findings**
- **The AI boundaries translate directly into contract invariants.** AIB-001 to AIB-010 (C) become 17 invariants (T6-INV-01 to 17). The obligations stay C; their UI expression is P.
- **No view is STRUCTURE_READY.** 21 views are PARTIAL and 4 are BLOCKED (T6-UV-01, 02, 10, 20). Two specification families are also BLOCKED: T6-SF-04 (AI interaction) and T6-SF-09 (communication templates). Every view still waits on G or D content: criteria, categories, matrix, templates, field lists.
- **The decision views carry the Task 03 recording gaps.** 4 decision rights (DR-06, 07, 10, 11) and 4 decision points without a DR (BD-14 to 17) have no recording path (TDEC-008, TDEC-007). Under T6-INV-13 those views cannot become STRUCTURE_READY.
- **Channels are undecided (DEC-004).** All applicant views are channel-neutral.
- **Activation has no view, by design.** BD-02 is a standing authorisation with no per-application human step, and ACTIVATE_ACCOUNT is a prohibited action (AIB-002).

**Readiness for Task 07.** The contract shape, the vocabularies and the view shells can be carried into repository design. Field projections, schema language, renderer and validators cannot, until the open items in §11 are resolved and Task 07 is authorised.

---

## 2. Authorisation and Compliance Statement

| Item | Position |
|---|---|
| Task 06 authorisation | AUTH-034 (HRD-021): read-only learning analysis and proposed specification design. |
| File authorisation | AUTH-035 (HRD-022): this file, SAD-012 and `validation/task-06-validation-report.md`. Lifts the AUTH-034 file restriction for these three files only. |
| Repository changes | These three files (new) and the HRD-022 and AUTH-035 entries in GOV-001. Nothing else changed. Not staged, committed or pushed. |
| Not authorised | Implementation; a working UI; schema files in any machine-readable schema language; validator scripts; technology selection; README, CLAUDE.md or GOV-002 changes; Task 07. |
| Temporary files | One structural check script, kept in the session temp directory outside the repository. |
| Outstanding governance item | CLAUDE.md §3 and §11 and README §2 and §5 do not list Tasks 05 and 06 or SAD-008 to SAD-012. A change under CLAUDE.md §8 is needed. |

---

## 3. Sources Inspected and Limitations

| Source | Path | Status | Inspected |
|---|---|---|---|
| CLAUDE.md | `CLAUDE.md` | DRAFT | Full |
| GOV-001 | `docs/governance/GOV-001-decision-and-baseline-log.yaml` | — | HRD-020, HRD-021, AUTH-033, AUTH-034 |
| SAD-010 | `docs/solution/SAD-010-…` | DRAFT (AUTH-033) | §1 to §16 (primary input: rule, decision, KPI and AI registers; §16 handover) |
| SAD-004 | `docs/solution/SAD-004-…` | DRAFT | Header, enumerations, LBB list |
| ARC-003, ARC-005, ARC-007 | `docs/architecture/` | W (HRD-011) | VS names; INF-01 to INF-22 definitions; PRC names |
| BIZ-003, BIZ-008 | `docs/business/` | W | STK roles; AIB-001 to AIB-010 verbatim |
| OPS-003 | `docs/operations/` | W | H01 to H10 human-review pathways |
| OPS-004 | `docs/operations/` | W | REQ-001 to REQ-045 titles; selected statements |
| OPS-007 | `docs/operations/` | W | CTL-001 to CTL-033 objectives |
| SAD-001 | `docs/solution/` | DRAFT | §9 (information gaps) |

**Limitations**
- OPS-005, OPS-006, BIZ-004 and BIZ-007 were used **through SAD-010**, which quotes them. They were not re-read in full. Their IDs were checked to exist in the source files (§9).
- BIZ-006 (journey) was not re-inspected. Applicant views follow VS and PRC, not JS stages.
- SAD-003, SAD-005, SAD-008 and SAD-009 were not re-inspected beyond the references quoted in SAD-010.
- No YAML parser is installed, and installing one is not authorised. SAD-012 was checked with a structural script, not a full parse (§9.3).

---

## 4. Design Principles for Task 06 (P)

1. **Reference, never restate.** A specification cites the upstream ID; it does not copy and re-word a rule or decision.
2. **Shell before content.** Where content is G or D, the specification records the structure and the blocker, not a placeholder value.
3. **Obligations keep their class.** A C obligation expressed in a UISpec remains C; only its expression is P.
4. **Closed contract.** A renderer may do only what a UISpec declares (T6-INV-14).
5. **Channel-neutral and technology-neutral.** Nothing here assumes a device, framework, protocol or schema language.

---

## 5. Specification Metamodel

### 5.1 Element types

**Reused (defined upstream, never redefined here)**

| Label | Element | IDs | Source | Class |
|---|---|---|---|---|
| T6-MM-01 | Business problem / objective / KPI | BP, BO, KPI | BIZ-001, BIZ-004 | W |
| T6-MM-02 | Business capability | BC, XC | ARC-002 | W |
| T6-MM-03 | Value stream stage | VS | ARC-003 | W |
| T6-MM-04 | Information concept | INF | ARC-005 | W |
| T6-MM-05 | Process and process step | PRC, PRC.Snn | ARC-007, OPS-002 | W |
| T6-MM-06 | Business requirement | REQ | OPS-004 | W |
| T6-MM-07 | Business rule | BR | OPS-005 | W |
| T6-MM-08 | Decision point and decision right | BD, DR | OPS-006, ARC-004 | W |
| T6-MM-09 | Operational control | CTL | OPS-007 | W |
| T6-MM-10 | Exception and human-review pathway | Enn, Hnn | OPS-003 | W |
| T6-MM-11 | AI opportunity and AI boundary | AI, AIB | BIZ-007, BIZ-008 | W (AI pending DEC-007); C (AIB) |
| T6-MM-12 | Stakeholder role | STK | BIZ-003 | W |
| T6-MM-13 | Logical building block | LBB | SAD-004 | P grouping |

**New (P)**

| Label | Element | Purpose |
|---|---|---|
| T6-MM-20 | Specification document | Versioned, status-bearing container with the common header T6-HDR |
| T6-MM-21 | Information view | Projection of one INF concept used by a view. **Field list G.** |
| T6-MM-22 | UISpec view | Declarative, channel-neutral description of one interaction context |
| T6-MM-23 | UISpec component type | Member of the closed component vocabulary |
| T6-MM-24 | UISpec action type | Permitted or prohibited action kind |
| T6-MM-25 | Contract invariant | A condition every view must satisfy, traced to its obligation |
| T6-MM-26 | Specification family | Class of specification with its own readiness |
| T6-MM-27 | Validation check | Structural or traceability check |

### 5.2 Link types (P)

| Label | Link | From → To | Rule |
|---|---|---|---|
| T6-LNK-01 | traces_to | any T6 element → BP, BO, KPI, BC, PRC, REQ, BR, BD, DR, CTL, AI, AIB | Mandatory (CLAUDE.md §4) |
| T6-LNK-02 | binds_information | view → information view | Mode DISPLAY, CAPTURE or DECIDE_ON |
| T6-LNK-03 | presents_decision | view → BD / DR | Outcomes quoted from OPS-006, never added |
| T6-LNK-04 | applies_rule | view → BR | The view shows the result; it does not evaluate the rule |
| T6-LNK-05 | shows_ai_output | view → AI | Permission from OPS-003 / OPS-006; subject to DEC-007 |
| T6-LNK-06 | enforces | invariant → AIB, CTL, REQ, BR | Every invariant cites its obligation |
| T6-LNK-07 | records_to | action → INF-10, 11, 12, 13, 16 or a recording REL | NOT_MODELLED shown as G (TDEC-008) |
| T6-LNK-08 | gated_by | action → BR | Available only when the gate rule holds |

The T6-LNK prefix avoids collision with ARC-005 REL-nnn.

---

## 6. Specification Taxonomy

### 6.1 Levels (P)

| Level | Name | Holds | Where | Status |
|---|---|---|---|---|
| L0 | Business intent | BP, BO, KPI, STK | BIZ-001 to 008 | W |
| L1 | Business architecture and operations | BC, VS, INF, PRC, REQ, BR, BD, DR, CTL | ARC-001 to 008, OPS-001 to 009 | W |
| L2 | Logical solution | SOL, LBB, LY, integration view | SAD-001 to SAD-010 | DRAFT |
| L3 | Structured specification | Specification families, UISpec | SAD-011, SAD-012 | DRAFT |
| L4 | Implementation | Repository structure, code, machine-readable schemas, renderer | Task 07 onwards | Not authorised |

Each level may cite only the levels above it. L3 never introduces a business element that L0 or L1 lacks; a gap becomes an open item.

### 6.2 Specification families and readiness

| Label | Family | Subject | Readiness | Main blockers |
|---|---|---|---|---|
| T6-SF-01 | Rule | BR-001 to 036 | PARTIAL | 9 OPEN_RULE_QUESTION rules; no precedence among rules; approver and version G |
| T6-SF-02 | Decision | BD-01 to 17; DR-01 to 13 | PARTIAL | BD-14 to 17 no DR (TDEC-007); 8 BDs NOT_MODELLED recording (TDEC-008); DEC-005 |
| T6-SF-03 | Information | INF-01 to 22 | PARTIAL | No field definitions; sensitivity is a hypothesis; DEC-011; OQ-011 |
| T6-SF-04 | AI interaction | AI-001 to 009 within AIB | **BLOCKED** | All AI uses PENDING (DEC-007); DEC-006; thresholds G; DEC-011 |
| T6-SF-05 | Workflow state | VS gates, holds, release | PARTIAL | TOQ-001, OQ-104, BR-029, DEC-012 |
| T6-SF-06 | UISpec | Contract and views | PARTIAL | DEC-004; field projections G; inherits T6-SF-02 |
| T6-SF-07 | Measure | KPI-001 to 025 | PARTIAL | DEC-009; DEP-002; KPI-017 not computable; SAD-010 C-02, C-05 |
| T6-SF-08 | Audit record | AIB-007, REQ-036 records | PARTIAL | TDEC-008; OQ-011; LOCAL-Q-03 |
| T6-SF-09 | Communication template | AIB-010, BR-024, DR-11 | **BLOCKED** | No template INF; OQ-014; DEP-008; CTL-018 GAP |

### 6.3 Common specification header (T6-HDR, P)

Every specification document carries: `id, title, version, status, date, prepared_by, proposed_reviewers, authorisation, decision_record, sources, evidence_classes_used, open_items`. Every item carries: `id, statement_or_purpose, traces_to, evidence_class, source_status, open_items`. Status follows README §3; only a human sets VALIDATED or APPROVED. Git history is the change record. This mirrors the existing SAD and OPS headers and adds nothing new.

---

## 7. UISpec Contract (T6-UIC)

### 7.1 What a UISpec is and is not (P)

| A UISpec **is** | A UISpec **is not** |
|---|---|
| A declarative statement of what one view shows, captures and allows, for whom, at which step | A screen design, layout, style or wireframe |
| Traceable to REQ, BR, BD/DR, CTL and AIB | A source of business rules or decision logic |
| Consumed by a controlled renderer that may add no behaviour (Task 10 and Task 12, not authorised) | Executable code, or tied to any UI library or channel |
| Closed: undeclared elements are refused | A place for AI to decide what to show or allow |

The renderer only presents. Rules are evaluated by the deterministic layer (LBB-04), decisions are recorded through the workflow (LBB-08, LBB-11), and AI runs behind the AI execution boundary (LBB-16, P). The UISpec makes these boundaries visible to the user; it does not implement them.

### 7.2 View structure

Every view (T6-UV) has these sections. Full definition: SAD-012 `uispec_contract.view_structure`.

| Section | Content | Required |
|---|---|---|
| identity | id, name, version, status | Always |
| audience | audience type; STK roles (authorities PROPOSED, ARC-004) | Always |
| context | VS stage, PRC steps, H pathway | Always |
| traces | REQ, BR, CTL, AIB | Always |
| information | INF concepts and binding mode; **fields G** | Always |
| decision | BD, DR, proposed authority, outcomes (quoted), recording | When a human decision is presented |
| ai | AI use, permission, conditions | When AI output is shown |
| preconditions | Gate rules | When actions are gated |
| fallback | Manual mode | When AI output is shown (AIB-009) |
| readiness | STRUCTURE_READY, PARTIAL or BLOCKED, with blockers | Always |

### 7.3 Contract invariants

| Label | Invariant (summary) | Enforces | Class |
|---|---|---|---|
| T6-INV-01 | No action by which AI approves, declines, dispositions, escalates, or creates or activates an account | AIB-001, 002, 003; BR-021; REQ-027 | C; P expression |
| T6-INV-02 | AI output only inside a labelled AI content block, with AI use ID and version | AIB-001, AIB-007; CTL-019 | C; P expression |
| T6-INV-03 | Every AI block shown creates an AI contribution record, including the human action | AIB-007; REQ-035; BR-028; CTL-019 | C |
| T6-INV-04 | Confidence routes work only; never shown as acceptance, a pass or a pre-selected outcome | AIB-004; REQ-009; BR-007 | C; P expression |
| T6-INV-05 | No outcome pre-selected from AI output; rationale captured separately | BR-035; CTL-023 | W; **P** (no pre-selection) |
| T6-INV-06 | AI summaries cite each material statement, flag uncited ones and link to sources | REQ-045; BR-036; CTL-022 | W |
| T6-INV-07 | Customer content rendered as inert data, never as instructions or markup | AIB-008; REQ-038; BR-026; CTL-021 | C; P expression |
| T6-INV-08 | Generated applicant text only in approved slots, validated first | AIB-010; REQ-031; BR-024; CTL-018 | C; **P** extension to on-screen guidance |
| T6-INV-09 | Applicant views never show screening, risk or escalation details | AI-008 control | W for AI-008; **P** extension |
| T6-INV-10 | Rule result prevails over conflicting AI output; no rule override | AIB-006; REQ-037; BR-025; CTL-020 | C; P expression |
| T6-INV-11 | Manual mode for every AI block; no control step removed | AIB-009; REQ-039; BR-027; CTL-025 | C; P expression |
| T6-INV-12 | Decision action enabled only when gate rules hold | BR-019, 012, 013; REQ-026; CTL-012 | W; P expression |
| T6-INV-13 | Every human decision creates a record; NOT_MODELLED recording blocks STRUCTURE_READY | REQ-036; CTL-028, 033 | W; paths D (TDEC-008) |
| T6-INV-14 | Closed contract; undeclared elements refused, not approximated | AIB-005; CTL-032 | P |
| T6-INV-15 | No view writes to a system of record; establishment only through BD-02 | AIB-002, 005; REQ-029, 030; BR-032 | C; P expression |
| T6-INV-16 | Decision action enabled only for the authority the approval matrix requires | BR-020; REQ-028; CTL-013, 014 | W; content D (DEC-005) |
| T6-INV-17 | Bind only needed INF; masking by sensitivity required | AIB-005 | P; rules D (DEC-011) |

### 7.4 Closed vocabularies (P)

**Components (T6-CMP-01 to 14):** information display; information capture; document upload; source evidence viewer; AI content block; citation list; rule result display; decision capture; consent capture; guidance slot; status indicator; work queue; hold or fallback notice; measure display.

**Permitted actions (T6-ACT-01 to 11):** NAVIGATE; SAVE_DRAFT (REQ-001); SUBMIT_APPLICATION (REQ-004, gated by BR-003); UPLOAD_DOCUMENT (REQ-005); RECORD_CONSENT (REQ-003); RECORD_HUMAN_DECISION (REQ-036); REQUEST_CUSTOMER_INFORMATION (REQ-023); REALLOCATE_WORK (REQ-022); RECORD_AI_OUTPUT_ACTION (AIB-007; never an outcome decision); OPEN_SOURCE_EVIDENCE (REQ-045); WITHDRAW_APPLICATION (REQ-034; content G).

**Prohibited actions (T6-ACT-90 to 95):** AI_DECIDE_APPLICATION (AIB-001); ACTIVATE_ACCOUNT (AIB-002, BR-022); AI_DISPOSITION_OR_ESCALATE (AIB-003); WRITE_SYSTEM_OF_RECORD (AIB-005, REQ-030); OVERRIDE_RULE_RESULT (AIB-006, REQ-037); SKIP_CONTROL_IN_FALLBACK (AIB-009, REQ-039).

---

## 8. UISpec View Catalogue (summary)

Full entries: SAD-012 `views`. All views are P, and applicant views are channel-neutral (DEC-004 D). Outcomes are quoted from OPS-006.

| View | Name | Audience | Context | Decision | AI (permission) | Readiness |
|---|---|---|---|---|---|---|
| T6-UV-01 | Start and pre-qualify | STK-003 | VS-01 PRC-01.S03 | BD-16 (no DR) | — | BLOCKED |
| T6-UV-02 | Disclosures and consent | STK-003 | VS-01 PRC-01.S02 | — | — | BLOCKED |
| T6-UV-03 | Capture, save and resume | STK-003 | VS-02 PRC-02 | — | AI-008 (ADVISORY) | PARTIAL |
| T6-UV-04 | Document upload with quality feedback | STK-003 | VS-02 PRC-02.S05 | — | AI-002 (ADVISORY) | PARTIAL |
| T6-UV-05 | Respond to an information request | STK-003 | VS-05 PRC-09 | — | AI-008 (ADVISORY) | PARTIAL |
| T6-UV-06 | Application status | STK-003 | PRC-12 | — | — | PARTIAL |
| T6-UV-07 | Flagged document review | STK-005 | H10 | BD-15 (no DR) | — | PARTIAL |
| T6-UV-08 | Critical-field verification | STK-005 | H01 | BD-06 / DR-06 | AI-001 (ADVISORY) | PARTIAL |
| T6-UV-09 | Discrepancy decision | STK-005 | H02 | BD-07 / DR-07 | AI-003 (ADVISORY) | PARTIAL |
| T6-UV-10 | Identity result review | STK-005 | H09 | BD-14 (no DR; outcomes not established) | — | BLOCKED |
| T6-UV-11 | Due-diligence sufficiency | STK-005 | H03 | BD-09 / DR-09 | AI-007 (ADVISORY) | PARTIAL |
| T6-UV-12 | Screening alert disposition | STK-008 | H04 | BD-03 / DR-03 | AI-004 (CONDITIONAL, DEC-006) | PARTIAL |
| T6-UV-13 | Financial-crime escalation | STK-008 | H05 | BD-04 / DR-04 | — | PARTIAL |
| T6-UV-14 | Risk rating review and override | STK-008 | H06 | BD-05 / DR-05 | AI-005 (ADVISORY) | PARTIAL |
| T6-UV-15 | Exception resolution | STK-005 | H07 | BD-08 / DR-08 | AI-006, AI-007 (ADVISORY) | PARTIAL |
| T6-UV-16 | Exception queue and re-allocation | STK-005, STK-006 | PRC-09, PRC-13 | — (REQ-022) | AI-006 (ADVISORY) | PARTIAL |
| T6-UV-17 | Onboarding decision | STK-006 | H08 | BD-01 / DR-01 | AI-007 (ADVISORY) | PARTIAL |
| T6-UV-18 | In-flight application visibility | STK-002, STK-006 | PRC-13 | — | — | PARTIAL |
| T6-UV-19 | Rule change approval | STK-007 | PRC-15.S03 | BD-10 / DR-10 | — | PARTIAL |
| T6-UV-20 | Template approval | STK-002 | PRC-12 | BD-11 / DR-11 | — | BLOCKED |
| T6-UV-21 | AI oversight and suspension | STK-010, STK-002 | PRC-16 | BD-12 / DR-12 | — | PARTIAL |
| T6-UV-22 | Approval matrix approval | STK-002 | PRC-10 | BD-13 / DR-13 | — | PARTIAL |
| T6-UV-23 | Quality assurance findings | role G | PRC-17 | — | — | PARTIAL |
| T6-UV-24 | Decision audit review | STK-013 | PRC-18 | — | — | PARTIAL |
| T6-UV-25 | Performance reporting | STK-002, STK-018 | PRC-14 | — | AI-009 (ADVISORY) | PARTIAL |

**Counts.** 25 views: 21 PARTIAL, 4 BLOCKED, 0 STRUCTURE_READY. All 13 decision rights and all 10 human-review pathways (H01 to H10) have a view, except DR-02, which is excluded by design.

**Excluded (with reasons in SAD-012 `excluded_from_views`).** BD-02 release (no per-application human step; AIB-002); BD-17 eligibility (rule result inside T6-UV-17); XC-05 financial-crime case handling (external); complaints and disputes (unmodelled, SAD-001 §9).

**Views where AI is deliberately absent.** T6-UV-01, 02 (ACT-01), T6-UV-10 (ACT-06), T6-UV-13 (DR-04 AI role NONE) and all governance decision views (DR-10 to DR-13 AI role NONE; BD-12 "AI does not assess or suspend itself").

---

## 9. Schema and Validation Approach

### 9.1 Schema approach (P)

- **Now:** SAD-012 holds the structure as YAML, using the conventions of SAD-004 and the OPS files (a `document` header, `enumerations`, then catalogue lists).
- **Later (not authorised):** a machine-readable schema for UISpec views. The schema language is a technology choice and is **D** (T6-OI-09), for Task 07 or later.
- **Constraint on any future schema:** it must encode the closed vocabularies and the invariants that can be checked structurally (T6-INV-01, 02, 04, 05, 09, 11, 13, 14, 15), and must reject undeclared elements (T6-INV-14).

### 9.2 Validation checks (T6-VC-01 to 14, not implemented)

| Type | Checks |
|---|---|
| Structure and contract | VC-01 unique labels; VC-10 closed vocabularies only |
| Traceability | VC-02 every upstream ID exists; VC-03 every view has a REQ, BR, CTL or AIB trace |
| Integrity | VC-04 outcomes match OPS-006; VC-13 baselined hashes unchanged |
| AI boundary | VC-05 AI permission matches OPS-003/006; VC-06 no prohibited action; VC-07 fallback declared |
| Audit and status | VC-08 recording declared or NOT_MODELLED; VC-09 readiness consistent with blockers |
| Disclosure | VC-11 applicant views bind none of INF-08 to 11 or INF-16 |
| No invention | VC-12 no threshold, period, limit or field list stated as fact |
| Human review | VC-14 a human confirms; automated checks never replace human validation (README §3) |

Validators belong to Task 08 (not authorised). Checks run for this draft are reported in `validation/task-06-validation-report.md`.

### 9.3 Checks applied to this draft

- Every BR, BD, DR, REQ, CTL, INF, AI, AIB, PRC step, REL, DEC, TDEC, OQ, TOQ, DEP, ASM, STK and KPI ID cited in SAD-012 was found in the source tree (`docs/business`, `docs/architecture`, `docs/operations`, `docs/solution`).
- SAD-012 passed a structural script check (no tabs, balanced quotes and brackets, every flow-mapping segment keyed). **This is not a full YAML parse.**
- Coverage: every BR-001 to 036, every DR-01 to 13 and every H01 to H10 is referenced. Not referenced by a view: REQ-011, REQ-043, CTL-015, CTL-030 and INF-14 (T6-OI-12).

---

## 10. Traceability

| T6 element | Traces to |
|---|---|
| Invariants T6-INV-01 to 17 | AIB-001 to 010; REQ-009, 026 to 031, 035 to 039, 045; BR-007, 012, 013, 019 to 021, 024 to 028, 032, 035, 036; CTL-012 to 014, 018 to 023, 025, 028, 032, 033 |
| Applicant views T6-UV-01 to 06 | REQ-001 to 005, 023, 032, 034; BR-001 to 004, 024; VS-01, 02, 05; PRC-01, 02, 09, 12; BO-001 via REQ |
| Operations views T6-UV-07 to 18 | REQ-006 to 010, 012 to 028, 045; BR-004 to 023, 030, 034 to 036; H01 to H10; DR-01, 03 to 09; BD-01, 03 to 09, 14, 15 |
| Governance and assurance views T6-UV-19 to 25 | REQ-028, 031, 035, 036, 039 to 042, 044; BR-020, 024, 027, 028, 031, 033; DR-10 to 13; PRC-14 to 18 |
| Specification families | §6.2 sources |

**Not traced (G):** field projections for every INF; KPI-003 (no survey INF); the QA role for T6-UV-23; template information (no INF).

---

## 11. Conflicts, Open Items and Carry-Forward

### 11.1 Task 06 open items (SAD-012 `open_items`)

| Label | Item | Class | Owner reference |
|---|---|---|---|
| T6-OI-01 | Channels for applicant views | D | DEC-004 |
| T6-OI-02 | Field-level projections of INF concepts | G | — |
| T6-OI-03 | Masking and display rules by sensitivity | D | DEC-011 |
| T6-OI-04 | Recording paths for DR-06, 07, 10, 11 and BD-14 to 17 | D | TDEC-008 |
| T6-OI-05 | Decision rights for BD-14 to 17 | D | TDEC-007 |
| T6-OI-06 | Extending T6-INV-08 and 09 to all applicant views | P | Reviewer |
| T6-OI-07 | The no-pre-selection rule in T6-INV-05 | P | Reviewer |
| T6-OI-08 | Repository-wide prefix for specification items | P | PCR to README §5 |
| T6-OI-09 | Schema language for machine-readable UISpec | D | Task 07 or later |
| T6-OI-10 | QA role for T6-UV-23 | G | — |
| T6-OI-11 | Showing AI-004 prioritisation | D | DEC-006 (SAD-010 C-01) |
| T6-OI-12 | Items with no view: REQ-011, REQ-043, CTL-030, CTL-015, INF-14 | P | STK-014, STK-002 |

### 11.2 Carried forward, unresolved

- **SAD-010 C-01 to C-11.** C-01 (AI-004 prioritisation vs AIB-003) affects T6-UV-12; C-02 (KPI-021) affects T6-UV-24; C-06 affects T6-UV-09; C-07 affects T6-UV-14.
- **SAD-008 and SAD-009:** LOCAL-Q-03 (INF-16 step outputs) affects T6-INV-03; LOCAL-Q-13 (PRC-01 order, TOQ-012) affects T6-UV-01 and 02; LOCAL-Q-14 (XC-04 owner) affects T6-UV-12; CF-01 correction still pending.
- **All open decisions** listed in SAD-010 §12, including DEC-002 to 013, DEC-101 to 104, TDEC-002, 004, 005, 007 and 008.
- **Regulation.** No obligation is identified (OQ-002, OQ-017). No UISpec element claims compliance.

---

## 12. Quality Review Checklist

| Check | Result |
|---|---|
| Every T6 element traces upstream | Yes, except the G items in §10 |
| No invented rule, field, threshold, outcome, authority, period, template or obligation | Yes. Outcomes are quoted from OPS-006. Where outcomes are not established (BD-14), the view is BLOCKED. |
| AIB-001 to 010 preserved | Yes. Each maps to at least one invariant and prohibited action. |
| AI advisory only | Yes. No view has an AI decision action; NONE-permission views have no AI block. |
| Human decision points have a view | Yes, all DR except DR-02 (excluded by design) |
| P items labelled | Yes. All views, vocabularies and new element types are P; P extensions are called out (T6-OI-06, 07). |
| No technology selection | Yes. Schema language left D. |
| Statuses not upgraded | Yes. No view is STRUCTURE_READY; AI uses stay PENDING. |
| Diagrams | None in this document |

---

## 13. Task 07 Handover Recommendations

These are candidate inputs only. **Task 07 is not authorised.**

1. **Repository placement** for specification files and a future machine-readable UISpec, using T6-SF families as the folder logic (P).
2. **Prefix registration** through a PCR, if T6 labels are to become repository-wide (T6-OI-08).
3. **Schema language decision** (T6-OI-09), with the constraints in §9.1.
4. **Validator scope for Task 08:** T6-VC-01 to 14.
5. **Decisions to resolve first:** TDEC-007 and TDEC-008 (decision views), DEC-004 (applicant views), DEC-007 and DEC-006 (AI blocks), DEC-005 (decision authority), DEC-011 (masking).
6. **Governance first:** update CLAUDE.md §3 and §11 and README §2 and §5 for Tasks 05 and 06 under CLAUDE.md §8.

---

## Governance Statement

| Item | Position |
|---|---|
| Status | Task 06 structured specifications and UISpec contract. DRAFT, for human review. |
| Authority | AUTH-034 (HRD-021) for the analysis; AUTH-035 (HRD-022) for this file, SAD-012 and the validation report |
| Formal approval | Not obtained. Creating this file does not accept, validate or approve its content (README §3). |
| Repository changes | SAD-011, SAD-012, `validation/task-06-validation-report.md` (new); HRD-022 and AUTH-035 in GOV-001. Not staged, committed or pushed. |
| Technology, framework, UI library, schema language, vendor, model, protocol, database or hosting selection | None |
| Implementation | Not performed |
| Task 07 | Not authorised |

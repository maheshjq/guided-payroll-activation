# Task 04.5, Data Flows: Working Analysis

## Document control

- Artifact: SOL-005
- Task: Task 04, activity 4.5 (Data Flows)
- Version: 0.2
- Status: DRAFT. Working analysis. Accepted as a working draft for progression in the Task 04.5 review. This is not formal approval.
- Approval record: None.
- Date: 2026-12-03
- Change in 0.2 (2026-12-03): records the Task 04.5 review decisions (section 2.4); marks DFF-01, DFF-03 and DFF-06 resolved; records the AD-02 working assumption as A. All other decisions, assumptions and gaps keep their statuses.
- Author: AI-generated draft (Claude Code) for review by the architecture team.
- Inputs: SOL-004 (draft, immediate input), SOL-003, SOL-002 and SOL-001 (draft), BIZ-005, BIZ-007, BIZ-008, ARC-006 (working baselines), OPS-002, OPS-003 and OPS-009 (draft, review pending), the Task 4 learning guide. `tech-stack.md` and `docs/solution-architecture.svg` were not used as a basis (DEC-022, prompt rule 6).

## 1. Executive Summary

This analysis traces 27 logical information flows and 6 candidate routes through the guided activation solution, from untrusted client source data to a per-record activation outcome and its evidence, using the sixteen information concepts IC-01 to IC-16 and the twelve relationships from SOL-004. The internal lifecycle is well evidenced at logical level, but every flow that crosses the solution boundary still depends on an unverified counterpart, and content, ownership, classification, retention and residency remain open for every flow.

Main conclusions [W unless stated]:

- Sensitive employee data (IC-01 to IC-05) enters only through I-4 and leaves only through I-1, I-2, I-3 and, if a provider exists, I-7. No flow carries historical payroll data (CON-007) [C].
- Every value that reaches validation or commit is produced or confirmed by a deterministic operation or a named human step. AI output enters only as a marked suggestion through LBB-11 and becomes data only after a person accepts it and deterministic validation runs again (AIB-002, AIB-004).
- Six concepts that cross the boundary are unnamed (eligible profile, activated cohort, operational and support data, decision request, identity and role attributes, statutory data) [G]. Two more internal concepts lack a name in the baseline: the structural inspection result and the masked AI input set [G].
- Twelve source findings were recorded (section 14). The review resolved three of them in version 0.2: the IC-08 producer (DFF-01), the I-4 route of client pay codes (DFF-03) and the status of DEC-022 (DFF-06).
- No flow can be assigned a residency, retention period, owner or schema until DEC-001, DEC-008, AD-02 and G-15 are decided.

The three programme targets remain targets: 65 percent faster activation, 75 percent fewer support touchpoints per 1,000 activations and a 99.8 percent first-time-right rate. Baselines are not agreed (DEC-005).

## 2. Scope, Governance, Sources and Evidence Method

### 2.1 Governance and permitted scope

Repository: guided-payroll-activation. Branch: `claude/magical-mayer-itgbof`. Git status at start: clean, with no tracked or untracked changes. Permitted scope: read the repository and write this one file. No existing file was changed, no proposed change (PCR, EPC, SPC, IPC) was applied, and nothing was committed. [C for the boundary set by the task prompt and CLAUDE.md]

Authority conflicts checked, as rule 8 requires:

- Version 0.1 found that the prompt cites "DEC-022 as decided" while BIZ-005 recorded DEC-022 as OPEN (DFF-06). The Task 04.5 review resolved this: DEC-022 is decided and is now C (section 2.4).
- CLAUDE.md asks that Mermaid diagrams stay consistent with the SVG. The diagrams here are logical and do not depict the physical stack in the SVG, so no consistency claim is made against it.

### 2.2 Source register

| Source | Path | Version, date | Sections and IDs used | Inspection status |
| :-- | :-- | :-- | :-- | :-- |
| Task 04.5 prompt | `docs/prompts/task-04-5-data-flows-prompt.md` | Undated | All | Read in full |
| CLAUDE.md | `CLAUDE.md` | Undated | Rules, style, diagrams | Read in full |
| Task 4 learning guide | `docs/learning/Task4_part4_Enterprise_and_Solution_Architecture_Learning_Guide.docx.md` | Undated | Section 6, activities 4.5, 4.6 | Section 6 read |
| BIZ-005 | `docs/business/BIZ-005-assumptions-constraints-and-risks.yaml` | Working baseline | CON-001 to CON-008, DEP-001 to DEP-009, DEC-001 to DEC-023 | Statements and statuses extracted; RSK, ASM and OQ detail used through SOL-001 to SOL-004 |
| BIZ-007 | `docs/business/BIZ-007-ai-opportunity-assessment.yaml` | Working baseline | AIB-001 to AIB-012 | Rule text read |
| BIZ-008 | `docs/business/BIZ-008-scope-and-boundaries.yaml` | Working baseline | OOS-001 to OOS-018 | Items read |
| BIZ-001 to BIZ-004, BIZ-006 | `docs/business/` | Working baseline | BO, KPI, STK | Not reread; used through SOL-001 to SOL-004 |
| ARC-006 | `docs/architecture/ARC-006-business-architecture-blueprint.md` | Working baseline | Sections 7, 8, 10; BR-001 to BR-009 | Read |
| ARC-001 to ARC-005, ARC-007 | `docs/architecture/` | Working baseline | CAP, CD, PCR | Not reread; used through SOL-002 and SOL-003 |
| OPS-002 | `docs/operations/OPS-002-operational-process-model.yaml` | 0.2, DRAFT | PRC-01 to PRC-06 steps, decision points, inputs, outputs, information used, handoffs, controls; revalidation loop | Process section read; capability operations view (from line 1327) checked for structure only |
| OPS-003 | `docs/operations/OPS-003-exception-and-human-review-pathways.yaml` | DRAFT | EXC-01 to EXC-23 names; EXC-11, EXC-22, EXC-23 detail | Names read; three items read in full |
| OPS-009 | `docs/operations/OPS-009-task-03-register.yaml` | DRAFT | Q-01 to Q-10, A-01 to A-07 | Questions and assumptions read |
| SOL-001 | `docs/solution/SOL-001-architecture-requirements-assessment.md` | 0.1, DRAFT | Section 8, section 11 G-01 to G-17 | Sections read |
| SOL-002 | `docs/solution/SOL-002-enterprise-architecture-view.md` | 0.1, 2026-11-26, DRAFT | Sections 1.2, 1.3, 3, 4, 6, 7 | Sections read |
| SOL-003 | `docs/solution/SOL-003-solution-architecture-blueprint.md` | 0.1, 2026-11-27, DRAFT | Sections 1 to 12 (LBB catalogue, 7, 8, 9, 10, 11, 12) | Sections 1 to 12 read; diagrams and sections 13 to 21 not reread |
| SOL-004 | `docs/solution/SOL-004-integration-architecture.md` | 0.1, 2026-11-27, DRAFT | Sections 1 to 11.4, 13 to 17 | Read except section 11.5 to section 12 body (lines 660 to 740) |

Task 03 Part 2 has not been run. There is no OPS-001 and no OPS-004 to OPS-008, and therefore no state model, decision model, requirements catalogue or controls catalogue (G-16). None is reconstructed. SOL-001 to SOL-004 are unreviewed version 0.1 drafts and are used as drafts.

### 2.3 Evidence method

| Code | Meaning |
| :-- | :-- |
| C | Confirmed: a recorded human decision or binding constraint (CON, OOS) |
| W | Working baseline: Task 01 to Task 03 Part 1 artifacts or SOL-001 to SOL-004, proposed |
| A | Assumption: ASM-001 to ASM-014, A-01 to A-07 |
| G | Information gap |
| D | Decision requiring approval: DEC, Q-01 to Q-10, AD-01 to AD-03 |
| P | Proposed interpretation introduced in this analysis only |

AIB-001 to AIB-012 are "W, binding on approval"; AIB-005 and AIB-006 remain pending security confirmation (PCR-013). Each material attribute of a flow carries its own code. A, G, D and P are never promoted.

Assessment-local references introduced here. They are local to SOL-005, are not repository IDs and must not be copied into a register without review.

| Prefix | Meaning | Range |
| :-- | :-- | :-- |
| DF | Logical data flow | DF-01 to DF-27 |
| DF-C | Candidate or unresolved route, not an established flow | DF-C1 to DF-C6 |
| TV | Transformation or validation operation | TV-01 to TV-32 |
| DFF | Data-flow finding or source inconsistency | DFF-01 to DFF-12 |
| DPC | Proposed change raised here, recorded in this document only | DPC-01 to DPC-07 |

### 2.4 Review decisions recorded in version 0.2

The Task 04.5 review (2026-12-03) accepted this document as a working draft for progression. It is not formal approval.

| Item | Decision or status | Effect in this document | Status |
| :-- | :-- | :-- | :-- |
| DEC-022 | PCR-006 accepted. The technology stack in `tech-stack.md` is a proposal, not a constraint. BIZ-005 updated to DECIDED | DFF-06 resolved | C |
| IC-08 producer | LBB-06 produces IC-08. LBB-02 contributes the initial inspection result but does not own batch status. SOL-003 section 9.1 updated (version 0.2) | DFF-01 resolved | C |
| IC-06 route | Client pay codes (IC-06) also arrive through I-4. SOL-004 section 8 updated (version 0.2) | DFF-03 resolved | C |
| AD-02 working assumption | The payroll management system (XC-P01 or XC-P04) remains the system of record for activated profiles, and the solution holds batch working state only until commit. AD-02 itself stays open | Used as a working assumption only | A |

Decisions kept open, with the owners named in the review. No answer is assumed for any of them:

| Item | Owner named in the review | Status |
| :-- | :-- | :-- |
| DEC-001 jurisdiction | STK-010 | D |
| DEC-007 approval authority | STK-003 | D |
| DEC-008 recording and retention | STK-011, with STK-003 | D |
| DEC-015, DEC-016 statutory engine and dry run | STK-003, with the engine owners | D |
| G-15, PCR-013 security and data protection owners | STK-011 and STK-012 proposed, pending confirmation | G; owners A |

Rules applied to every flow: a dependency (one step must precede another) is not an information exchange; an IC name is not a payload or schema; an LBB is not an application, service or store; an XC-P is not a verified system; an arrow shows no ordering, concurrency, transactionality or guarantee beyond what the cited step states.

## 3. Information Concept Catalogue, IC-01 to IC-16

Names, origins, supported capabilities and candidate sensitivity are taken exactly from SOL-002 section 4.2 [W]. Candidate sensitivity is not a classification: classification needs STK-011 and STK-012, who are not named (G-15); CON-004 is the only confirmed basis [C]. SOL-002 section 4.4 names candidate stewards by category only (STK-007 source employee data, STK-003 pay-code, entity and rule reference data, STK-004 solution-created operational data, STK-011 protection and retention of all) [A]; the assignment of each IC to a category below is P. No data owner is named for any concept [G].

| IC | Exact concept name (SOL-002) | Origin (SOL-002) | Supports | Candidate sensitivity, unvalidated | Candidate steward category [P on A] | Other provenance |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| IC-01 | Employee identity data | XC-P05 | CAP-011, CAP-013, CAP-019 | High, for STK-011 to classify | STK-007; STK-011 | ARC-006 section 8; CON-004 names identity |
| IC-02 | Compensation data | XC-P05 | CAP-035 | High, for STK-011 to classify | STK-007; STK-011 | CON-004 |
| IC-03 | Tax withholding data | XC-P05 | CAP-036 | High, for STK-011 to classify | STK-007; STK-011 | CON-004, CON-005 |
| IC-04 | Banking data | XC-P05 | CAP-038 | High, for STK-011 to classify | STK-007; STK-011 | CON-004; AIB-006 names bank details |
| IC-05 | Benefit data | XC-P05 | CAP-037 | High, for STK-011 to classify | STK-007; STK-011 | CON-004 |
| IC-06 | Pay-code reference and client pay codes | XC-P07 and XC-P05 | CAP-014 | To be classified | STK-003 for the reference; STK-007 for client codes | ASM-010, DEP-002 |
| IC-07 | Organisational entity data and hierarchy | XC-P08 and XC-P05 | CAP-016, CAP-017 | To be classified | STK-003 for the hierarchy; STK-007 for client entities | ASM-005, DEP-003, DEC-013 |
| IC-08 | Batch and lifecycle status | Solution | CAP-010, CAP-022 | To be classified | STK-004 | States G-16; producer LBB-06 (DFF-01 resolved) |
| IC-09 | Activation context | Solution, from STK-001 | CAP-012 | To be classified | STK-004 | Content D (DEC-010); no story (PCR-011) |
| IC-10 | Mappings and review decisions, entity and jurisdiction assignments | Solution | CAP-013 to CAP-018 | To be classified | STK-004; STK-003 accountable for outcomes (OPS-002 PRC-02 roles) | Effective value and source (PRC-02 S7, S9) |
| IC-11 | Validation findings with severity, and dry-run results with stated limitations | Solution, with XC-P03 | CAP-019 to CAP-021 | Inherits sensitivity of the record it describes | STK-004; STK-003 owns rules and severity (PRC-03 roles) | DEP-001, DEP-004, DEP-008 |
| IC-12 | Per-record activation outcome | Solution, with XC-P01 | CAP-023, CAP-028 | To be classified | STK-004 | Counterpart XC-P01 or XC-P04 (IAF-03) |
| IC-13 | Remediation items and corrections, including bulk-fix previews | Solution | CAP-025 to CAP-027 | Inherits sensitivity of the field changed | STK-004; STK-003 accountable for bulk and sensitive changes (PRC-05 roles) | DEP-009 |
| IC-14 | Approvals and authorizations, with the deciding person | Solution | CAP-031, CAP-032, AIB-008 | To be classified | STK-004 | Proposed (PCR-010); model D (DEC-007) |
| IC-15 | Activation history, including AI suggestions and the human decision on each | Solution | CAP-029, AIB-010 | Inherits the highest sensitivity it references | STK-004; STK-011 for retention | Scope D (DEC-008); not immutable (OOS-016) |
| IC-16 | Outcome measures | Solution, with sources under I-9 | CAP-030 | To be classified; only if DEC-023 includes it | STK-004 | D (DEC-023); baselines D (DEC-005) |

Attributes not stated anywhere for any concept, and therefore G for all sixteen: data elements and field lists (DEC-009, DEC-012), format, volume (G-04), owner, system of record (AD-02), retention period (DEC-008, OOS-017), residency (DEC-001, G-03), tenant separation (G-14). The activated employee profile is not an IC: it belongs to the payroll system of record (SOL-002 section 4.2, AD-02).

Unnamed concepts used by flows in this analysis [G]: the eligible profile (DF-18), the activated cohort (DF-27), operational and support data (DF-26), the decision request (DF-10, DF-15, DF-17), identity and role attributes (DF-23), statutory data from providers (DF-12), the structural inspection result (DF-04, from OPS-002 PRC-01 outputs), and the masked AI input set (DF-09, from SOL-003 section 8.2).

## 4. Information Flow Inventory

The inventory is split into four tables that share the DF reference, so each flow carries every required attribute. Status codes appear per attribute in brackets. Candidate routes DF-C1 to DF-C6 follow in section 4.5; they are not flows.

### 4.1 Identity, purpose, origin, destination, direction and trigger

| DF | IC | Purpose | Origin | Destination | Direction and evidence | Trigger |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| DF-01 | IC-01 to IC-07 as admitted, including client pay codes and client entities | Admit external payroll exports for a batch (CAP-011) | External: XC-P05 [A, ASM-004]. Actor STK-001 or STK-002 provides it | Logical consumer LBB-02 through LBB-16 (I-4) [W] | Inbound (SOL-004 5.4, SOL-003 section 10) [W]. Who initiates the movement G | PRC-01 S3, human [W] |
| DF-02 | IC-09 Activation context | Record the client organisation and entity scope for the batch | Actor STK-001 at PRC-01 S2 [W] | LBB-02 [W] | Internal [W] | PRC-01 S2 [W]; required content D (DEC-010) |
| DF-03 | IC-08 Batch and lifecycle status | Identify the batch and keep it findable and resumable | Process step PRC-01 S1, S6; logical producer LBB-06; LBB-02 contributes the initial inspection result only [C, review decision; DFF-01 resolved] | LBB-01, LBB-15 (SOL-003 9.2); held in LBB-13 [W] | Internal [W] | PRC-01 S1, S6; every stage transition (LBB-06) [W] |
| DF-04 | Structural inspection result, unnamed [G]; inspects IC-01 to IC-07 at file level | Separate file problems from record problems | LBB-02 at PRC-01 S4, D1 [W] | Actor STK-001 through LBB-01 at PRC-01 S5 [W] | Internal [W] | PRC-01 S4 [W] |
| DF-05 | IC-01 to IC-07, IC-09 | Hand structurally usable records and context to mapping | LBB-02 [W] | LBB-13 working state; LBB-03 consumer [W] | Internal [W] | PRC-01 D1 usable and D2 continue; handoff PRC-01 to PRC-02 [W] |
| DF-06 | IC-06, reference part | Provide authoritative pay codes for mapping | External: XC-P07 [A, ASM-010] | LBB-03 through LBB-16 (I-5) [W need] | Inbound, read only [W need, A source] | PRC-02 S4 [W] |
| DF-07 | IC-07, hierarchy part | Provide authoritative parent-child structure for inheritance | External: XC-P08 [A, ASM-005] | LBB-03 through LBB-16 (I-6) [W need] | Inbound, read only [W need, A source] | PRC-02 S7; S8 only if jurisdiction comes from the hierarchy [G, IAF-09] |
| DF-08 | IC-01 to IC-07, IC-09 in; IC-10 out | Reconcile source data to payroll fields, pay codes, entities and jurisdictions | LBB-03 (PRC-02 S1, S4, S7, S8) [W] | LBB-13; consumers LBB-04, LBB-05, LBB-14 (SOL-003 9.2) [W] | Internal [W] | PRC-01 handoff [W] |
| DF-09 | Masked subsets of IC-01 to IC-07 and IC-11 out [W]; suggestion back, recorded in IC-15 [W] | Optional advisory suggestion (AI-001 to AI-004) | Requesting block LBB-03 (PRC-02 S2, S5) or LBB-08 (PRC-05 S2, S3) [W]; mediator LBB-11 [W] | LBB-12 through LBB-11 only; suggestion returns to the requesting block, shown through LBB-01; contribution record to LBB-14 [W] | Internal to the boundary [W]. Model location G (IAF-06); any boundary crossing is DF-C6 | Requesting step, only if AI is adopted (DEC-014) [D] |
| DF-10 | IC-10 updated by decisions; IC-14 for release; decision request unnamed [G] | Make each mapping and assignment a reviewed human decision; release to validation | Actor STK-001 (PRC-02 S3, S6, S9, D1, D2) [W]; release at S10, D3, authority unresolved [D, DEC-007] | LBB-13 (IC-10); LBB-09 records IC-14; LBB-14 [W] | Internal; IX-01 only if a separate authority is required [D] | PRC-02 S3, S6, S9, S10 [W] |
| DF-11 | IC-01 to IC-05 out, shaped by IC-09, IC-10 [W for IC-01 to IC-05; P for shaping]; IC-11 back [W] | Obtain authoritative findings per record and field before commit | LBB-05 (PRC-03 S2 to S6) [W] | XC-P03 through LBB-16 (I-1); findings to LBB-05, then LBB-04, LBB-13, LBB-01 [W] | Outbound request and inbound result (SOL-003 section 10) [W] | PRC-03 S1, human-triggered, deterministic execution; revalidation through DF-16 [W] |
| DF-12 | IC-04 out [W]; statutory data unnamed [G]; result folded into IC-11 [P] | Verify banking or obtain statutory data, if a governed provider exists | LBB-05 (PRC-03 S6, if any) [W need] | XC-P09 through LBB-16 (I-7) [G, G-12] | Outbound [W need]; return path P (SOL-004 5.7) | PRC-03 S6 for banking; no trigger for statutory data [G, IAF-08] |
| DF-13 | Candidate records, IC-01 to IC-05 as mapped, out [W]; IC-11 dry-run results with limitations back [W] | Show what activation would do with no live effect (CAP-021) | LBB-05 (PRC-03 S9) [W] | XC-P03 through LBB-16 (I-2) [W need; dry-run support A, ASM-006] | Outbound request and inbound result [W]. Conditional on DEC-016, Q-06 [D] | PRC-03 S9, human-triggered [W]; repeat for corrected records D (Q-07) |
| DF-14 | IC-11; IC-14 if a gate decision is required | Review results and route records to activation or remediation | LBB-04, LBB-06 (PRC-03 S7, S11) [W]; actor STK-001 (S10) [W] | Eligible records toward PRC-04 (LBB-07); records with findings to LBB-08 [W] | Internal [W] | PRC-03 S10, S11; gate PRC-03 D2, required status D (Q-06, DEC-016) |
| DF-15 | IC-11 and failing record data in; IC-13 out; IC-14 for authorised changes; corrected IC-01 to IC-05 values to LBB-13 | Correct failing records alone or in a reviewed bulk fix | Actor STK-001 (PRC-05 S1, S4, S5) with LBB-08 [W]; authorisation at S6, D3, authority unresolved [D] | LBB-13 (applied values at S7); LBB-14; LBB-09 for IC-14 [W] | Internal; IX-01 if an external authority is used [D] | PRC-03 routing or PRC-04 isolation (PRC-05 trigger) [W] |
| DF-16 | Corrected records (IC-01 to IC-05 as corrected, IC-13 reference) out; IC-11 back | Revalidate corrected records only (BR-005) | LBB-06 (PRC-05 S8) [W] | LBB-05 (PRC-03 S1), then I-1 as DF-11 [W] | Internal, then DF-11 directions [W] | PRC-05 S8; also upstream mapping change (EXC-11, proposed) [W] |
| DF-17 | IC-14 back [W, proposed PCR-010]; decision request out, unnamed [G] | Obtain activation approval, attributable to the deciding person | LBB-09 (PRC-04 S2, D1) [W]; authority unresolved [D] | Approval authority through LBB-16 (IX-01) or an authorised person through LBB-01 [G] | Decision flows from the authority to LBB-09 (IAF-07) [W]; request direction G | PRC-04 S1 request, S2 approve [W]; approval before processing is A (A-05) |
| DF-18 | Eligible profile out, unnamed, drawing on mapped IC-01 to IC-05 and IC-09 [P]; IC-12 back [W] | Activate each eligible, approved record once | LBB-07 (PRC-04 S4) [W] | XC-P01 or XC-P04 through LBB-16 (I-3) [W need; target D, AD-02; IAF-03] | Outbound commit and inbound outcome [W]. Whether IC-11 eligibility or IC-14 approval is transmitted G | PRC-04 S4, after S2 and D1 [W] |
| DF-19 | IC-12 failure outcome; IC-11 reason | Route isolated activation failures to remediation | LBB-07, LBB-06 (PRC-04 S4) [W] | LBB-08 (PRC-05) [W] | Internal [W] | Handoff PRC-04 to PRC-05 [W] |
| DF-20 | IC-08, IC-12; reason and next action per record [W]; filtered by LBB-10 | Show batch summary and per-record outcomes | LBB-15 reading LBB-13 and LBB-14 (PRC-06 S1, S2) [W] | Actors STK-001, STK-002 through LBB-01 [W] | Internal [W] | PRC-06 trigger: processing started, finished or attention needed [W] |
| DF-21 | IC-10, IC-11, IC-12, IC-13, IC-14 and AI contributions in; IC-15 out | Keep a traceable record of changes, decisions and outcomes | All recording blocks, chiefly LBB-03, LBB-04, LBB-05, LBB-07, LBB-08, LBB-09, LBB-11 [W] | LBB-14; reviewer STK-006 through LBB-01 and LBB-10 (PRC-06 S4) [W] | Internal [W] | Throughout the batch (A-06) [A]; PRC-06 S3 [W] |
| DF-22 | IC-15 [W]; scope D (DEC-008) | Retain evidence beyond the solution, if required | LBB-14 [W] | Record-keeping facility through LBB-16 (IX-03) [G, G-09; not an XC-P, IAF-05] | Outbound [W need] | When evidence is supplied is G (IAF-04) |
| DF-23 | Identity and role attributes, unnamed [G] | Authenticate users and supply roles for access and attribution | External: XC-P10 [G, G-13] | LBB-10 through LBB-16 (IX-02); attribution to LBB-09, LBB-14 [W need] | Inbound [W need] | Every user interaction (SOL-003 section 10) [W] |
| DF-24 | Masking policy, not an IC [G] | Supply masking and minimisation policy before any model call | LBB-10 [W]; policy origin XC-P11, no relationship ID [G, IAF-02] | LBB-11 [W] | Internal for LBB-10 to LBB-11 [W]; XC-P11 to LBB-10 direction G | Before every model call (SOL-003 section 11) [W] |
| DF-25 | IC-01 to IC-15 as held | Keep activation data only as long as agreed | LBB-10, LBB-14 (PRC-06 S6) [W] | Not a movement; retention action on held information [P] | Not applicable | Per retention rule once decided [D, DEC-008] |
| DF-26 | Operational and support data in, unnamed [G]; IC-16 out [D] | Measure outcomes against the three targets, if in scope | Measurement sources [A, ASM-011; not an XC-P, IAF-05] | LBB-15 through LBB-16 (I-9); IC-16 to STK-004, STK-003 [D] | Inbound measurement intake [D] | PRC-06 S7, conditional on DEC-023 [D] |
| DF-27 | Activated cohort, unnamed [G] | Mark where activation ends and the first live payroll begins | XC-P01 [W] | XC-P02 [W] | Boundary observation; not mediated by LBB-16 (IAF-01) [W]; not designed | After PRC-06 S8 per SOL-003 [W]; scope D (DEC-021, Q-04) |

### 4.2 Content, transformation, validation and provenance

| DF | Content or data elements | Transformation | Validation or quality checks | Provenance and source linkage |
| :-- | :-- | :-- | :-- | :-- |
| DF-01 | Only the concept categories are evidenced; fields D (DEC-009, DEC-012); formats G (G-05, OOS-013) | None at intake | Untrusted until checked (SG-08); structural inspection TV-01; historical content excluded TV-02 [C rule, G mechanism] | Source input identity per batch implied by PRC-01 S6 [P]; content G |
| DF-02 | Example given in OPS-002: client organisation and entity scope [W, illustrative]; mandatory content D (DEC-010) | None | None stated [G] | Captured by STK-001; attribution needs IX-02 [P] |
| DF-03 | Batch identity and visible state [W]; states G (G-16) | Lifecycle state change by LBB-06 [W] | None stated [G] | Batch identity ties every record outcome to its batch (PRC-04 purpose) [W] |
| DF-04 | "Structurally usable, or a specific file-level reason" (PRC-01 outputs) [W] | None | TV-01 structural rules owned by STK-004 [A, ARC-004] | Reason tied to the input [P] |
| DF-05 | As DF-01 | None stated | Only usable input proceeds (PRC-01 D1) [W] | Each record keeps a link to its source record (SOL-003 9.1) [W] |
| DF-06 | Pay-code reference [W, A]; content G | None | Authority depends on ASM-010; currency of the reference G | Which reference version was used is a P need |
| DF-07 | Parent-child structure [W, A]; which settings inherit D (DEC-013) | None | Authority depends on ASM-005 | As DF-06 [P need] |
| DF-08 | Mapping status per field and code; assignments with effective value and source [W] | TV-03, TV-05, TV-06, TV-07 [W] | Ambiguity surfaced, never guessed (BR-004, AIB-009); TV-08 | Effective value and its source after inheritance (PRC-02 S7, S9; SOL-003 9.1) [W] |
| DF-09 | SOL-003 section 8.2 illustrative inputs: field names, descriptions, non-sensitive samples; client code, description, catalogue extract; finding text, rule reference; masked value context [W, illustrative, not a specification]. Allowed fields G (PCR-013, G-15) | Minimise and mask (TV-31); mark output as suggestion (TV-32) [W]; masking technique G | Output untrusted (SG-08); never auto-accepted (FS-09); accepted values revalidated (AIB-004) | Suggestion, record and field, decision and deciding person recorded (AIB-010, SOL-003 8.2) [W] |
| DF-10 | Accept, edit or reject outcomes; resolved or flagged assignments (PRC-02 D1, D2) [W] | Human edit of IC-10 [W] | TV-08, TV-09 | Deciding person recorded (AIB-008) [W] |
| DF-11 | Findings per record and field with limitations [W]; field-level request content G (G-05, DEC-009) | None in the solution; evaluation in XC-P03 [W] | TV-10, TV-11, TV-12 [W]; result completeness signal P need (SOL-004 6.1) | Finding tied to record, field and rule reference [W]; engine identity G-02 |
| DF-12 | Banking data [W]; statutory data G | None stated | Provider governed before use (SG-12) [W] | G |
| DF-13 | What the dry run reproduces D (DEC-016) | None in the solution; simulation in XC-P03 [W] | TV-13; no live effect (BR-006) [W]; proof of no live effect G | Results with stated limitations [W] |
| DF-14 | Eligible records with validation and dry-run outcomes; records with findings, with record, field and reason (PRC-03 handoffs) [W] | Routing only (TV-14) | Failed checks cannot be silently bypassed (PA-07, PRC-03 S11) [W] | Reason per record [W] |
| DF-15 | Correction, bulk-fix scope with affected records and fields (BR-007) [W]; eligible bulk fields D (DEC-019) | TV-17, TV-18, TV-20 [W] | TV-18 eligibility (PRC-05 D2); TV-19 authorisation | "A record of each correction and bulk fix" (PRC-05 outputs) with deciding person [W] |
| DF-16 | Corrected records only [W] | None | TV-21; stale findings marked (TV-15, EXC-11 proposed) | Revalidation outcome recorded (EXC-11 resolution evidence) [W] |
| DF-17 | Decision and deciding person [W]; request content G | None | Authority checked before effect (SOL-003 section 10) [W]; model D (DEC-007) | Deciding person recorded (SG-03, AIB-008) [W] |
| DF-18 | Eligible profile content P; outcome content G (SOL-004 5.3) | None stated; whether data is copied, referenced or transformed depends on AD-01, AD-02 (SOL-002 4.9) [D] | TV-22 immediately before commit [W]; safe repeat G-01 | Eligibility and approval reference with outcome (SOL-003 section 11) [W] |
| DF-19 | Records whose activation failed, isolated (PRC-04 handoff) [W] | None | None | Failure reason returned by the counterpart G |
| DF-20 | Activated, failed and attention-required records; reason or next action (PRC-06 S1, S2) [W] | TV-26 aggregation [W] | Batch still processing is not shown as complete (PRC-06 S1) [W] | Outcome tied to batch and record [W] |
| DF-21 | Mapping changes, corrections, validation results, approvals, outcomes (PRC-06 S3), AI suggestions and decisions (AIB-010) [W]; required events D (DEC-008, G-09) | TV-27 [W] | None stated [G] | Traceability from each activated record to source, mappings, assignments, findings, corrections, approvals and deciders (SOL-002 4.7) [W] |
| DF-22 | IC-15 within DEC-008 scope [D] | Export form G | G | G |
| DF-23 | G | None | Authentication before access (SG-01) [W] | Identity used for attribution [W need] |
| DF-24 | G | None | None | G |
| DF-25 | Not applicable | Disposal method G | G | G |
| DF-26 | G (DEC-005, DEP-007) | Aggregation into measures P | G | G |
| DF-27 | G | Not designed | Not designed | Not designed |

### 4.3 Dependencies, security, retention and failure

| DF | Dependencies | Security, privacy, access, integrity and governance | Retention and residency | Failure and exception behaviour [status] |
| :-- | :-- | :-- | :-- | :-- |
| DF-01 | CAP-011; AR-01; LBB-02, LBB-16; VS-01; PRC-01; I-4; DEP-006, ASM-004, DEC-009, DEC-003 | Entire sensitive record set enters here (CON-004); SG-08; CON-007, OOS-001; classification unvalidated | Retention of rejected input G (DEC-008); DEC-001 applies, location G | FS-06, EXC-01 file-level reason, no record processing [W] |
| DF-02 | CAP-012; AR-01; LBB-02; VS-01; PRC-01 | Access per role (DEC-007) [D] | DEC-008 [D] | None stated [G] |
| DF-03 | CAP-010, CAP-022; AR-01, AR-05; LBB-06, LBB-13; VS-01 to VS-06 | BR-002 | DEC-008 | EXC-20 batch abandoned or not resumed; resume or abandon D (DEC-011, Q-02) |
| DF-04 | CAP-011; LBB-02, LBB-01 | Reason must not expose more detail than the role permits (BR-009) [P] | Retention G | EXC-01 [W] |
| DF-05 | CAP-011; LBB-02, LBB-13; AD-02 for where LBB-13 sits | CON-004, CON-007, BR-002 (LBB-13 controls) | Working state until commit; placement D (AD-02); DEC-001 location G | None stated |
| DF-06 | CAP-014; AR-02; LBB-03, LBB-16; VS-02; PRC-02; I-5; DEP-002, ASM-010, G-11 | SG-07; masked extract may go to LBB-11 for AI-002 (AIB-005) | DEC-001 location G | FS-07, EXC-03: unresolved and visible, never guessed [W] |
| DF-07 | CAP-016, CAP-017; AR-02; LBB-03, LBB-16; VS-02; I-6; DEP-003, ASM-005, DEC-013, G-11 | SG-07; AI-005 stays rejected; organisational structure, classification unvalidated | DEC-001 location G | FS-07, EXC-04 [W]; RSK-009 wrong inheritance |
| DF-08 | CAP-013 to CAP-018; AR-02; LBB-03, LBB-13; VS-02; PRC-02 | BR-004, AIB-009, SG-07; CON-005 | DEC-008 | EXC-02, EXC-03, EXC-04 [W] |
| DF-09 | CAP-013, CAP-014, CAP-025; AR-11; LBB-11, LBB-12, LBB-10, LBB-14; AI-001 to AI-004; DEC-014 | AIB-001 to AIB-012; SG-04 to SG-06, SG-09; masking pending PCR-013; no LBB-12 edge to LBB-04, LBB-05, LBB-07, LBB-09, LBB-16 or any XC-P (SOL-003 8.2) | Processing location G (G-03, DEC-001, IAF-06); retention of contribution records DEC-008 | FS-08 manual path, no stage waits (AIB-012, CON-006); FS-09 invalid or uncertain output needs manual review (EXC-05) [W] |
| DF-10 | CAP-015, CAP-018; AR-02, AR-09; LBB-01, LBB-09; PRC-02 D1 to D3; IX-01 if required | SG-03, AIB-008; authority D (DEC-007) | DEC-008 | Held for further review (PRC-02 D3); EXC-23 dispute route G (DF-C3) |
| DF-11 | CAP-019, CAP-020, CAP-035 to CAP-038; AR-03; LBB-05, LBB-04, LBB-16; VS-03; PRC-03; I-1; DEP-001, DEP-008, DEC-015, G-02 | IC-01 to IC-05 leave the boundary; minimisation to what the check needs P (CON-004, SG-02); SG-08 on results; AIB-011 | DEC-001 applies; engine location G (G-03) | FS-01, EXC-09 limitation never a pass, record not eligible for that check [W]; FS-10 rule evaluation failure by analogy (SAF-07) [W]; EXC-06, EXC-07, EXC-08 failed checks [W]; Q-03 escalation G |
| DF-12 | CAP-038; LBB-05, LBB-16; I-7; DEP-006, DEP-009, DEC-004, G-12 | Highest exposure if used: banking data to a third party [P, SOL-004]; SG-12; BR-009; governance owners G-15 | DEC-001 and provider residency G | Absent or unavailable: limitation [W]; blocking effect D (DEC-006) |
| DF-13 | CAP-021; AR-04; LBB-05, LBB-16; VS-03; I-2; DEP-004, ASM-006, DEC-015, DEC-016 | BR-006; assurance of no live effect must come from XC-P03 owners (G-02) | As DF-11 | FS-02, EXC-10 limitations visible; whether activation may proceed D (DEC-006, DEC-016, Q-06) |
| DF-14 | CAP-020, CAP-022; LBB-04, LBB-06; PRC-03 D1, D2; DEC-006 | AIB-002 deterministic eligibility | DEC-008 | Records wait or go to PRC-05 if the gate is not passed (PRC-03 D2) [W]; FS-13 batch stop conditions D |
| DF-15 | CAP-025 to CAP-027, CAP-032; AR-06, AR-09; LBB-08, LBB-09, LBB-11; VS-05; PRC-05; DEC-019, DEC-020, DEC-007 | OOS-015 no automatic change to sensitive values; BR-007; BR-009; AI-009 rejected; STK-011 consulted (inferred) | DEC-008; DEP-009 | EXC-15 manual investigation; EXC-17 field not permitted; EXC-18 awaiting authorisation [W] |
| DF-16 | CAP-026; LBB-06, LBB-05; revalidation loop (OPS-002); I-1 reused; Q-07 | BR-005 | As DF-11 | EXC-16 revalidation still fails; EXC-11 stale findings [W] |
| DF-17 | CAP-031; AR-09; LBB-09, LBB-16; VS-04; IX-01; DEC-007, Q-01, G-07, PCR-010, PCR-012 | No default approval (SOL-004 6.9); AIB-007, AI-008 rejected; decider identity relies on IX-02; non-repudiation not claimed [P] | DEC-008 | FS-11, EXC-18, EXC-19: decision waits; records eligible, not activated [W] |
| DF-18 | CAP-023, CAP-024; AR-05; LBB-07, LBB-04, LBB-09, LBB-16; VS-04; I-3; DEP-005, AD-01, AD-02, G-01, DEC-017 | The only write to a system of record; least privilege for the path P (SG-02); AIB-007; BR-001, BR-003, BR-008; CON-002, CON-003 | DEC-001; one system of record, no competing copy (EAR-03) [W] | FS-05, EXC-12 isolate; FS-03 pause; FS-04, EXC-14 hold for safe-retry check (PRC-04 D3); FS-12 keep completed outcomes; FS-13, EXC-13 batch stop [W, D] |
| DF-19 | CAP-023, CAP-025; LBB-07, LBB-06, LBB-08 | BR-002 | DEC-008 | Feeds EXC-12 handling [W] |
| DF-20 | CAP-028; AR-07; LBB-15, LBB-01, LBB-10; VS-06; PRC-06 | BR-009, SG-02; detail filtered by role | DEC-008 | EXC-21 unresolved records stay visible; cohort go-live D (Q-04) |
| DF-21 | CAP-029; AR-07; LBB-14; all VS; A-06 | SG-09, SG-10, AIB-008, AIB-010; not immutable (OOS-016); IC-14 kept distinct from AI contribution records within IC-15 | Retention D (DEC-008, OOS-017) | FS-14 hold the action whose evidence cannot be recorded [P via SOL-003, SAF-08, SPC-05] |
| DF-22 | CAP-029, CAP-034; LBB-14, LBB-16; IX-03; DEC-008, G-09, DEP-009 | SG-09, SG-10, SG-12; viewing rights D | Retention and export D (DEC-008); DEC-001 applies, location G | Failure to supply while LBB-14 holds the evidence: behaviour G (SOL-004 6.11) |
| DF-23 | CAP-033; AR-10; LBB-10, LBB-16; IX-02; DEP-009, G-13, G-14 | SG-01, SG-02, BR-009, CON-004; no anonymous path; tenant isolation G-14 | DEC-001 location G | Unavailable: no access [W]; effect on in-progress work G |
| DF-24 | LBB-10, LBB-11; SG-06; AIB-006; PCR-013; G-15; IPC-01 | Policy owner unnamed (G-15) | G | None stated [G] |
| DF-25 | CAP-034; AR-10; LBB-10, LBB-14; PRC-06 S6 | CON-004, SG-12, OOS-017 | No period set; residency G | G |
| DF-26 | CAP-030; AR-08; LBB-15, LBB-16; I-9; DEP-007, ASM-011, DEC-023, DEC-005 | OOS-018; CON-004 if support data holds personal data [P] | DEC-001 if personal data; G | Unavailable: measures not reported; activation unaffected [W] |
| DF-27 | VSB-01; I-8; DEC-021, Q-04 | OOS-002; not assessed, outside the boundary | Not assessed | Not designed |

### 4.4 Evidence status per attribute, provenance and open questions

Attribute order: origin, destination, direction, trigger, content, transformation, validation, provenance, security, retention and residency, failure.

| DF | Status per attribute | Source provenance | Open question or human decision |
| :-- | :-- | :-- | :-- |
| DF-01 | A, W, W, W, G, W, W, P, C, G, W | SOL-004 5.4, 6.4; SOL-003 10; OPS-002 PRC-01 | DEC-009, DEC-003; who initiates; how historical content is detected |
| DF-02 | W, W, W, W, D, W, G, P, D, D, G | OPS-002 PRC-01 S2; SOL-003 9.2 | DEC-010, PCR-011 |
| DF-03 | C, W, W, W, G, W, G, W, W, D, D | SOL-003 9.1, 9.2, 5.2; OPS-002 PRC-01 S1, S6; Task 04.5 review | G-16; DEC-011 |
| DF-04 | W, W, W, W, W, W, A, P, P, G, W | OPS-002 PRC-01 S4, D1, S5, outputs | Whether the inspection result is a named concept (DPC-02) |
| DF-05 | W, W, W, W, G, W, W, W, W, D, G | OPS-002 PRC-01 handoff; SOL-003 9.1 | AD-02 |
| DF-06 | A, W, W, W, A, W, A, P, W, G, W | SOL-004 5.5; SOL-003 10 | G-11, DEC-012 |
| DF-07 | A, W, W, W, A, W, A, P, W, G, W | SOL-004 5.6; SOL-003 10 | DEC-013, G-11, IPC-07 |
| DF-08 | W, W, W, W, W, W, W, W, W, D, W | OPS-002 PRC-02; SOL-003 9.1, 9.2 | DEC-012, DEC-013 |
| DF-09 | W, W, W, D, W (illustrative), W, W, W, W (pending PCR-013), G, W | SOL-003 5.2, 8.2, 11; BIZ-007 AIB; OPS-002 PRC-02 S2, S5, PRC-05 S2, S3 | DEC-014, PCR-013, IAF-06, G-15 |
| DF-10 | W, W, D, W, W, W, W, W, W, D, W | OPS-002 PRC-02 S3 to S10, D1 to D3 | DEC-007 for release authority |
| DF-11 | W, W, W, W, W (findings), W, W, W, P (minimisation), G, W | SOL-004 5.1, 6.1; OPS-002 PRC-03 | DEC-015, G-02, Q-03, Q-08 |
| DF-12 | W, G, W (out), P (return), G, G, W, G, P, G, W | SOL-004 5.7, 6.6 | DEC-004, G-12, IAF-08 |
| DF-13 | W, A, W, W, D, W, W, W, G, G, W | SOL-004 5.2, 6.2; OPS-002 PRC-03 S9 | DEC-016, Q-06, Q-07, ASM-006 |
| DF-14 | W, W, W, D (gate), W, W, W, W, W, D, W | OPS-002 PRC-03 S7, S10, S11, D1, D2, handoffs | DEC-006, Q-06 |
| DF-15 | W, W, W, W, W, W, D, W, W, D, W | OPS-002 PRC-05; OPS-003 EXC-15 to EXC-18 | DEC-019, DEC-020, DEC-007 |
| DF-16 | W, W, W, W, W, W, W, W, W, G, W | OPS-002 revalidation loop, PRC-05 S8; OPS-003 EXC-11, EXC-16 | Q-07 |
| DF-17 | W, G, W (decision), W, W, W, D, W, P, D, W | SOL-004 5.10, 6.9; OPS-002 PRC-04 S2, D1 | DEC-007, Q-01, IAF-07 |
| DF-18 | W, D, W, W, P and G, D, W, W, P, W, W and D | SOL-004 5.3, 6.3; SOL-003 7.5, 10, 11; OPS-002 PRC-04 | AD-01, AD-02, G-01, DEC-017, Q-05, DEC-011 |
| DF-19 | W, W, W, W, W, W, G, G, W, D, W | OPS-002 PRC-04 handoff | None beyond DEC-008 |
| DF-20 | W, W, W, W, W, W, W, W, W, D, W | OPS-002 PRC-06 S1, S2; SOL-003 9.2 | Q-04, DEC-008 |
| DF-21 | W, W, W, A and W, D, W, G, W, W, D, P | OPS-002 PRC-06 S3; SOL-003 5.2, 11, 12; SOL-002 4.7 | DEC-008, SPC-05 |
| DF-22 | W, G, W, G, D, G, G, G, W, D, G | SOL-004 5.12, 6.11 | DEC-008, G-09, IPC-04 |
| DF-23 | G, W, W, W, G, W, W, W, W, G, W | SOL-004 5.11, 6.10 | G-13, G-14 |
| DF-24 | W and G, W, W and G, W, G, W, G, G, G, G, G | SOL-003 5.2, 11; SOL-004 6.13 | G-15, IPC-01, PCR-013 |
| DF-25 | W, P, P, D, P, G, G, G, C, D, G | OPS-002 PRC-06 S6; SOL-003 11 | DEC-008 |
| DF-26 | A, D, D, D, G, P, G, G, P, G, W | SOL-004 5.9, 6.8; OPS-002 PRC-06 S7 | DEC-023, DEC-005, DEP-007 |
| DF-27 | W, W, W, W, G, G, G, G, G, G, G | SOL-004 5.8, 6.7; SOL-003 10 | DEC-021, Q-04, IPC-03 |

### 4.5 Candidate and unresolved routes [G]

These are recorded so that the gaps stay visible. None is a flow, and none appears as an established arrow in section 7.

| DF-C | Route | Basis | Status | Evidence needed |
| :-- | :-- | :-- | :-- | :-- |
| DF-C1 | User notification when a batch needs attention | PA-09 progress implies a need; LBB-06 attention states (SOL-004 6.12) | G; channel and recipients unknown | Product owner decision (IPC-05) |
| DF-C2 | Suspected fraud or risk indicator in banking details | EXC-22: hold the record, route for human review; investigator and destination unresolved | G (G-17, Q-09) | Owner of risk investigation |
| DF-C3 | Dispute of a mapping, assignment, finding or outcome | EXC-23: record the dispute, keep the record out of activation; owner unresolved | G (G-17, Q-10) | Dispute owner and escalation |
| DF-C4 | Escalation of an unresolved tax or withholding finding | Q-03 | G; depends on DEC-001 | Jurisdiction, then compliance owner |
| DF-C5 | XC-P06 as a direct source of IC-01 to IC-07 | OOS-003 names XC-P06 only as not replaced (SOL-004 6.13) | G (IAF-10) | Client confirmation (IPC-08) |
| DF-C6 | Masked AI input crossing the boundary to a model outside it | SOL-004 6.13, IAF-06 | G; would bypass LBB-16 mediation | DEC-014, G-03, SG-12 governance (IPC-02) |

## 5. Producer and Consumer Matrix

Producers and consumers are taken from SOL-003 sections 5.2, 9.1 and 9.2 and SOL-004 section 8 [W]. Production or consumption does not establish ownership; no owner is inferred (EPC-05). "Held in" names the logical holder, not a data store.

| IC | Supported producer | Supported consumer | Held in | External relationship | Direction status | Evidence | Gaps |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| IC-01 | XC-P05 via LBB-02 | LBB-03, LBB-05, LBB-07 | LBB-13 | I-4 in; I-1, I-2, I-3 out | W | SOL-003 9.2; SOL-004 8 | Fields, classification, owner, residency |
| IC-02 | XC-P05 via LBB-02 | LBB-05 | LBB-13 | I-4 in; I-1, I-2 out | W | As IC-01 | As IC-01 |
| IC-03 | XC-P05 via LBB-02 | LBB-05 | LBB-13 | I-4 in; I-1, I-2 out | W | As IC-01 | As IC-01; jurisdiction DEC-001 |
| IC-04 | XC-P05 via LBB-02 | LBB-05 | LBB-13 | I-4 in; I-1 out; I-7 out only if a provider exists | W; I-7 G | As IC-01 | Provider G-12; masking in I-1 G (DFF-11) |
| IC-05 | XC-P05 via LBB-02 | LBB-05 | LBB-13 | I-4 in; I-1 out | W | As IC-01 | As IC-01 |
| IC-06 | XC-P07 (reference); XC-P05 (client codes) | LBB-03; LBB-11 masked | LBB-13 | I-5 in (A, ASM-010); client codes in through I-4 | W, A; I-4 route C, review decision (DFF-03 resolved) | SOL-002 4.2; SOL-003 9.2 | Catalogue owner G-11 |
| IC-07 | XC-P08 (hierarchy); XC-P05 (client entities) | LBB-03 | LBB-13 | I-6 in; I-4 in for client entities (A, ASM-005) | W, A | As IC-06 | Hierarchy source DEC-013; jurisdiction source IAF-09 |
| IC-08 | LBB-06; LBB-02 contributes the initial inspection result | LBB-01, LBB-15 | LBB-13 | None | C for producer, review decision (DFF-01 resolved) | SOL-003 9.1, 9.2 | States G-16 |
| IC-09 | LBB-02, from STK-001 | LBB-03, LBB-05 | LBB-13 | None; shaping of I-1 to I-3 content P | W | SOL-003 9.2 | Content D (DEC-010) |
| IC-10 | LBB-03, with STK-001 decisions | LBB-04, LBB-05, LBB-14 | LBB-13 | None; shaping of I-1 to I-3 content P | W | SOL-003 9.2; OPS-002 PRC-02 | DEC-012, DEC-013 |
| IC-11 | LBB-05 with XC-P03; LBB-04 adds severity and eligibility | LBB-06, LBB-08, LBB-01; LBB-04 and LBB-07 for eligibility (SOL-003 5.2, 7.5) | LBB-13 | I-1, I-2 in; I-7 result P | W | SOL-003 9.2, 5.2; SOL-004 8 | Severity classes DEC-006; completeness signal P need |
| IC-12 | LBB-07, from XC-P01 or XC-P04 outcome | LBB-06, LBB-13, LBB-14, LBB-15 | LBB-13 | I-3 in | W | SOL-003 9.2; SOL-004 5.3 | Outcome content G; counterpart IAF-03 |
| IC-13 | LBB-08, with STK-001 | LBB-05, LBB-14 | LBB-13 | None | W | SOL-003 9.2 | DEC-019, DEC-020 |
| IC-14 | LBB-09, from the deciding person or authority | LBB-07, LBB-08, LBB-14 | LBB-14 | IX-01 in (decision); request out G | Proposed (PCR-010); direction IAF-07 | SOL-003 9.2; SOL-004 5.10 | DEC-007, Q-01, G-07 |
| IC-15 | LBB-14; AI contributions recorded by LBB-11 | LBB-01, LBB-15; reviewer STK-006 | LBB-14 | IX-03 out | W; scope D (DEC-008) | SOL-003 5.2, 9.2; SOL-004 5.12 | G-09; IX-03 trigger IAF-04 |
| IC-16 | LBB-15, from I-9 inputs | STK-004, STK-003 (actors, delivery G) | Not stated [G] | Produced from I-9 inputs; internal | D (DEC-023) | SOL-003 9.2; SOL-004 8 | DEC-005, DEP-007 |

IC-14 and the AI contribution records within IC-15 are distinct: IC-14 is an authorised human decision with its deciding person (AIB-008), while an AI contribution record documents a suggestion and the human decision on it (AIB-010) and carries no authority (AIB-002). No flow converts one into the other.

## 6. Transformation and Validation Register

Only operations supported by OPS-002, OPS-003, SOL-003 or SOL-004 appear. Performer type follows the OPS-002 classification: DETERMINISTIC, AI_SUPPORTED, HUMAN_REVIEW or RESERVED_HUMAN_DECISION.

| TV | Operation and purpose | IC in, out | PRC step | Performer type | Governing rule or control | Provenance need | Exception route | Status | Source |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| TV-01 | Inspect input structure and report whether it can be read | IC-01 to IC-07 in; inspection result out (unnamed, G) | PRC-01 S4, D1 | Deterministic; rules owned by STK-004 [A] | CON-001, SG-08 | Reason tied to input [P] | EXC-01, FS-06 | W; rules D (DEC-009) | OPS-002 |
| TV-02 | Exclude historical payroll content | IC-01 to IC-07 | Not assigned to a step | G | CON-007, OOS-001 | G | G | C rule; G mechanism | SOL-004 6.4 |
| TV-03 | Map recognised source fields; mark unmapped or review | IC-01 to IC-05 in; IC-10 out | PRC-02 S1 | Deterministic | BR-004 | Source field to target field | EXC-02 | W; required fields D (DEC-012) | OPS-002 |
| TV-04 | Review field mappings and suggestions | IC-10 | PRC-02 S2, S3, D1 | AI_SUPPORTED (S2, optional); HUMAN_REVIEW (S3) | AIB-002, AIB-003, AIB-009, AIB-010 | Decision and deciding person | EXC-02, EXC-05 | W; AI D (DEC-014) | OPS-002 |
| TV-05 | Map pay codes against the catalogue; mark unknown, conflicting, ambiguous | IC-06 in; IC-10 out | PRC-02 S4, S5, S6 | Deterministic (S4); AI_SUPPORTED (S5); HUMAN_REVIEW (S6) | BR-004, AIB-009 | Client code to reference code, reference version [P] | EXC-03, FS-07 | W; A (ASM-010) | OPS-002; SOL-004 5.5 |
| TV-06 | Resolve entity hierarchy and inherited settings, showing effective value and source | IC-07 in; IC-10 out | PRC-02 S7 | Deterministic | BR-004, SG-07 | Effective value and its source | EXC-04, FS-07 | W; which settings inherit D (DEC-013) | OPS-002 |
| TV-07 | Assign jurisdiction context from the authoritative source | IC-07 or G in; IC-10 out | PRC-02 S8 | Deterministic | AI-005 rejected; CON-005 | Source of the assignment | EXC-04 | W; source G (IAF-09); DEC-001 | OPS-002 |
| TV-08 | Review assignments and resolve flagged records | IC-10 | PRC-02 S9, D2 | HUMAN_REVIEW | BR-004 | Decision and deciding person | EXC-04, EXC-23 | W; A for roles | OPS-002 |
| TV-09 | Release reviewed mappings and assignments to validation | IC-10 in; IC-14 out | PRC-02 S10, D3 | RESERVED_HUMAN_DECISION | DEC-007 | Deciding person (AIB-008) | Held for further review | W; authority D | OPS-002 |
| TV-10 | Validate data and configuration, compensation, tax and withholding, benefits, banking | IC-01 to IC-05, IC-09, IC-10 in; IC-11 out | PRC-03 S2 to S6 | Deterministic, through XC-P03 (I-1) | CON-002, AIB-011, AI-006 rejected; S6 "without exposing full values" | Finding to record, field and rule | EXC-06 to EXC-09, EXC-22 | W; DEC-015 | OPS-002; SOL-004 5.1 |
| TV-11 | Classify findings by severity and decide eligibility | IC-11 | PRC-03 S7, D1 | Deterministic (LBB-04) | BR-001, BR-003; policy D (DEC-006) | Severity rule applied | EXC-06 to EXC-08 | W; policy D | OPS-002; SOL-003 5.2 |
| TV-12 | Show results per record and field; report unevaluated rules as limitations | IC-11 | PRC-03 S8 | Deterministic | EXC-09 | Limitation tied to rule and record | EXC-09, FS-01 | W | OPS-002 |
| TV-13 | Run the non-committing dry run | Candidate records in; IC-11 out | PRC-03 S9 | Deterministic, through XC-P03 (I-2) | BR-006; AI-007 rejected, AIB-011 | Results with stated limitations | EXC-10, FS-02 | W; A (ASM-006); D (DEC-016) | OPS-002 |
| TV-14 | Review results and route; dry-run gate if required | IC-11; IC-14 if gated | PRC-03 S10, S11, D2 | HUMAN_REVIEW (S10); Deterministic (S11); RESERVED_HUMAN_DECISION (D2) | PA-07; BR-006 | Gate decision and decider | Records wait or go to PRC-05 | W; gate D (Q-06, DEC-016) | OPS-002 |
| TV-15 | Mark findings stale after an upstream change | IC-10 change in; affected IC-11 | PRC-03 S1 | Deterministic (System) | BR-005 | Which mappings changed and which records they affect | EXC-11 | W, proposed | OPS-003 EXC-11; SOL-003 7.3 |
| TV-16 | Diagnose a failing record; optional plain-language explanation | IC-11 in | PRC-05 S1, S2 | HUMAN_REVIEW; AI_SUPPORTED (AI-003, explains only) | AIB-002, AIB-004 | Explanation shown, record and field (SOL-003 8.2) | EXC-15 | W; AI D (DEC-014) | OPS-002 |
| TV-17 | Correct a single record; optional corrective draft | IC-11 in; IC-13 out; corrected values | PRC-05 S3, S4, D1 | AI_SUPPORTED (AI-004); HUMAN_REVIEW | BR-005, OOS-015; never silently changes data (PA-12) | Suggestion, decision, resulting value, decider | EXC-15 | W | OPS-002; SOL-003 8.2 |
| TV-18 | Prepare and preview a bulk fix; check field eligibility | IC-13 | PRC-05 S5, D2 | HUMAN_REVIEW; Deterministic (D2) | BR-007; AI-009 rejected; DEC-019 | Affected records and fields shown before application | EXC-17 | W; eligible fields D | OPS-002 |
| TV-19 | Authorise a sensitive change or bulk fix | IC-13 in; IC-14 out | PRC-05 S6, D3 | RESERVED_HUMAN_DECISION | BR-007, BR-009; DEC-007, DEC-008 | Deciding person | EXC-18 | W; authority D | OPS-002 |
| TV-20 | Apply the correction or approved bulk fix to selected records and fields only | IC-13 in; corrected IC-01 to IC-05 values in LBB-13 | PRC-05 S7 | Deterministic | BR-007 | Correction linked to its decider (SOL-003 9.1) | None stated | W | OPS-002 |
| TV-21 | Submit and revalidate corrected records only | Corrected records; IC-11 | PRC-05 S8 to PRC-03 S1 | Deterministic | BR-005 | Revalidation outcome recorded | EXC-16 | W; dry-run repeat D (Q-07) | OPS-002 |
| TV-22 | Confirm eligibility is current and approval recorded immediately before commit | IC-11, IC-14 | PRC-04 S4 | Deterministic (LBB-07) | BR-001, BR-003, EXC-11; DEC-007; A-05 | Eligibility and approval reference with outcome | Record not committed, others continue | W | SOL-003 7.5 |
| TV-23 | Commit per record and capture the outcome | Eligible profile out [P]; IC-12 in | PRC-04 S3, S4 | Deterministic, through XC-P01 or XC-P04 (I-3) | BR-002, BR-008, CON-003, AIB-007 | Outcome tied to record and batch | EXC-12, EXC-14, FS-03 to FS-05 | W; G-01 | OPS-002; SOL-004 5.3 |
| TV-24 | Evaluate batch-stop conditions | IC-11, IC-12 | PRC-04 S5, D2 | Deterministic | BR-002; CON-008; DEC-006 | Reason and affected scope | EXC-13, FS-13 | W; conditions D | OPS-002 |
| TV-25 | Recover interrupted processing; safe-retry check | IC-12 | PRC-04 S7, D3 | HUMAN_REVIEW (STK-005, A-04) | BR-008; DEC-017 | Do not claim completion without confirmation | EXC-14, FS-04, FS-12 | W; D (DEC-017, Q-05) | OPS-002 |
| TV-26 | Summarise batch and per-record outcomes with reason or next action | IC-08, IC-12 in | PRC-06 S1, S2 | Deterministic | BR-002 | Outcome to record and batch | EXC-21 | W | OPS-002 |
| TV-27 | Record changes, corrections, results, approvals and outcomes | IC-10 to IC-14 in; IC-15 out | PRC-06 S3; throughout (A-06) | Deterministic | SG-10, AIB-008, AIB-010; OOS-016 | Full traceability per SOL-002 4.7 | FS-14 [P] | W; scope D (DEC-008) | OPS-002; SOL-003 11 |
| TV-28 | Limit visibility of sensitive detail to authorised roles | All held IC | PRC-06 S5, D1 | Deterministic; rules owned by STK-011 [A] | BR-009, SG-02, CON-004 | Access decision [W need] | Detail withheld | W; rules D (DEC-008) | OPS-002 |
| TV-29 | Keep data only as long as agreed | All held IC | PRC-06 S6 | Deterministic | CON-004, OOS-017 | G | G | W; rules D (DEC-008) | OPS-002 |
| TV-30 | Report outcomes against the target metrics | I-9 inputs; IC-16 out | PRC-06 S7 | Deterministic | OOS-018 | G | Measures not reported | D (DEC-023, DEC-005) | OPS-002 |
| TV-31 | Minimise and mask AI inputs before any model call | Subsets of IC-01 to IC-07, IC-11 in; masked input set out | PRC-02 S2, S5; PRC-05 S2, S3 (mediation) | Deterministic (LBB-11) | AIB-005, AIB-006, SG-06; OOS-005 | "Masking applied, not values" (SOL-003 11) | FS-08 | W; pending PCR-013; technique G | SOL-003 5.2, 11 |
| TV-32 | Mark AI output as a suggestion and record it with the human decision | Suggestion in; IC-15 contribution record out | As TV-31 | Deterministic (LBB-11) | AIB-002, AIB-003, AIB-010, SG-09 | Suggestion, record, field, decision, decider | FS-09, EXC-05 | W | SOL-003 5.2, 8.2 |

## 7. Logical Data-Flow Models and Mermaid Source

### 7.1 Selection

Six views were selected from the eight candidates. View A gives the whole lifecycle. Views B and C are merged into Model 2 because intake, mapping and validation form one inbound chain through LBB-13; view D is drawn separately because the single-record revalidation loop is the rule most easily broken. Views E, F and G each have a distinct control boundary (single write path, AI mediation, access and evidence) and are drawn separately. View H is presented as the table in section 11 rather than a diagram, because failure behaviour is a property of each flow and is clearer per row than as a seventh graph.

All diagrams use Mermaid 8.8.0 compatible `graph` syntax: quoted labels, `classDef` and `class` statements, no `:::` shorthand, no bidirectional edges, no click or link directives. Boxes are logical responsibilities, actors or modelled capabilities, never systems, stores, APIs or products. An arrow means only that the cited source supports information moving in that direction; it implies no ordering beyond the cited step, no concurrency, no transactionality and no guarantee.

Shared legend for all models: solid arrow, information movement supported by W evidence; dashed arrow, conditional, assumed or decision-dependent movement (label states why); solid box border, logical block or W capability; dashed grey border, A or G capability; red dashed border, gap with no established flow; blue fill, inside the solution boundary. Edge labels use the prompt's terms where they apply: "direction G", "candidate input only", "dependency only", "P proposal" and "system exchange not evidenced".

### 7.2 Model 1: End-to-end information lifecycle (view A)

```mermaid
graph LR
    %% SOL-005 Model 1. DRAFT. Logical only. Not a system or storage design.
    classDef sol fill:#e8f0fe,stroke:#1a56db
    classDef ext fill:#ffffff,stroke:#1a56db
    classDef unv fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef gap fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    P05["XC-P05 Client source systems - A"]
    subgraph SOL [Solution boundary - placement D, AD-01]
        V1["VS-01 Prepare batch - LBB-02, IC-08, IC-09"]
        V2["VS-02 Map and resolve - LBB-03, IC-10"]
        V3["VS-03 Validate and simulate - LBB-05, LBB-04, IC-11"]
        V4["VS-04 Process and partially activate - LBB-07, IC-12"]
        V5["VS-05 Remediate - LBB-08, IC-13"]
        V6["VS-06 Review results - LBB-15, LBB-14, IC-15"]
        L13["LBB-13 Working state IC-01 to IC-13"]
    end
    P78["XC-P07, XC-P08 References - A"]
    P03["XC-P03 Statutory engines"]
    P01["XC-P01 or XC-P04 System of record - AD-02"]
    P02["XC-P02 Payroll engine"]
    HIST["Historical payroll data - excluded CON-007"]
    P05 -->|"DF-01 I-4 IC-01 to IC-07 untrusted"| V1
    V1 -->|"DF-05"| L13
    P78 -->|"DF-06, DF-07 I-5, I-6"| V2
    L13 -->|"DF-08"| V2
    V2 -->|"DF-10 released IC-10"| V3
    V3 -->|"DF-11 I-1 IC-01 to IC-05"| P03
    P03 -->|"DF-11 IC-11 findings"| V3
    V3 -.->|"DF-13 I-2 conditional, Q-06"| P03
    V3 -->|"DF-14 eligible records"| V4
    V3 -->|"DF-14 records with findings"| V5
    V4 -->|"DF-18 I-3 eligible profile, P proposal"| P01
    P01 -->|"DF-18 IC-12 outcome"| V4
    V4 -->|"DF-19 isolated failures"| V5
    V5 -->|"DF-16 corrected records only, BR-005"| V3
    V4 -->|"DF-20 IC-08, IC-12"| V6
    V5 -->|"DF-20 unresolved records"| V6
    P01 -.->|"DF-27 I-8 boundary only, DEC-021"| P02
    class V1,V2,V3,V4,V5,V6,L13 sol
    class P03,P01,P02 ext
    class P05,P78 unv
    class HIST gap
```

Legend: the shared legend applies. HIST is deliberately unconnected: no historical payroll data moves in any direction (CON-007). The VS-05 to VS-03 arrow carries corrected records only; whether they repeat the dry run is Q-07 and is not drawn. DF-27 is a boundary observation outside LBB-16 (IAF-01), not a designed hand-off. History recording (DF-21) and access control are shown in Model 6.

### 7.3 Model 2: Intake, mapping, validation and dry run (views B and C)

```mermaid
graph LR
    %% SOL-005 Model 2. DRAFT. Logical only.
    classDef sol fill:#e8f0fe,stroke:#1a56db
    classDef ext fill:#ffffff,stroke:#1a56db
    classDef unv fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef gap fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef actor fill:#fff8e1,stroke:#8d6e00
    U1["STK-001 Payroll administrator"]
    P05["XC-P05 Client source systems - A ASM-004"]
    P06["XC-P06 Client HRIS - source role G"]
    P07["XC-P07 Pay-code catalogue - A ASM-010"]
    P08["XC-P08 Entity hierarchy - A ASM-005"]
    JUR["Jurisdiction reference source - G, IAF-09"]
    P03["XC-P03 Statutory engines - G-02"]
    P09["XC-P09 Providers - G-12, may not exist"]
    subgraph SOL [Solution boundary]
        B16["LBB-16 Integration coordination"]
        B02["LBB-02 Intake and inspection"]
        B03["LBB-03 Mapping and context"]
        B13["LBB-13 Working state"]
        B05["LBB-05 Validation and simulation"]
        B04["LBB-04 Rules and eligibility"]
    end
    P05 -->|"DF-01 I-4 untrusted SG-08"| B16
    P06 -.->|"DF-C5 candidate input only"| P05
    B16 -->|"DF-01"| B02
    U1 -->|"DF-02 IC-09"| B02
    B02 -->|"DF-04 inspection result"| U1
    B02 -->|"DF-05 IC-01 to IC-07, IC-09"| B13
    P07 -->|"DF-06 I-5 IC-06"| B16
    P08 -->|"DF-07 I-6 IC-07"| B16
    B16 -->|"DF-06, DF-07"| B03
    JUR -.->|"direction G"| B03
    B13 -->|"DF-08 source values"| B03
    B03 -->|"DF-08 IC-10 with effective value and source"| B13
    U1 -->|"DF-10 accept, edit, reject, release"| B03
    B13 -->|"DF-11 candidate records"| B05
    B05 -->|"DF-11 I-1 request"| B16
    B16 -->|"I-1 IC-01 to IC-05"| P03
    P03 -->|"I-1 IC-11 per record and field"| B16
    B16 -.->|"DF-13 I-2 conditional, no live effect BR-006"| P03
    B16 -.->|"DF-12 I-7 if a provider exists"| P09
    B16 -->|"findings untrusted until checked"| B05
    B05 -->|"IC-11 findings and limitations"| B04
    B04 -->|"DF-14 severity and eligibility"| B13
    class B16,B02,B03,B13,B05,B04 sol
    class P03 ext
    class P05,P06,P07,P08,P09 unv
    class JUR gap
    class U1 actor
```

Legend: the shared legend applies; the amber box is a human actor. An unavailable engine or a rule that cannot be evaluated returns a visible limitation, never a pass (FS-01, EXC-09); unavailable references leave mappings unresolved and visible (FS-07). The I-2 edge is dashed because the dry-run gate is D (Q-06, DEC-016, SAF-09) and dry-run support is A (ASM-006). The I-7 return path is P and is not drawn. The order I-4, then I-5 and I-6, then I-1 (SOL-002 6.3) is a dependency only and is not implied by the arrows.

### 7.4 Model 3: Findings, remediation and revalidation of corrected records only (view D)

```mermaid
graph TD
    %% SOL-005 Model 3. DRAFT. Logical only.
    classDef sol fill:#e8f0fe,stroke:#1a56db
    classDef actor fill:#fff8e1,stroke:#8d6e00
    classDef gap fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    B04["LBB-04 Rules - severity, eligibility, staleness"]
    B06["LBB-06 Orchestration"]
    B07["LBB-07 Commit coordination"]
    B08["LBB-08 Remediation"]
    B09["LBB-09 Approval enforcement"]
    B13["LBB-13 Working state"]
    B05["LBB-05 Validation"]
    B14["LBB-14 History and evidence"]
    U1["STK-001 Payroll administrator"]
    AUTH["Authoriser - UNRESOLVED DEC-007"]
    DISP["Dispute and fraud routes - G, Q-09 Q-10"]
    B04 -->|"DF-14 records with findings, IC-11"| B06
    B07 -->|"DF-19 isolated failure, IC-12"| B06
    B06 -->|"route to remediation"| B08
    B08 -->|"IC-11 reason per record and field"| U1
    U1 -->|"DF-15 correction or bulk-fix scope"| B08
    B08 -->|"bulk-fix field eligibility BR-007"| B04
    B08 -.->|"DF-15 sensitive or bulk change needing approval"| B09
    AUTH -.->|"IC-14 decision, no default"| B09
    B09 -->|"IC-14 authorised"| B08
    B08 -->|"TV-20 apply to selected records and fields only"| B13
    B08 -->|"IC-13"| B14
    B06 -->|"DF-16 corrected records only"| B05
    B05 -->|"IC-11 revalidation result"| B04
    B04 -->|"EXC-11 mark dependent findings stale"| B13
    class B04,B06,B07,B08,B09,B13,B05,B14 sol
    class U1,AUTH actor
    class DISP gap
```

Legend: the shared legend applies. Only corrected records travel on DF-16; completed records are not reprocessed and the batch is not restarted (BR-005, OPS-002 revalidation loop). Whether a corrected record also repeats the dry run is Q-07 and is not drawn. The authoriser edge is dashed because the authority model is D (DEC-007, Q-01). DISP is unconnected: EXC-22 and EXC-23 routes are G (DF-C2, DF-C3). Optional AI explanations and drafts for LBB-08 appear in Model 5.

### 7.5 Model 4: Approval, per-record commit and the VSB-01 boundary (view E)

```mermaid
graph LR
    %% SOL-005 Model 4. DRAFT. Logical only.
    classDef sol fill:#e8f0fe,stroke:#1a56db
    classDef ext fill:#ffffff,stroke:#1a56db
    classDef unv fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef actor fill:#fff8e1,stroke:#8d6e00
    U1["STK-001 requests activation, PRC-04 S1"]
    APR["Approval authority - D DEC-007, not an XC-P"]
    U5["STK-005 Operations user - A-04"]
    subgraph SOL [Solution boundary]
        B09["LBB-09 Approval enforcement"]
        B04["LBB-04 Eligibility"]
        B07["LBB-07 Commit coordination"]
        B16["LBB-16 Integration coordination"]
        B06["LBB-06 Orchestration"]
        B13["LBB-13 Working state"]
        B14["LBB-14 History"]
        B15["LBB-15 Reporting"]
    end
    P01["XC-P01 or XC-P04 - target D AD-02, G-01"]
    P02["XC-P02 Payroll engine - OOS-002"]
    U1 -->|"DF-17 request"| B09
    B09 -.->|"DF-17 decision request, direction G"| APR
    APR -.->|"DF-17 IC-14 decision and decider, IAF-07"| B09
    B09 -->|"IC-14"| B14
    B04 -->|"TV-22 eligibility current"| B07
    B09 -->|"TV-22 approval recorded"| B07
    B13 -->|"eligible record data"| B07
    B07 -->|"DF-18 one record, eligible profile P proposal"| B16
    B16 -->|"I-3 commit"| P01
    P01 -->|"I-3 IC-12 outcome"| B16
    B16 -->|"IC-12 or explicit unavailability"| B07
    B07 -->|"IC-12"| B06
    B07 -->|"IC-12"| B13
    B07 -->|"IC-12 with approval reference"| B14
    B07 -->|"IC-12"| B15
    B07 -->|"FS-04 unknown outcome held, PRC-04 D3"| U5
    P01 -.->|"DF-27 I-8 boundary only, system exchange not evidenced"| P02
    class B09,B04,B07,B16,B06,B13,B14,B15 sol
    class P01,P02 ext
    class APR unv
    class U1,U5 actor
```

Legend: the shared legend applies. LBB-07 commits once per eligible record, only after eligibility and approval are confirmed at the moment of commit (SOL-003 7.5). Whether eligibility or approval is itself transmitted through I-3 is G. There is no default approval: if the authority is unavailable or undefined, records stay eligible but not activated (FS-11, EXC-18, EXC-19). An unknown or partial outcome is never drawn as success or failure; the record is held for a person's safe-retry check (FS-04, EXC-14). Approval before processing (A-05) is an assumption and is not shown as a fixed order. Under AD-01 option A the LBB-16 to XC-P01 edge becomes internal to XC-P01 (SOL-004 5.3).

### 7.6 Model 5: AI suggestion through LBB-11 and LBB-12 (view F)

```mermaid
graph LR
    %% SOL-005 Model 5. DRAFT. Logical only. AI optional, D DEC-014.
    classDef sol fill:#e8f0fe,stroke:#1a56db
    classDef ai fill:#f3e8fd,stroke:#6a1b9a,stroke-dasharray: 5 5
    classDef actor fill:#fff8e1,stroke:#8d6e00
    classDef gap fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    B03["LBB-03 Mapping - AI-001, AI-002"]
    B08["LBB-08 Remediation - AI-003, AI-004"]
    B10["LBB-10 Access and data protection"]
    B11["LBB-11 AI advisory mediation - deterministic"]
    B12["LBB-12 Optional AI suggestion - suggests only"]
    B14["LBB-14 History IC-15"]
    B01["LBB-01 Experience - shown as suggestion"]
    U1["STK-001 decides accept, edit or reject"]
    B04["LBB-04, LBB-05 Deterministic validation"]
    LOC["Model location - G, IAF-06, DF-C6"]
    P11["XC-P11 Governance - no relationship ID, G-15"]
    P11 -.->|"DF-24 policy, direction G"| B10
    B10 -->|"DF-24 masking policy, pending PCR-013"| B11
    B03 -->|"DF-09 inputs a suggestion needs"| B11
    B08 -->|"DF-09 inputs a suggestion needs"| B11
    B11 -.->|"TV-31 masked input set only"| B12
    B12 -.->|"suggestion with uncertainty"| B11
    B11 -->|"TV-32 marked suggestion"| B03
    B11 -->|"TV-32 marked suggestion"| B08
    B03 -->|"suggestion for review"| B01
    B08 -->|"suggestion for review"| B01
    B01 --> U1
    U1 -->|"human decision"| B03
    U1 -->|"human decision"| B08
    B11 -->|"suggestion and human decision, AIB-010"| B14
    B03 -->|"accepted value as data, revalidated AIB-004"| B04
    B08 -->|"accepted correction as data, revalidated BR-005"| B04
    class B03,B08,B10,B11,B14,B01,B04 sol
    class B12 ai
    class U1 actor
    class LOC,P11 gap
```

Legend: the shared legend applies; the purple dashed box is the optional, detachable AI block. LBB-12 has edges only to and from LBB-11. No AI node has an edge to LBB-07, LBB-09, LBB-16, any XC-P or any system of record (AIB-007, SOL-003 8.2). The edge from LBB-03 and LBB-08 to LBB-04 and LBB-05 carries values a person accepted, not AI output, and those values pass deterministic validation again (AIB-002, AIB-004). Confidence may only order or route work for review (AIB-003). AI-003 explanations change no data or validity. LOC is unconnected because where any model runs is G; a crossing of the boundary would be unmediated (IAF-06). If AI is absent or disabled, LBB-11 switches to the manual path and no stage waits (FS-08, AIB-012). Masking technique and allowed fields are G (PCR-013, G-15).

### 7.7 Model 6: Access control, history and evidence retention (view G)

```mermaid
graph LR
    %% SOL-005 Model 6. DRAFT. Logical only.
    classDef sol fill:#e8f0fe,stroke:#1a56db
    classDef unv fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef actor fill:#fff8e1,stroke:#8d6e00
    classDef gap fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    P10["XC-P10 Identity provider - G-13"]
    REC["Record-keeping facility - G-09, D DEC-008"]
    MSR["Measurement sources - A ASM-011, D DEC-023"]
    U6["STK-006 Reviewer"]
    U1["STK-001, STK-002 Users"]
    S34["STK-004, STK-003 Measure recipients"]
    subgraph SOL [Solution boundary]
        B16["LBB-16 Integration coordination"]
        B10["LBB-10 Access and data protection"]
        B01["LBB-01 Experience"]
        REC_BLOCKS["LBB-03, LBB-04, LBB-05, LBB-07, LBB-08, LBB-09, LBB-11"]
        B14["LBB-14 History and evidence IC-14, IC-15"]
        B15["LBB-15 Reporting and measurement"]
        B13["LBB-13 Working state"]
    end
    RET["Retention periods and disposal - D DEC-008, OOS-017"]
    P10 -->|"DF-23 IX-02 identity and role attributes, unnamed G"| B16
    B16 -->|"DF-23"| B10
    B10 -->|"TV-28 role-filtered detail BR-009"| B01
    B01 --> U1
    B01 --> U6
    REC_BLOCKS -->|"DF-21 changes, decisions, outcomes, AI contributions"| B14
    B14 -->|"IC-15 for review, PRC-06 S4"| B01
    B13 -->|"DF-20 IC-08, IC-12"| B15
    B15 -->|"DF-20 summary, reason, next action"| B01
    B14 -.->|"DF-22 IX-03 trigger G, IAF-04"| B16
    B16 -.->|"DF-22 IC-15 if facility exists"| REC
    MSR -.->|"DF-26 I-9 if DEC-023"| B16
    B16 -.->|"DF-26"| B15
    B15 -.->|"IC-16, D DEC-023"| S34
    class B16,B10,B01,REC_BLOCKS,B14,B15,B13 sol
    class P10,REC,MSR unv
    class U1,U6,S34 actor
    class RET gap
```

Legend: the shared legend applies. No access exists without authentication and there is no anonymous path (IX-02). LBB-14 recording (DF-21) and supply to IX-03 (DF-22) are separate: failure to record in LBB-14 falls under FS-14, whose hold rule is P only (SAF-08, SPC-05); failure to supply IX-03 while LBB-14 holds the evidence has G behaviour (SOL-004 6.11). RET is unconnected: no retention period, disposal method or residency is set. LBB-14 is not described as immutable (OOS-016). DF-25 retention handling is a lifecycle action on held information, not a movement, and is therefore not drawn as an arrow.

## 8. External Relationship and Data-Dependency Analysis

Information direction and dependency direction are kept apart. "Information" states what moves and which way; "Dependency" states what must exist or happen first, which is not an exchange.

| Ref | Information direction [status] | Dependency only | Preserved SOL-004 qualification | Flows |
| :-- | :-- | :-- | :-- | :-- |
| I-1 | IC-01 to IC-05 out; IC-11 back per record and field [W] | Follows I-4, I-5, I-6 (SOL-002 6.3); needs DEP-001, DEC-015 | Findings per record and field, so one record's finding cannot change another's status (BR-002). Unavailable engine or unevaluable rule gives a visible limitation, never a pass (FS-01, EXC-09). Authoritative engine unknown (G-02, DEC-015) | DF-11, DF-16 |
| I-2 | Candidate records out; IC-11 results with limitations back [W] | Follows I-1 (CD-018); needs DEP-004, ASM-006 | No live effect (BR-006). Partial or unavailable results show limitations (FS-02, EXC-10). Proceeding after a limited dry run is D (DEC-006, DEC-016, Q-06), so I-2 is conditional. Repeat for corrected records is Q-07 | DF-13 |
| I-3 | Eligible profile out [P, unnamed G]; IC-12 back [W] | After eligibility (LBB-04) and approval (LBB-09) are confirmed; needs DEP-005, G-01, AD-02 | Once per eligible record, with eligibility and approval checked immediately before commit. One failure isolated (FS-05, EXC-12). Unavailable commit pauses (FS-03). Unknown or partial outcome held for a person's safe-retry check (FS-04, EXC-14, PRC-04 D3); never assumed success or failure | DF-18 |
| I-4 | IC-01 to IC-07 in [W] | Start of every batch; needs ASM-004, DEC-009 | Everything arriving is untrusted (SG-08). File problems separated from record problems (FS-06, EXC-01). Historical payroll content out of scope (CON-007, OOS-001); detection G | DF-01 |
| I-5 | IC-06 reference in, read only [W need, A] | Needs ASM-010, DEP-002 | Authoritative read. Unavailable: mappings unresolved and visible, never guessed (FS-07, EXC-03, BR-004) | DF-06 |
| I-6 | IC-07 hierarchy in, read only [W need, A] | Needs ASM-005, DEP-003, DEC-013 | Authoritative read. Unavailable: assignments unresolved and visible (FS-07, EXC-04, BR-004). AI-005 stays rejected | DF-07 |
| I-7 | IC-04 out [W need]; return P; statutory data unnamed [G] | Exists only if DEC-004 identifies a governed provider | Used only if a provider exists and is governed (SG-12, DEC-004). No provider assumed | DF-12 |
| I-8 | Activated cohort XC-P01 to XC-P02 [G] | After PRC-06 S8 per SOL-003; scope DEC-021 | Boundary only, not designed (OOS-002, DEC-021); not mediated by LBB-16 (IAF-01) | DF-27 |
| I-9 | Operational and support data in [G]; IC-16 produced internally [D] | Exists only if DEC-023 includes it | Optional; unavailability never affects activation (DEC-023). Sources unidentified (ASM-011) | DF-26 |
| IX-01 | IC-14 decision and decider in [W, proposed PCR-010]; decision request out [G] | Before effect of every reserved decision | No default approval. Unavailable or undefined authority: records eligible, not activated (FS-11, EXC-18, EXC-19). No approval matrix or separation-of-duties rule assumed (DEC-007, Q-01) | DF-10, DF-15, DF-17 |
| IX-02 | Identity and role attributes in [G content] | Prerequisite for every user-facing exchange (SOL-002 6.3) | No access without authentication. Identity source and role model G (G-13, G-14) | DF-23 |
| IX-03 | IC-15 out [W]; scope D (DEC-008) | Facility existence G-09 | Holding an action whose evidence cannot be recorded is P only (FS-14, SAF-08, SPC-05). Failure to record in LBB-14 and failure to supply IX-03 are distinct; the second is G (DEC-008) | DF-22 |

Unmodelled routes from SOL-004 section 6.12 remain G and appear only as DF-C1 to DF-C4. The open questions of SOL-004 section 6.13 remain open as DF-C5 (XC-P06), DF-24 with IAF-02 (XC-P11, no relationship ID) and DF-C6 (model location, IAF-06).

Section 8 of SOL-004 is preserved. Client pay codes (IC-06) arrive through I-4 as well as I-5, and client entities (IC-07) through I-4 as well as I-6. SOL-004 version 0.2 now shows the I-4 route for IC-06 (DFF-03 resolved).

## 9. Security, Privacy and Information Governance

Sensitivity statements remain unvalidated candidates (section 3). No encryption, key management, masking technique, tokenisation, data loss prevention, retention period, residency, privacy notice or legal conclusion is introduced. No regulatory or statutory compliance is claimed (CON-005, OQ-002).

### 9.1 Control assessment

| Concern | Supported evidence | Flows affected | Assessment | Status |
| :-- | :-- | :-- | :-- | :-- |
| Sensitivity | SOL-002 4.2 candidates; CON-004 | DF-01, DF-05, DF-11 to DF-13, DF-15, DF-18 | IC-01 to IC-05 are candidate high; IC-11, IC-13, IC-15 inherit sensitivity from what they reference | C for CON-004; classification G (G-15) |
| Access and least privilege | SG-01, SG-02, BR-009, CON-004; PRC-06 S5, D1 | DF-04, DF-20, DF-21, DF-23 | Every view of detail is filtered by LBB-10; rules unresolved (DEC-008) | W; D |
| Minimisation of outbound content | CON-004, SG-02 | DF-11, DF-12, DF-13, DF-18 | Sending only what each check or commit needs is a need; per-flow minimisation is not defined | P (DPC-05) |
| Untrusted input | SG-08 | DF-01, DF-06, DF-07, DF-09, DF-11, DF-13 | Source data, references read from outside, external results and AI output are untrusted until deterministic checks pass; references are authoritative only for their purpose (SOL-004 principle 3) | W |
| Masking before model calls | SG-06, AIB-005, AIB-006, OOS-005 | DF-09, DF-24 | LBB-11 masks with policy from LBB-10; technique, allowed fields and policy owner G | W; pending PCR-013; G-15 |
| Provenance and integrity | SOL-002 4.7; PRC-02 S7, S9; SOL-003 9.1 | DF-05, DF-08, DF-15, DF-18, DF-21 | Each mapped or corrected value keeps source linkage and effective-value source; outcome carries eligibility and approval reference | W; integrity mechanism G |
| Decision recording | SG-03, SG-10, AIB-008 | DF-10, DF-14, DF-15, DF-17, DF-21 | Deciding person recorded for every reserved decision; IC-14 kept distinct from AI contribution records | W, binding on approval |
| AI contribution recording | SG-09, AIB-010 | DF-09, DF-21 | Each suggestion and the human decision on it recorded with record and field | W, binding on approval |
| Retention | SG-12, CON-004, OOS-017, DEC-008 | All holding flows; DF-25 | Retention limited to activation needs; no period | C for OOS-017; D |
| External provider governance | SG-12, DEC-004 | DF-12, DF-C6 | Any provider, including any external model host, governed before use | D |
| Tenant isolation | None recorded | Every flow carrying client data | Needed by inference, no requirement exists | G (G-14) |

### 9.2 DEC-001 applicability by flow

DEC-001 (first-release jurisdiction) determines residency and processing-location rules (G-03, TC-09). It is not resolved here and no location is inferred.

| Applies directly, because sensitive data crosses the boundary or is processed by an external capability | DF-01, DF-11, DF-12, DF-13, DF-18, DF-22, DF-23, DF-C6; DF-26 if support data holds personal data |
| :-- | :-- |
| Applies through placement, because internal flows sit wherever the solution is hosted (AD-01, TC-01, G-01) | DF-02 to DF-05, DF-08 to DF-10, DF-14 to DF-17, DF-19 to DF-21, DF-24, DF-25 |
| Applies through statutory scope, not residency | DF-07 and TV-07 (jurisdiction assignment), DF-C4 (tax escalation) |
| Reference reads, low expected sensitivity, unvalidated | DF-06, DF-07 |
| Outside the boundary, not assessed | DF-27 |

## 10. Information Lifecycle, Retention and Residency

| IC | Capture | Use | Update and correction | Disclosure outside the boundary | Evidence | Retention and disposal |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| IC-01 to IC-05 | DF-01 at PRC-01 S3 | Mapping (DF-08), validation (DF-11), dry run (DF-13), commit (DF-18, IC-01 per SOL-004 8) | Correction (DF-15) and revalidation (DF-16); never silently changed (OOS-015, PA-12) | I-1, I-2; I-3 for IC-01; I-7 for IC-04 if a provider exists | Corrections recorded in IC-15 | D (DEC-008); disposal G |
| IC-06, IC-07 | DF-01 (client parts), DF-06, DF-07 | Mapping and inheritance (DF-08) | Not stated | None | Mapping decisions in IC-15 | D; currency of reference G |
| IC-08 | DF-03 | Progress and summary (DF-20) | Each stage transition | None | Not stated | D |
| IC-09 | DF-02 | Mapping and validation | Not stated | Shapes I-1 to I-3 content [P] | Not stated | D |
| IC-10 | DF-08 | Validation (DF-11) | Human decisions (DF-10); change marks findings stale (EXC-11) | None | IC-15 | D |
| IC-11 | DF-11, DF-13 | Eligibility (DF-14), remediation (DF-15), commit check (TV-22) | Revalidation replaces results for corrected records (DF-16) | None; produced from external results | IC-15 | D |
| IC-12 | DF-18 | Routing, summary, measurement (DF-19, DF-20) | Unknown outcome confirmed by a person (TV-25) | None | Recorded with approval reference | D |
| IC-13 | DF-15 | Applied to selected records (TV-20) | Not stated | None | IC-15 | D; DEP-009 |
| IC-14 | DF-10, DF-15, DF-17 | Pre-commit check, bulk fix | Not stated | Decision received through IX-01 | Recorded in LBB-14 | D |
| IC-15 | DF-21 | Review (PRC-06 S4), reporting | Not described as immutable (OOS-016); update rules G | IX-03, scope D | Is the evidence | D (DEC-008, OOS-017) |
| IC-16 | DF-26 | Reporting to STK-004, STK-003 | Not stated | Not stated | Not stated | D |

The activated profile itself is held by the payroll system of record after commit (AD-02); its lifecycle is outside this analysis. No retention period, deletion rule, archival rule or residency location is set for any concept. Rejected input, inspection results and masked AI input sets have no stated retention [G].

## 11. Failure and Exception Data-Flow Analysis, FS-01 to FS-14

Meanings and statuses follow SOL-003 section 12 and SOL-004 section 10. Retry, timeout, compensation, rollback, deletion, recovery and recovery objectives are G; DEC-017 governs retry and is open. No error-rate threshold (CON-008) or service level is set.

| FS | Scenario | Flow affected | Information effect | Status | Unknown |
| :-- | :-- | :-- | :-- | :-- | :-- |
| FS-01 | Statutory engine unavailable, or rule not evaluable | DF-11 | IC-11 carries a limitation, never a pass; record not eligible for that check (EXC-09) | W | Re-run trigger; escalation Q-03 |
| FS-02 | Dry run unavailable or partial | DF-13 | IC-11 shows limitations | W; proceeding D (DEC-006, DEC-016, Q-06) | Repeat policy |
| FS-03 | Commit unavailable | DF-18 | No IC-12; eligibility and approvals kept; batch attention-required | W | Retry (DEC-017); recovery owner (Q-05) |
| FS-04 | Commit partly completes or outcome unknown | DF-18 | IC-12 absent or uncertain; record held for safe-retry check (EXC-14, PRC-04 D3) | W | Safe repeat (G-01); state model (G-16) |
| FS-05 | One record fails at commit | DF-18, DF-19 | Failure IC-12 isolated to the record; others continue (EXC-12, BR-002) | W | Failure reason content G |
| FS-06 | Source input unreadable | DF-01, DF-04 | File-level reason; no records enter LBB-13 (EXC-01) | W | Format rules G-05; retention of rejected input G |
| FS-07 | Catalogue or hierarchy unavailable | DF-06, DF-07, DF-08 | IC-10 entries unresolved and visible; records not released to validation (EXC-03, EXC-04) | W | Currency of reference G |
| FS-08 | AI service unavailable | DF-09 | No suggestion; manual path; no stage waits (AIB-012, CON-006) | W | Model location G (IAF-06) |
| FS-09 | AI output invalid, uncertain or conflicting | DF-09 | Suggestion shown with uncertainty, requires manual review, never auto-accepted (EXC-05) | W | Evaluation thresholds D (DEC-014) |
| FS-10 | Business rule evaluation fails | DF-14 | Treated as not evaluated; record not eligible | W; by analogy with EXC-09 (SAF-07) | G |
| FS-11 | Approval authority unavailable or undefined | DF-10, DF-15, DF-17 | No IC-14; records eligible, not activated; no default (EXC-18, EXC-19) | W | Delegation (DEC-007) |
| FS-12 | Processing interrupted part-way | DF-18, DF-03 | Completed IC-12 outcomes preserved; per-record status kept | W; resume or abandon D (DEC-011, Q-02) | Recovery owner Q-05 |
| FS-13 | Condition requires the whole batch to stop | DF-14, DF-18 | Batch stopped; reason and scope reported; records keep status (EXC-13) | W; conditions D (DEC-006) | G |
| FS-14 | Audit or history recording fails | DF-21; distinct from DF-22 failure | Proposed: hold the decision or commit whose evidence cannot be recorded | P via SOL-003 (SAF-08); not confirmed (SPC-05) | DF-22 failure behaviour G (DEC-008) |

Further failure paths without an FS: identity provider unavailable (DF-23: no access, effect on in-progress work G); measurement source unavailable (DF-26: measures not reported, activation unaffected); provider absent (DF-12: limitation, blocking effect D). Rollback of a committed activation is not described anywhere in the baseline and is not introduced [G].

## 12. Traceability Matrix

| DF | IC | LBB | AR | CAP | VS | PRC | I, IX | Controls | FS, EXC | Status |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| DF-01 | IC-01 to IC-07 | LBB-02, LBB-16 | AR-01 | CAP-011 | VS-01 | PRC-01 S3 | I-4 | SG-08, CON-004, CON-007 | FS-06, EXC-01 | W, A |
| DF-02 | IC-09 | LBB-02, LBB-01 | AR-01 | CAP-012 | VS-01 | PRC-01 S2 | None | None specific | None | W, D |
| DF-03 | IC-08 | LBB-06, LBB-13; LBB-02 contributes | AR-01, AR-05 | CAP-010, CAP-022 | VS-01 to VS-06 | PRC-01 S1, S6 | None | BR-002 | EXC-20 | W; producer C |
| DF-04 | Inspection result (G) | LBB-02, LBB-01 | AR-01 | CAP-011 | VS-01 | PRC-01 S4, D1, S5 | None | CON-001 | EXC-01 | W |
| DF-05 | IC-01 to IC-07, IC-09 | LBB-02, LBB-13 | AR-01 | CAP-011 | VS-01 | PRC-01 D1, D2 | None | CON-004, BR-002 | None | W |
| DF-06 | IC-06 | LBB-03, LBB-16 | AR-02 | CAP-014 | VS-02 | PRC-02 S4 | I-5 | SG-07, BR-004 | FS-07, EXC-03 | A |
| DF-07 | IC-07 | LBB-03, LBB-16 | AR-02 | CAP-016, CAP-017 | VS-02 | PRC-02 S7, S8 | I-6 | SG-07, BR-004 | FS-07, EXC-04 | A |
| DF-08 | IC-01 to IC-07, IC-09, IC-10 | LBB-03, LBB-13 | AR-02 | CAP-013 to CAP-018 | VS-02 | PRC-02 S1, S4, S7, S8 | None | BR-004, AIB-009 | EXC-02 to EXC-04 | W |
| DF-09 | Masked subsets, IC-15 | LBB-03, LBB-08, LBB-10, LBB-11, LBB-12, LBB-14 | AR-11 | CAP-013, CAP-014, CAP-025 | VS-02, VS-05 | PRC-02 S2, S5; PRC-05 S2, S3 | None | AIB-001 to AIB-012 | FS-08, FS-09, EXC-05 | W, D |
| DF-10 | IC-10, IC-14 | LBB-01, LBB-03, LBB-09, LBB-14 | AR-02, AR-09 | CAP-015, CAP-018 | VS-02 | PRC-02 S3, S6, S9, S10, D1 to D3 | IX-01 if required | SG-03, AIB-008, BR-004 | FS-11, EXC-23 | W, D |
| DF-11 | IC-01 to IC-05, IC-09, IC-10, IC-11 | LBB-05, LBB-04, LBB-16 | AR-03 | CAP-019, CAP-020, CAP-035 to CAP-038 | VS-03 | PRC-03 S1 to S8 | I-1 | CON-002, SG-08, AIB-011 | FS-01, FS-10, EXC-06 to EXC-09 | W |
| DF-12 | IC-04, IC-11 | LBB-05, LBB-16 | AR-03 | CAP-038 | VS-03 | PRC-03 S6 | I-7 | SG-12, BR-009 | Limitation | G |
| DF-13 | IC-01 to IC-05, IC-11 | LBB-05, LBB-16 | AR-04 | CAP-021 | VS-03 | PRC-03 S9 | I-2 | BR-006 | FS-02, EXC-10 | W, A, D |
| DF-14 | IC-11, IC-14 | LBB-04, LBB-06, LBB-09 | AR-03 | CAP-020 | VS-03 | PRC-03 S7, S10, S11, D1, D2 | IX-01 if gated | BR-001, PA-07 | FS-10, FS-13 | W, D |
| DF-15 | IC-11, IC-13, IC-14 | LBB-08, LBB-09, LBB-13, LBB-14 | AR-06, AR-09 | CAP-025 to CAP-027, CAP-032 | VS-05 | PRC-05 S1 to S7, D1 to D3 | IX-01 if required | BR-007, BR-009, OOS-015 | FS-11, EXC-15, EXC-17, EXC-18 | W, D |
| DF-16 | IC-01 to IC-05, IC-11, IC-13 | LBB-06, LBB-05 | AR-06 | CAP-026 | VS-05, VS-03 | PRC-05 S8, PRC-03 S1 | I-1 | BR-005 | EXC-11, EXC-16 | W |
| DF-17 | IC-14 | LBB-09, LBB-16 | AR-09 | CAP-031 | VS-04 | PRC-04 S1, S2, D1 | IX-01 | SG-03, AIB-007, AIB-008 | FS-11, EXC-19 | D |
| DF-18 | Eligible profile (G), IC-12 | LBB-07, LBB-04, LBB-09, LBB-16 | AR-05 | CAP-023, CAP-024 | VS-04 | PRC-04 S3 to S5, S7, D2, D3 | I-3 | BR-001 to BR-003, BR-008, AIB-007 | FS-03 to FS-05, FS-12, FS-13, EXC-12 to EXC-14 | W, D, G |
| DF-19 | IC-12, IC-11 | LBB-07, LBB-06, LBB-08 | AR-05, AR-06 | CAP-023, CAP-025 | VS-04, VS-05 | PRC-04 to PRC-05 | None | BR-002 | EXC-12 | W |
| DF-20 | IC-08, IC-12 | LBB-15, LBB-01, LBB-10, LBB-13 | AR-07 | CAP-028 | VS-06 | PRC-06 S1, S2 | None | BR-002, BR-009 | EXC-21 | W |
| DF-21 | IC-10 to IC-15 | LBB-14 and recording blocks | AR-07 | CAP-029 | All | PRC-06 S3, S4 | None | SG-09, SG-10, AIB-008, AIB-010 | FS-14 | W, P |
| DF-22 | IC-15 | LBB-14, LBB-16 | AR-07, AR-10 | CAP-029, CAP-034 | VS-06 | PRC-06 S3 | IX-03 | SG-10, SG-12, OOS-016 | G | G, D |
| DF-23 | Identity attributes (G) | LBB-10, LBB-16 | AR-10 | CAP-033 | All | PRC-06 S5 | IX-02 | SG-01, SG-02, BR-009 | None | G |
| DF-24 | Masking policy (G) | LBB-10, LBB-11 | AR-10, AR-11 | CAP-033 | VS-02, VS-05 | Mediation steps | None | SG-06, AIB-006 | None | W, G |
| DF-25 | IC-01 to IC-15 | LBB-10, LBB-14 | AR-10 | CAP-034 | VS-06 | PRC-06 S6 | None | CON-004, OOS-017 | None | D |
| DF-26 | Support data (G), IC-16 | LBB-15, LBB-16 | AR-08 | CAP-030 | VS-06 | PRC-06 S7 | I-9 | OOS-018 | None | D |
| DF-27 | Activated cohort (G) | None | None | None | VSB-01 | After PRC-06 S8 | I-8 | OOS-002 | None | W, D |

Coverage checks, by reading:

| Set | Result |
| :-- | :-- |
| IC-01 to IC-16 | All sixteen appear once in section 3 and in section 5 |
| LBB-01 to LBB-16 | All appear in at least one flow |
| AR-01 to AR-11 | All appear |
| CAP | CAP-010 to CAP-038 appear except the Level 1 groups CAP-001 to CAP-009, which have no steps of their own (OPS-002 notes); CAP-009 responsibility appears through CAP-033 and CAP-034 |
| VS-01 to VS-06, VSB-01 | All appear |
| PRC-01 to PRC-06 | All steps carrying information appear; PRC-04 S6 (progress display) is covered by DF-03 and DF-20 |
| Twelve relationships | All appear in section 8 with their SOL-004 qualifications |
| BR-001 to BR-009 | All appear |
| SG-01 to SG-12 | All appear except SG-11, which appears through FS-08 and AIB-012 |
| AIB-001 to AIB-012 | All appear through DF-09 and section 9 |
| FS-01 to FS-14 | All appear in section 11 |
| EXC-01 to EXC-23 | All appear; EXC-22 and EXC-23 only as G routes |
| DEC | DEC-001, DEC-003 to DEC-017, DEC-019 to DEC-023 appear; DEC-002 (initial segment) and DEC-018 (user controls while processing) have no data-flow effect identified |
| Q-01 to Q-10 | All appear |
| AD-01 to AD-03 | AD-01 and AD-02 appear; AD-03 (stack adoption) is outside this logical view |
| G-01 to G-17 | All appear except G-06 (delivery surface) and G-08 (blocking policy), which appear through DEC-003 and DEC-006 |

## 13. Assumptions, Proposed Interpretations, Decisions, Dependencies and Gaps

### 13.1 Assumptions [A]

AD-02 working assumption from the Task 04.5 review: the payroll management system (XC-P01 or XC-P04) remains the system of record for activated profiles, and the solution holds batch working state only until commit. AD-02 itself stays open (D). ASM-004 (I-4 exports exist), ASM-005 (hierarchy source exists), ASM-006 (dry run possible), ASM-010 (catalogue exists), ASM-011 (outcomes measurable from records); A-02 (roles follow ARC-004), A-04 (STK-005 recovers), A-05 (approval before processing), A-06 (history recorded throughout). The steward categories of SOL-002 section 4.4 are A.

### 13.2 Proposed interpretations introduced here [P]

| Ref | Interpretation |
| :-- | :-- |
| P-a | Assignment of each IC to a candidate steward category (section 3) |
| P-b | The eligible profile draws on mapped IC-01 to IC-05 and IC-09 (carried from SOL-004) |
| P-c | IC-09 and IC-10 shape what leaves through I-1 to I-3 (carried from SOL-004) |
| P-d | Per-flow minimisation of outbound content to what each check or commit needs |
| P-e | Reasons in inspection results should respect BR-009 |
| P-f | Retention handling (DF-25) is a lifecycle action, not a movement |
| P-g | Reference version used for mapping is a provenance need |
| P-h | IC-16 is produced by aggregation of I-9 inputs |

### 13.3 Decisions requiring approval [D]

AD-01, AD-02; DEC-001, DEC-003 to DEC-017, DEC-019 to DEC-021, DEC-023; Q-01 to Q-10. DEC-022 is decided (section 2.4) and is no longer D. Owners named in the review for DEC-001, DEC-007, DEC-008, DEC-015 and DEC-016 are listed in section 2.4. The most material for data flows are AD-02 (where working state sits and which system of record holds the profile), DEC-001 (residency), DEC-008 (recorded events, viewing, retention, export), DEC-007 (approval authority) and DEC-014 (whether AI is used).

### 13.4 Dependencies

DEP-001 (DF-11), DEP-002 (DF-06), DEP-003 (DF-07), DEP-004 (DF-13), DEP-005 (DF-18), DEP-006 (DF-01, DF-12), DEP-007 (DF-26), DEP-008 (DF-11, DF-14 policy), DEP-009 (DF-09, DF-15, DF-21 to DF-23). All open.

### 13.5 Gaps [G]

G-01 to G-17 as listed in SOL-001 section 11. Additional data-flow gaps: the eight unnamed concepts (section 3); field-level content of every flow; data owners; how historical content is detected; retention of rejected input and masked AI inputs; the jurisdiction reference source (IAF-09); the IX-03 supply trigger (IAF-04); integrity mechanism for history.

### 13.6 Findings and proposed changes

Findings are listed in section 14. Proposed changes, recorded here only and not applied:

| DPC | Proposed change | Rationale |
| :-- | :-- | :-- |
| DPC-01 | Reconcile the producer of IC-08 in SOL-003 sections 9.1 and 9.2. Applied in SOL-003 version 0.2 by review authorisation | DFF-01, resolved |
| DPC-02 | Decide whether the eight unnamed concepts become named information concepts, without creating repository IDs until reviewed | Section 3; SOL-004 section 16 |
| DPC-03 | Correct SOL-004 section 8 so that IC-06 and IC-07 show their I-4 route and use the SOL-002 concept names. The IC-06 I-4 route was applied in SOL-004 version 0.2; the name alignment (DFF-02) remains open | DFF-02 open, DFF-03 resolved |
| DPC-04 | Record the actual status of DEC-022. Resolved: DEC-022 decided and BIZ-005 updated | DFF-06, resolved |
| DPC-05 | Ask the security owners to define per-flow minimisation for I-1, I-2, I-3 and I-7, including whether banking values are masked when sent to I-1 | P-d, DFF-11, CON-004 |
| DPC-06 | Include rejected input, inspection results and masked AI inputs in the DEC-008 decision | Section 10 |
| DPC-07 | Identify how historical payroll content in an input is detected and rejected | TV-02, CON-007 |

Carried and still open: PCR-010, PCR-011, PCR-012, PCR-013; EPC-05; SAF-07, SAF-08, SAF-09, SAF-12; SPC-05; IPC-01 to IPC-08.

## 14. Quality and Consistency Review

### 14.1 Source findings, not silently corrected

| DFF | Finding | Sources |
| :-- | :-- | :-- |
| DFF-01 | Resolved in version 0.2. SOL-003 section 9.1 stated that LBB-02 creates IC-08, while section 9.2 and the LBB catalogue named LBB-06. The review decided that LBB-06 produces IC-08, and SOL-003 version 0.2 was corrected | SOL-003 5.2, 9.1, 9.2; Task 04.5 review |
| DFF-02 | IC-06 and IC-07 names differ: SOL-002 uses "Pay-code reference and client pay codes" and "Organisational entity data and hierarchy"; SOL-003 9.2, SOL-004 8 and the prompt use shorter names. This document uses the SOL-002 names | SOL-002 4.2; SOL-003 9.2; SOL-004 8 |
| DFF-03 | Resolved in version 0.2. SOL-004 section 5.4 listed IC-01 to IC-07 as arriving through I-4, but section 8 showed IC-06 arriving only through I-5. The review decided that client pay codes also arrive through I-4, and SOL-004 version 0.2 was corrected | SOL-004 5.4, 8; SOL-002 4.2; Task 04.5 review |
| DFF-04 | SOL-003 section 9.2 omits LBB-04 and LBB-07 as consumers of IC-11, although sections 5.2 and 7.5 have LBB-04 classify findings and LBB-07 confirm eligibility | SOL-003 5.2, 7.5, 9.2 |
| DFF-05 | SOL-003 section 10 gives IX-01 triggers as PRC-02 D3, PRC-04 S2 and PRC-05 S6; SOL-004 adds PRC-03 D2 if reserved. This document follows SOL-004 and marks PRC-03 D2 conditional | SOL-003 10; SOL-004 5.10 |
| DFF-06 | Resolved in version 0.2. The prompt treated DEC-022 as decided while BIZ-005 recorded it as OPEN. The review accepted PCR-006, and BIZ-005 now records DEC-022 as DECIDED | BIZ-005; prompt evidence table; Task 04.5 review |
| DFF-07 | BIZ-007 states AIB-007 as "AI cannot approve, activate or commit"; the "no write path to XC-P01 to XC-P04 or to any system of record" wording is SOL-003's structural interpretation [W draft], not the AIB text | BIZ-007; SOL-003 3.2, 10 |
| DFF-08 | IC-16 consumers are stakeholders (STK-004, STK-003), not blocks; how measures reach them is not stated | SOL-003 9.2 |
| DFF-09 | OPS-002 lists "Jurisdiction context" as information used in PRC-02 and PRC-03, but no IC names it separately; it is treated here as part of IC-10 assignments [P] | OPS-002 PRC-02, PRC-03; SOL-002 4.2 |
| DFF-10 | OPS-002 places the dry-run gate PRC-03 D2 at S11; SOL-004 Diagram 2b draws it after the S10 review. Both are consistent with a gate before routing; no change made | OPS-002; SOL-004 11.3 |
| DFF-11 | PRC-03 S6 validates banking details "without exposing full values", while IC-04 leaves through I-1; whether this applies to the outbound request or only to display is not stated | OPS-002 PRC-03 S6; SOL-004 8 |
| DFF-12 | SOL-002 section 6.3 says IX-03 "receives events from every stage", while SOL-004 IAF-04 separates recording in LBB-14 from supply to IX-03. This document follows the IAF-04 separation | SOL-002 6.3; SOL-004 13.5 |

### 14.2 Checks

| Check | Result |
| :-- | :-- |
| All sixteen IC concepts appear exactly once in the catalogue | Yes, section 3 |
| Every flow direction evidenced or G | Yes, section 4.1 and 4.4 |
| Dependency direction kept apart from information direction | Yes, section 8 columns and Model 2 legend |
| Origins, destinations and purposes clear or unknown | Yes; unknowns marked G |
| Transformations and validations source-backed or G or P | Yes, section 6 |
| SOL-004 relationship qualifications preserved | Yes, section 8 |
| Security considerations linked to controls or gaps | Yes, sections 4.3 and 9 |
| No invented schema, field, source system, owner, store, interface or technology | Yes; illustrative AI inputs quoted from SOL-003 and marked illustrative |
| Retention and residency kept open | Yes, sections 9.2 and 10 |
| No human decision or AI boundary weakened | Yes; Model 5 and section 5 |
| Narrative, inventory, diagrams and traceability agree | Checked by reading: every DF in a diagram exists in section 4; DF-C routes appear only as unconnected gap nodes |
| Source limitations disclosed | Yes, section 2.2 |
| Only SOL-005 created; nothing committed | Yes |

### 14.3 Mermaid validation

The six diagrams were written to Mermaid 8.8.0 syntax and checked by reading and by a text scan for unsupported constructs (no `:::` shorthand, no bidirectional edges, every label quoted, every `class` statement naming defined nodes). They were not rendered: no Mermaid CLI is installed, and the attempt to fetch one for this check was not permitted in this session. No claim is made that any diagram renders. A render with a current Mermaid version would still not prove compatibility with 8.8.0.

## 15. Recommendations for Human Review

Highest priority first:

1. Decide AD-02 with the XC-P01 owner, and close G-01: the eligible-profile content, the outcome content and whether the solution keeps any copy of the profile all depend on it.
2. Decide DEC-001 so that residency and processing location can be assessed for DF-01, DF-11, DF-12, DF-13, DF-18 and any model use.
3. Name the data protection and security owners (G-15), confirm AIB-005 and AIB-006 (PCR-013), and define per-flow minimisation and masking (DPC-05).
4. Decide DEC-008, including rejected input and masked AI inputs (DPC-06), and SPC-05 for FS-14.
5. Decide DEC-007 and Q-01 so that the IX-01 decision request and IC-14 have an authority model.
6. Decide DEC-015 and DEC-016 with the statutory engine owners (G-02), and Q-06 and Q-07 for the dry-run gate and repeat.
7. Resolve the remaining source findings, chiefly DFF-02, DFF-04 and DFF-11. DFF-01, DFF-03 and DFF-06 were resolved in the Task 04.5 review.
8. Decide whether the eight unnamed concepts become named concepts (DPC-02), then DEC-009 and DEC-012 for field-level content.
9. Decide DEC-014 and where any model runs (IAF-06, IPC-02), and DEC-004, DEC-021 and DEC-023 for I-7, I-8 and I-9.
10. Decide IPC-05 for the DF-C1 to DF-C4 routes and confirm XC-P06 (IPC-08).

## 16. Handover to Task 04.6, Architecture Diagrams

The Task 4 learning guide (section 6, activity 4.6) states: "Create diagrams for enterprise context, solution components, interactions, integrations and end-to-end data movement. Keep labels consistent with the written architecture." Expected output: Architecture diagram set.

| Item | Content |
| :-- | :-- |
| Carry forward for end-to-end data movement | Models 1 to 6 in section 7, the flow inventory in section 4 and the traceability matrix in section 12 |
| Labels to keep consistent | IC names from SOL-002 section 4.2; DF, DF-C and TV references local to SOL-005; relationship references I-1 to I-9, IX-01 to IX-03 |
| Must not be drawn as established | Any DF-C route; I-7 return; I-8 as designed; an IX-03 hold rule; any AI edge beyond LBB-11; repetition of the dry run for corrected records |
| Inconsistencies to resolve or carry | DFF-02, DFF-04, DFF-05 and DFF-07 to DFF-12; DFF-01, DFF-03 and DFF-06 resolved |
| Open before physical diagrams | AD-01, AD-02 (working assumption A, section 2.4), AD-03, DEC-001, DEC-008 |

## Task 04.5, Data Flows

| Item | Status |
| :-- | :-- |
| Status | Task 04.5 working data-flow analysis |
| Authority | Task 04 working analysis under CLAUDE.md and DEC-022; no separate authorisation record exists |
| Formal human approval | Not obtained. Accepted as a working draft for progression in the Task 04.5 review |
| Repository modifications | Version 0.1: one new file, SOL-005. Version 0.2, by review authorisation: BIZ-005 (DEC-022), SOL-003 section 9.1, SOL-004 section 8 and SOL-005 |
| Implementation and deployment | Not performed |
| Technology, vendor, protocol, database or hosting selection | None |
| Physical data architecture and schema design | Not defined |
| Open decisions and gaps | Explicitly retained |
| Next activity | Task 04.6, Architecture Diagrams, subject to human review |

Human review is required before any content in this document is treated as approved.

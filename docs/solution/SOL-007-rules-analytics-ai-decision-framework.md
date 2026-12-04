# Task 05, Rules, Analytics and AI Decision Framework: Working Analysis

## Document control

- Artifact: SOL-007
- Task: Task 05 (Rules, Analytics and AI Decision Framework)
- Version: 0.1
- Status: DRAFT. Working analysis. Accepted by the user as a working draft for progression on 2026-12-03. This is not formal approval.
- Approval record: None. No formal approval has been given.
- Date: 2026-12-03
- Author: AI-generated draft (Claude Code) for review by the architecture and product team.
- Prompt: docs/prompts/task-05-rules-analytics-ai-decision-framework-prompt.md. The analysis was produced read-only and returned in the session; this file records it after the user accepted it.
- Inputs: BIZ-004, BIZ-005, BIZ-007, BIZ-008, ARC-006, OPS-002, OPS-003, OPS-009, SOL-001, SOL-002, SOL-003 version 0.2, SOL-005 version 0.2, SOL-006 version 0.1, the Task 4 learning guide section 14, epic-02. tech-stack.md and docs/solution-architecture.svg were not used as evidence (DEC-022).

## 1. Executive summary

The repository holds enough evidence to set up a traceable decision framework. It covers 9 business rules, 8 constraints, 16 decision points, 22 KPIs and 9 assessed AI use cases (4 retained, 5 rejected). It does not support confirming any detailed rule content, threshold, approval authority or metric baseline: they all stay D or G, mainly under DEC-005, DEC-006, DEC-007, DEC-008, DEC-014 and DEC-015.

The framework is consistent across Task 01 to Task 04.6. AI is limited to four advisory uses, reached only through LBB-11. Deterministic rules and the statutory engines decide validity. Four reserved human decisions have no named authority yet. Activation happens only through LBB-07 and I-3 after eligibility and approval are checked.

The main limitation is that Task 04.7 (Architecture Review) has not run and SOL-006 is unreviewed. The Task 4 learning guide expects Task 05 to start from a "reviewed architecture context", so this analysis rests on working drafts.

## 2. Authorisation and governance

The analysis ran under CLAUDE.md, DEC-022, BIZ-008 and the Task 05 prompt. Analysis was permitted and repository changes were not. There is no separate authorisation record in the repository; the AUTH-029 reference in the Task 5 learning guide has no repository counterpart (T5-CF-01).

The analysis used only read-only commands. After the user accepted it, this file was written at their request, as a record of the analysis. Writing it changed no other file and applied no proposed change.

## 3. Sources inspected and limitations

| Source | Version, status | Sections used |
| :-- | :-- | :-- |
| CLAUDE.md, README.md (listing) | Current | Project rules |
| BIZ-004 | DRAFT | BO-001 to BO-008, KPI-001 to KPI-022 |
| BIZ-005 | DRAFT | ASM, CON, RSK, DEP, DEC, OQ (complete read) |
| BIZ-007 | DRAFT | Activity classification, AI-001 to AI-009, AIB-001 to AIB-012 (complete read) |
| BIZ-008 | DRAFT | OOS-002, OOS-003, OOS-018 |
| ARC-006 | DRAFT | BR-001 to BR-009 table |
| OPS-002 | 0.2, DRAFT | Notes, legend, revalidation loop, all decision points PRC-01 to PRC-06 |
| OPS-003 | 0.2, DRAFT | Human and AI boundaries, EXC-01 to EXC-23 names and review requirements |
| OPS-009 | 0.2, DRAFT | Q-01 to Q-10, A-01 to A-07 status, PCR-014 to PCR-016 |
| SOL-002 | 0.1, unreviewed | XC-P01 to XC-P11, AR-01 to AR-11, IC-01 to IC-16, I and IX table, SG-01 to SG-12 |
| SOL-003 | 0.2, working draft | LBB-01 to LBB-16, LL-01 to LL-10, FS-01 to FS-14 |
| SOL-001 | 0.1, unreviewed | I-1 to I-9 table |
| SOL-005 | 0.2, working draft | Section 2.4 review decisions |
| SOL-006 | 0.1, unreviewed | Sections 6 to 9, DGF-01 to DGF-06 |
| Task 4 learning guide | Current | Section 14, handover to Task 5 |
| epic-02 | Current | AI scope and open decisions |

Limitations:

- Task 04.7 has not run, so no Architecture Review Report exists.
- Task 03 Part 2 has not run: there is no OPS-001 or OPS-004 to OPS-008, and no state model (G-16).
- ARC-001 to ARC-005, product-backlog.md, the other epics, BIZ-001 to BIZ-003 and BIZ-006, and the SOL-004 body were not read in full. Identifiers from those files are cited through the artifacts that quote them, so CAP, PA and STK mappings are second-hand (W through the citing source).
- A-01 to A-07 statements were not extracted; only their UNVALIDATED status was. No Mermaid was created or validated.

## 4. Evidence classification method

| Code | Meaning |
| :-- | :-- |
| C | Confirmed: a recorded human decision or binding constraint |
| W | Working baseline, accepted for progression but proposed |
| A | Assumption |
| G | Information gap |
| D | Decision requiring approval |
| P | Local proposed interpretation introduced in this analysis only |

A rule's code reflects the evidence for the rule's existence, not its content. For example, BR-001 exists as W ("Proposed business rule", ARC-006), while what counts as "blocking" is D (DEC-006).

T5-R, T5-AN, T5-AI, T5-DP, T5-H and T5-CF are local to SOL-007. They are not repository identifiers and do not imply approval.

## 5. Business rule and policy constraint register

All BR items are recorded in ARC-006 as "Proposed business rule" (W). No owner, approver, effective date or version is recorded for any rule; all are G, with DEP-008 (payroll or compliance owner available) OPEN. In the rule column, Q marks a quotation and Pa a paraphrase.

| Local ID | Source | Rule | Process, capability | IC | Character | Unresolved content | Class |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| T5-R-01 | BR-001 | Q: "A record with an activation-blocking issue must not be activated" | PRC-03 D1, PRC-04 D1; CAP-020, CAP-023; LBB-04, LBB-07 | IC-11, IC-12 | Deterministic | What blocks: DEC-006, ASM-007 | W; content D |
| T5-R-02 | BR-002 | Q: "An invalid record must not erase or hide the status of other records in its batch" | PRC-04 D2, PRC-06 D2; CAP-023, CAP-028 | IC-12 | Deterministic | None beyond DEC-006 | W |
| T5-R-03 | BR-003 | Q: "Partial commit must preserve every required validation and compliance control" | PRC-03, PRC-04; CAP-019, CAP-023 | IC-11 | Deterministic and policy | Required controls: DEC-015, OQ-002 | W; content G |
| T5-R-04 | BR-004 | Q: "Ambiguous mappings or entity assignments must be made visible for resolution, never silently guessed" | PRC-02 D1 to D3; CAP-015, CAP-018 | IC-10 | Deterministic surfacing, human resolution | Ambiguity criteria not defined | W |
| T5-R-05 | BR-005 | Q: "Corrections must be checked again before the affected record proceeds" | Revalidation loop PRC-05 S8 to PRC-03 S1; CAP-026 | IC-13, IC-11 | Deterministic | Whether the dry run repeats: Q-07, PCR-014 | W |
| T5-R-06 | BR-006 | Q: "A dry run must not activate profiles or create live payroll effects" | PRC-03 D2; CAP-021; I-2 | IC-11 | Deterministic | Feasibility A (ASM-006, DEP-004) | W |
| T5-R-07 | BR-007 | Q: "A bulk fix must make its affected records and fields clear before it is applied" | PRC-05 D2, D3; CAP-027; LBB-08 | IC-13 | Deterministic preview, human authorisation | Eligible fields: DEC-019 | W |
| T5-R-08 | BR-008 | Q: "A failed or retried operation must not create duplicate activation effects" | PRC-04 D3; CAP-024; LBB-07, I-3 | IC-12 | Deterministic | Retry behaviour: DEC-017; owner Q-05 | W |
| T5-R-09 | BR-009 | Q: "Sensitive details must not be exposed to users who are not authorized to see them" | PRC-06 D1; CAP-033; LBB-10 | All high-sensitivity IC | Deterministic access rule | Visibility rules: DEC-008 | W |
| T5-R-10 | CON-002 | Q: "Validation and simulation must occur before profiles are hard-committed to live payroll" | PRC-03 before PRC-04 | IC-11 | Gate | Whether the dry run is mandatory: Q-06, DEC-016 (conflict, T5-CF-05) | W |
| T5-R-11 | CON-003 | Q: "Invalid records must be isolated without losing the status of valid records" | PRC-04 D2 | IC-12 | Deterministic | Stop conditions: DEC-006 | W |
| T5-R-12 | CON-004 | Pa: protect identity, compensation, tax, benefits and banking data; access and retention limited to activation need | PRC-06 D1; LBB-10, LBB-11 | IC-01 to IC-05 | Policy | Legal basis unknown until DEC-001; retention DEC-008 | W; content G |
| T5-R-13 | CON-005 | Q: "No statutory jurisdiction, regulation or obligation may be assumed until recorded from an authoritative source" | PRC-02, PRC-03 | IC-03, IC-10 | Governance | DEC-001, OQ-002 | C (governance rule) |
| T5-R-14 | CON-006, AIB-012 | Q: "AI assistance is optional and must not block core guided activation" | FS-08; LBB-11 | n/a | Deterministic fallback | None | W (C for CON-006 per SOL-002 SG-11) |
| T5-R-15 | CON-008 | Q: "No fixed batch error-rate suspension threshold may be introduced without an approved policy" | PRC-04 D2, FS-13 | IC-08 | Policy prohibition | Policy absent | W |
| T5-R-16 | CON-007 | Historical payroll migration excluded | Scope | n/a | Scope | DPC-07 detection not applied | C (scope decision) |
| T5-R-17 | OPS-002 PRC-01 D1 | Pa: input structurally usable or rejected with a specific reason (EXC-01) | PRC-01 S4; LBB-02 | IC-08 | Deterministic | Formats and fields: DEC-009 | W |
| T5-R-18 | OPS-002 PRC-03 D1 | Pa: each finding is classed blocking, review or informational | PRC-03 S7; LBB-04 | IC-11 | Deterministic once defined | Three options recorded; policy D (DEC-006) | W step; content D |
| T5-R-19 | OPS-002 PRC-04 D2 | Pa: isolate the record (EXC-12) or stop the batch (EXC-13) | PRC-04 S5; LBB-04, LBB-06 | IC-12, IC-08 | Deterministic once defined | Stop conditions D (DEC-006); no threshold (CON-008) | W step; content D |
| T5-R-20 | OPS-002 PRC-05 D2 | Pa: field eligible for bulk correction or routed (EXC-17) | PRC-05 S5; LBB-04 | IC-13 | Deterministic once defined | Eligible fields D (DEC-019) | W step; content D |
| T5-R-21 | DEC-015, DEP-001 | Authoritative validation and statutory rules | PRC-03; XC-P03, I-1 | IC-01 to IC-05, IC-11 | Statutory, external | Entire content | G / D |
| T5-R-22 | DEC-012, DEP-002, ASM-010 | Required source fields and pay-code mapping rules | PRC-02; XC-P07, I-5 | IC-06, IC-10 | Deterministic | Entire content | G / D |
| T5-R-23 | DEC-013, DEP-003, ASM-005 | Inheritance from parent entity | PRC-02 D2; XC-P08, I-6 | IC-07, IC-10 | Deterministic | Entire content; RSK-009 | G / D |
| T5-R-24 | SOL-003 FS-11 | Pa: approval waits; "no default approval" | PRC-04 D1, PRC-05 D3; LBB-09 | IC-14 | Deterministic guard | Authority DEC-007 | W |
| T5-R-25 | SOL-003 FS-14 | Pa: do not complete a decision or commit whose evidence cannot be recorded | LBB-14 | IC-15 | Proposed control | Not in baseline (SAF-08, SPC-05) | P |
| T5-R-26 | SAF-06, TV-15 | Pa: a result becomes stale after an upstream change (EXC-11) | PRC-03; LBB-04 | IC-11 | Deterministic | No staleness rule in baseline (SPC-03) | P (EXC-11 PROPOSED) |
| T5-R-27 | Q-08 | Whether a required field may be confirmed "not applicable", and by whom | PRC-02, PRC-03 | IC-10 | Human authority | Open | G / D |

Precedence. One precedence is explicit: approved rules prevail over AI. AIB-004 says AI output must not bypass statutory rules, business policies, validation, authorisation or activation gates; AIB-002 says deterministic rules and the statutory engines decide validity. No precedence among BR items, or between the solution's own rules (LBB-04) and statutory engine findings (XC-P03), is recorded. That is G.

## 6. Analytics requirement and measure register

Every KPI has baseline_status PENDING and target_status PENDING, and all are DRAFT (BIZ-004). The three programme targets come from Problem statement.md section 5 and are "not approved": KPI-001 at least 65 percent reduction, KPI-002 75 percent fewer touchpoints per 1,000 activations, and KPI-003 99.8 percent. All other KPIs have target_value NONE_ESTABLISHED.

None of the measures confers authority over a decision.

| Local ID | Business question | Measures (BIZ-004) | Decision context, user | Required IC, source | Type (where clear) | Gaps | Class |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| T5-AN-01 | Is activation faster? | KPI-001 (programme), KPI-004, KPI-011, KPI-022 | Programme benefit tracking, STK-010 | IC-08; batch timestamps (I-9) | Descriptive | Start and end points OQ-009; baseline OQ-005; KPI-022 depends on DEC-021 | Defined W; values G |
| T5-AN-02 | Does support effort fall? | KPI-002 (programme), KPI-005, KPI-017, KPI-019 | Benefit tracking; product prioritisation | Support case records (I-9, DEP-007) | Descriptive | Touchpoint definition OQ-008; data source not identified | Defined W; source G |
| T5-AN-03 | Are first payrolls right? | KPI-003 (programme), KPI-010 | Benefit tracking; dry-run fidelity | First-payroll correction records linked to batches | Descriptive | Disqualifying corrections and cohort boundary OQ-010; beyond VSB-01 (DEC-021) | Defined W; source G |
| T5-AN-04 | How much is caught before commit? | KPI-009 against KPI-010 | Dry-run fidelity, RSK-002 mitigation | IC-11 | Diagnostic (the pairing is diagnostic, per RSK-002) | Severity classes DEC-006 | W |
| T5-AN-05 | How effective are mapping and context resolution? | KPI-006, KPI-007, KPI-008 | Whether AI-001 and AI-002 earn their place (AIB-001) | IC-10, IC-15 | Descriptive; comparative (OPT-2 minus OPT-1) | Effort source not identified; evaluation design DEC-014 | W; method D |
| T5-AN-06 | Does record isolation work? | KPI-012, KPI-013 | Confirms BN-01 resolution | IC-08, IC-12 | Descriptive | None beyond baselines | W |
| T5-AN-07 | Is recovery safe? | KPI-014 | BR-008 control monitoring | Incident records | Descriptive | Incident source G | W |
| T5-AN-08 | Is remediation efficient? | KPI-015, KPI-016 | Remediation design, BO-005 | IC-13, IC-11 | Descriptive | None beyond baselines | W |
| T5-AN-09 | Are outcomes understandable? | KPI-018 | Outcome review design | Study or instrumentation | Descriptive | "method not decided" | W; method G |
| T5-AN-10 | Is history complete? | KPI-020 | Audit sufficiency, RSK-013 | IC-15 | Descriptive | Required events DEC-008 | W; content D |
| T5-AN-11 | Did anything activate without passing required checks? | KPI-021 (scope CANDIDATE) | Control assurance for BR-001 and BR-003 | IC-11 reconciled with IC-12 | Diagnostic control measure | Required checks DEC-006 | W (candidate) |
| T5-AN-12 | Group similar errors for triage | BIZ-007 JS-10: "conventional analytics to group similar errors" | Remediation (PRC-05) | IC-11, IC-13 | Descriptive | No KPI, story or grouping rule | P from a W mention |
| T5-AN-13 | How good is AI assistance? | Indirect only: KPI-007 covers all proposed mappings, AI or not | AIB-001 benefit test; DEC-014 evaluation | IC-15 (suggestion and decision) | n/a | No AI-specific acceptance, override or explanation-accuracy measure is catalogued; AI-003 acceptance criteria deferred to DEC-014 | G |

Whether any of this is delivered as in-product measurement is open: AR-08 and LBB-15 depend on DEC-023, and OOS-018 excludes a general-purpose analytics or reporting product. ASM-011 (measurable from existing records) is UNVALIDATED, and volumes (OQ-004) are unknown.

## 7. AI use-case register and boundary assessment

Process locations use the BIZ-007 journey stages (JS) mapped to processes in OPS-002 and LBB-12 in SOL-003. AI is reached only through LBB-11, which masks inputs, marks outputs as suggestions, records them and switches to the manual path (FS-08).

| Local ID | Source | Task | Location | Input, trust | Output role | Stays outside AI | Human authority | Fallback, failure | Status |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| T5-AI-01 | AI-001 | Suggest target fields for source columns, with uncertainty | JS-03; PRC-02 S2; LBB-12 | Column names and masked sample values (untrusted, SG-08); field catalogue; prior mappings only "if retention is permitted" (DEC-008) | Advisory | Deterministic mapping first; validation in JS-06 | STK-001 approves every suggestion (PRC-02 D1); release PRC-02 D3 UNRESOLVED | FS-08 manual path; FS-09 uncertainty shown, never auto-accepted; RSK-003 | CANDIDATE, DRAFT; W as candidate, approval D (DEC-014) |
| T5-AI-02 | AI-002 | Suggest matches between client and supported pay codes | JS-04; PRC-02 S5 | Client pay codes (via I-4, C per SOL-005 2.4); catalogue (I-5, A) | Advisory | Catalogue check and JS-06 validation | STK-001; unmatched codes surfaced, not guessed | FS-07, FS-08, FS-09; risk of similar but financially different codes | CANDIDATE; D (DEC-014) |
| T5-AI-03 | AI-003 | Plain-language explanation of an existing validation result | JS-10; PRC-05 S2 | Validation result, rule ID, field, masked | Explanatory | Validation result stays authoritative and is always shown | STK-001 decides any correction | Must not contradict the result; acceptance criteria not defined | CANDIDATE; no story (SAF-04, SPC-02); D |
| T5-AI-04 | AI-004 | Draft a corrective suggestion | JS-11; PRC-05 S3 | Exception, rule and context, masked | Draft only | Revalidation in JS-06 | Explicit approval under DEC-007 | Risk of a change to sensitive values; deferred until DEC-019 and DEC-020 | DEFERRED; no story (SAF-04) |
| T5-AI-05 | AI-005 | Determine entity or jurisdiction | JS-05 | n/a | n/a | Authoritative hierarchy and human judgement (PRC-02 D2) | STK-001, STK-003 | n/a | REJECTED, C as a recorded exclusion in epic-02 |
| T5-AI-06 | AI-006 | Decide validity or blocking | JS-06 | n/a | n/a | Rules and statutory engines | n/a | n/a | REJECTED |
| T5-AI-07 | AI-007 | Simulate or calculate payroll | JS-07 | n/a | n/a | XC-P03 (AIB-011) | n/a | n/a | REJECTED |
| T5-AI-08 | AI-008 | Approve or activate | JS-09 | n/a | n/a | LBB-07, LBB-09 | Reserved human decision | n/a | REJECTED |
| T5-AI-09 | AI-009 | Apply bulk fixes autonomously | JS-11 | n/a | n/a | LBB-08 with preview (BR-007) | PRC-05 D3 | n/a | REJECTED |

Boundary assessment:

1. Every retained use case is advisory, explanatory or draft-only. None approves, activates, commits, clears a finding or writes to a system of record. This is consistent with AIB-002, AIB-004, AIB-007 and OPS-003.
2. The AIB lists attached to AI-001 to AI-004 differ in ways the source does not explain (P observation, T5-CF-08):
   - AI-002 omits AIB-006 (masking), although it uses client pay-code descriptions.
   - AI-003 and AI-004 omit AIB-005 (input minimisation).
   - AI-004 omits AIB-003, AIB-009 and AIB-012.
   - Only AI-004 lists AIB-007 and AIB-008.
3. The AIB-007 text ("AI cannot approve, activate or commit") is narrower than SOL-003's structural rule of no AI write path to any system of record (DFF-07, open). Both are kept separate here.
4. Open questions for model risk, privacy and explainability, all G or D:
   - Who governs AI use: OQ-011, G-15, XC-P11.
   - Where the model runs: IAF-06, IPC-02.
   - Masking confirmation: PCR-013.
   - Retention of prompts and suggestions: DEC-008, DPC-06.
   - Evaluation data and thresholds: DEC-014.
   - Whether earlier client mappings may be reused: DEC-008.
5. Two AI governance boundaries in the Task 5 learning guide have no direct equivalent among AIB-001 to AIB-012: untrusted input, where "isolation is not consent", and approved communication templates. Untrusted input is covered by SG-08 (W). Templates have no repository counterpart, and user notification is an unmodelled route (SAF-12), so templates are G.

## 8. Integrated decision interaction framework

The repository models the sequence explicitly (OPS-002 processes, the revalidation loop, VSB-01), so it is W rather than P, apart from the items marked P. Mechanisms:

- Deterministic rules: LBB-04, plus the statutory engines through LBB-05 and I-1 and I-2.
- Analytics: LBB-15, conditional on DEC-023. It informs and never gates.
- AI: LBB-12 through LBB-11.
- Human decisions: enforced by LBB-09.
- Progression and commit: LBB-06 and LBB-07 through LBB-16 and I-3.

| Local ID | Decision point | Rules | Analytics | AI | Human | Gate and next step | Recording | Failure path |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| T5-DP-01 | PRC-01 D1 input usable | T5-R-17 | KPI-004 | None | None | To PRC-01 D2, or EXC-01 | IC-08 | FS-06 |
| T5-DP-02 | PRC-01 D2 continue to mapping | Context required (DEC-010) | None | None | STK-001 (ARC-004 assumption) | To PRC-02 | IC-09 | EXC-20; resume or abandon DEC-011, Q-02 |
| T5-DP-03 | PRC-02 D1 accept, edit or reject mapping | BR-004 | KPI-006, KPI-007 | AI-001, AI-002 optional | STK-001 | Mapping usable by validation | IC-10, IC-15 (AIB-010) | FS-08, FS-09; EXC-02, EXC-03, EXC-05 |
| T5-DP-04 | PRC-02 D2 entity or jurisdiction | BR-004, T5-R-23, CON-005 | KPI-008 | None (AI-005 rejected) | STK-001 performs, STK-003 accountable (A) | Record flagged or resolved | IC-10 | FS-07; EXC-04 |
| T5-DP-05 | PRC-02 D3 release to validation | BR-004 | None | None | UNRESOLVED (DEC-007); three options recorded | To PRC-03 or held | IC-14 | FS-11 |
| T5-DP-06 | PRC-03 D1 severity class | T5-R-18, T5-R-21 | KPI-009 | None (AI-006 rejected) | Policy owner STK-003 (A); policy D | Blocking, review or informational | IC-11 | FS-01, FS-10; EXC-06 to EXC-09 |
| T5-DP-07 | PRC-03 D2 dry-run gate | BR-006, CON-002 | KPI-009 against KPI-010 | None (AI-007 rejected) | UNRESOLVED; whether a gate exists is D (Q-06) | To PRC-04, or wait or PRC-05 | IC-11 | FS-02; EXC-10 |
| T5-DP-08 | PRC-04 D1 approve activation | BR-001, BR-003, T5-R-24 | Outcome evidence only | None (AI-008 rejected) | UNRESOLVED (DEC-007, Q-01); no story (PCR-012) | Processing starts, or EXC-19 | IC-14 with the deciding person (AIB-008) | FS-11 |
| T5-DP-09 | Commit (LBB-07, I-3), part of PRC-04 | Eligibility and approval re-checked right before commit (SOL-003 LBB-07) | KPI-013, KPI-021 | None | None at commit | Per-record commit to XC-P01 or XC-P04 (IAF-03) | IC-12 | FS-03, FS-04 (unknown outcome stays unknown), FS-05 |
| T5-DP-10 | PRC-04 D2 isolate or stop | T5-R-19, CON-008 | KPI-012 | None | Rule owner STK-003 (A) | EXC-12 or EXC-13 | IC-12, IC-08 | FS-13 |
| T5-DP-11 | PRC-04 D3 safe retry | BR-008 | KPI-014 | None | STK-005 performs, STK-004 accountable (A); Q-05 | Retry or EXC-14 | IC-12 | FS-12; DEC-017 |
| T5-DP-12 | PRC-05 D1 corrective suggestion | BR-005 | KPI-015 | AI-003 explains; AI-004 deferred | STK-001 | Correction, or EXC-15 manual | IC-13, IC-15 | DEC-020 |
| T5-DP-13 | PRC-05 D2 bulk-fix eligibility | T5-R-20, BR-007 | KPI-016 | None (AI-009 rejected) | Rule owner STK-003 (A) | Proceed, or EXC-17 | IC-13 | DEC-019 |
| T5-DP-14 | PRC-05 D3 authorise sensitive change or bulk fix | BR-007, BR-009 | None | None | UNRESOLVED (DEC-007); three options recorded | Apply (S7) or reject; then only corrected records go back to PRC-03 S1 | IC-14 | FS-11; EXC-18; dry run on corrections Q-07 |
| T5-DP-15 | PRC-06 D1 visibility of sensitive detail | BR-009, CON-004 | None | None | Rule owner STK-011 (inferred role) | Shown or withheld | n/a | DEC-008 |
| T5-DP-16 | PRC-06 D2 ready to leave review | BR-002 | KPI-018, KPI-020 | None | STK-001 for the batch; cohort go-live with unresolved records UNRESOLVED (DEC-021, Q-04) | VSB-01 boundary, or back to PRC-05 | IC-12, IC-15 | EXC-21; RSK-012 |

Three points about the framework:

- Analytics feed evidence into T5-DP-03, T5-DP-07 and T5-DP-16 but never set a gate.
- AI appears only in T5-DP-03 and T5-DP-12.
- Every reserved human decision (T5-DP-05, T5-DP-07, T5-DP-08, T5-DP-14 and the cohort part of T5-DP-16) has its authority unresolved, and FS-11 prevents a default approval.

## 9. Decision-rights and human-oversight matrix

Role assignments come from ARC-004 and are A. No approval matrix exists.

| Local ID | Decision | Performer | Accountable or approver | Separation of duties | Class |
| :-- | :-- | :-- | :-- | :-- | :-- |
| T5-H-01 | Mapping and suggestion acceptance | STK-001 | STK-001 (CAP-015) | Not stated | A |
| T5-H-02 | Entity or jurisdiction resolution | STK-001 | STK-003 | Not stated | A |
| T5-H-03 | Release to validation | Options only | UNRESOLVED | Option 2 implies separation | D (DEC-007) |
| T5-H-04 | Severity and stop policy | n/a | STK-003 decides the policy (BIZ-005 decide_by) | n/a | D (DEC-006) |
| T5-H-05 | Dry-run gate | n/a | UNRESOLVED | n/a | D (Q-06, DEC-016) |
| T5-H-06 | Activation approval | Options only | UNRESOLVED; CAP-031 owner STK-003 is A | Q-01 open | D |
| T5-H-07 | Safe retry | STK-005 | STK-004 | n/a | A; Q-05 |
| T5-H-08 | Sensitive change or bulk-fix authorisation | Options only | UNRESOLVED; CAP-032 owner STK-003 is A | Option 2 implies separation; Q-01 | D |
| T5-H-09 | Visibility rules | n/a | STK-011 (inferred) | n/a | A; D (DEC-008) |
| T5-H-10 | Cohort proceeds with unresolved records | n/a | UNRESOLVED | n/a | D (DEC-021, Q-04) |
| T5-H-11 | Fraud indicator, dispute, tax escalation | n/a | UNRESOLVED | n/a | G / D (Q-03, Q-09, Q-10; EXC-22, EXC-23 PROPOSED) |
| T5-H-12 | AI governance and use approval | n/a | Unknown framework and owner | n/a | G (OQ-011, G-15) |

AI holds no decision right in any row. Analytics hold none either.

## 10. Traceability matrix

| Item | Bottleneck, objective | Process | CAP | IC | AR, LL, LBB | I, IX | AIB, SG | Decisions |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| T5-R-01, T5-R-18, T5-DP-06 | BN-01; BO-003, BO-006 | PRC-03 | CAP-020 | IC-11 | AR-03; LL-04; LBB-04, LBB-05 | I-1 | AIB-002, AIB-004 | DEC-006, DEC-015 |
| T5-R-02, T5-R-11, T5-R-19, T5-DP-10 | BN-01 | PRC-04 | CAP-023 | IC-12 | AR-05; LL-06; LBB-06, LBB-07 | I-3 | n/a | DEC-006 |
| T5-R-04, T5-DP-03 to T5-DP-05 | BN-02, BN-03 | PRC-02 | CAP-013 to CAP-018 | IC-06, IC-07, IC-10 | AR-02; LL-03; LBB-03, LBB-09 | I-4, I-5, I-6 | AIB-009; SG-07 | DEC-007, DEC-012 to DEC-014 |
| T5-R-05, T5-DP-14 | BN-05 | PRC-05 to PRC-03 | CAP-026 | IC-13, IC-11 | AR-06; LL-07; LBB-08 | I-1 | n/a | Q-07, PCR-014 |
| T5-R-06, T5-DP-07 | BN-04 | PRC-03 | CAP-021 | IC-11 | AR-04; LBB-05 | I-2 (conditional) | AIB-011 | DEC-016, Q-06 |
| T5-R-08, T5-DP-11 | n/a | PRC-04 | CAP-024 | IC-12 | AR-05; LBB-07 | I-3 | n/a | DEC-017, Q-05 |
| T5-R-09, T5-DP-15 | n/a | PRC-06 | CAP-033, CAP-034 | IC-01 to IC-05 | AR-10; LL-10; LBB-10 | IX-02 | SG-02 | DEC-008 |
| T5-DP-08, T5-DP-09, T5-H-06 | BN-01 | PRC-04 | CAP-031, CAP-023 | IC-14, IC-12 | AR-09, AR-05; LBB-09, LBB-07 | IX-01 (no default), I-3 | AIB-007, AIB-008; SG-03 | DEC-007, Q-01, PCR-012 |
| T5-AN-01 to T5-AN-03 | BO-001, BO-002, BO-004 | PRC-06 | CAP-030 (provisional) | IC-16 | AR-08; LBB-15 | I-9 (optional) | n/a | DEC-005, DEC-023, OQ-008 to OQ-010 |
| T5-AN-10 | BO-007 | PRC-06 | CAP-029 | IC-15 | AR-07; LBB-14 | IX-03 (hold rule P) | AIB-010; SG-09, SG-10 | DEC-008 |
| T5-AI-01, T5-AI-02 | BN-02 | PRC-02 | CAP-013, CAP-014 | IC-10, IC-15 | AR-11; LL-05; LBB-11, LBB-12 | None mapped; model location G (IAF-06) | AIB-001 to AIB-006, AIB-009, AIB-010, AIB-012 | DEC-014, PCR-013 |
| T5-AI-03, T5-AI-04 | BN-05 | PRC-05 | CAP-025 | IC-11, IC-13, IC-15 | AR-11; LBB-11, LBB-12 | Same | Same | DEC-014, DEC-019, DEC-020; SAF-04 |

REL identifiers. The REL-011 to REL-079 identifiers in the Task 5 learning guide do not exist in this repository; I-1 to I-9 and IX-01 to IX-03 are the equivalents used here (T5-CF-01).

No mapping was created to XC-P06, I-7 or I-8. Each exists only conditionally or as a boundary (IAF-10, DEC-004, DEC-021).

## 11. Security, privacy, governance and operational considerations

1. Masking and minimisation (AIB-005, AIB-006) are pending security confirmation (PCR-013). Their owners are proposed only (G-15; STK-011 and STK-012 are A).
2. Retention of AI inputs, suggestions and decisions is not set (DEC-008, DPC-06). AI-001's reuse of earlier mappings depends on it.
3. Recording obligations exist in principle (AIB-008, AIB-010, SG-09). Required events are undecided (DEC-008), and SG-10 says history "is not described as immutable". No universal audit coverage is claimed.
4. Banking-detail fraud indicators (EXC-22) and disputes (EXC-23) are PROPOSED. They have no detection rule, owner or route (Q-09, Q-10, SAF-12).
5. Jurisdiction-dependent privacy and statutory obligations cannot be stated (DEC-001, OQ-002, CON-005).
6. Operationally, no AI path blocks delivery (FS-08). Every rule or engine unavailability becomes a limitation or hold, never a pass (FS-01, FS-10). An unknown commit outcome is never assumed (FS-04). Recovery remains D (DEC-017).

## 12. Assumptions (A), information gaps (G), decisions (D) and local proposals (P)

A:

- ASM-001 to ASM-014 are all UNVALIDATED; ASM-006, ASM-007, ASM-008 and ASM-011 matter most for this task.
- A-01 to A-07 are UNVALIDATED.
- AD-02 has a working assumption that XC-P01 or XC-P04 is the system of record.
- Role assignments come from ARC-004.

G:

- Rule content: T5-R-21 to T5-R-23 and T5-R-27.
- Owner, approver, effective date and version for every rule.
- Precedence between LBB-04 rules and XC-P03 findings.
- KPI data sources, baselines and volumes: OQ-004, OQ-005, DEP-007.
- AI-specific quality measures (T5-AN-13).
- AI governance framework (OQ-011) and its owners (G-15).
- Communication templates.
- The state model (G-16).
- The eight unnamed SOL-005 concepts.

D:

- DEC-001 to DEC-021 and DEC-023: all OPEN.
- Q-01 to Q-10: all OPEN.
- AD-01, AD-02 and AD-03.
- DEP-001 to DEP-009: all OPEN.
- DEC-022 is DECIDED and treated as C.

P (this analysis):

- T5-R-25 (evidence-recording hold, from SAF-08) and T5-R-26 (staleness).
- T5-AN-12 (error grouping).
- The AIB-list inconsistency reading (T5-CF-08).
- The treatment of KPI-009 against KPI-010 as a diagnostic pair.

## 13. Source conflicts and reconciliation issues

| Local ID | Conflict | Positions | Treatment |
| :-- | :-- | :-- | :-- |
| T5-CF-01 | The Task 5 learning guide uses banking-scenario identifiers | Guide: AIB-001 to AIB-010 (different text), SOL-01 to SOL-19, INF-01 to INF-22, XC-01 to XC-09, REL-011 to REL-079, AUTH-029. Repository: AIB-001 to AIB-012, LBB, IC, XC-P, I and IX; no AUTH record | Repository identifiers used; guide identifiers not imported |
| T5-CF-02 | Same DEC and OQ numbers, different topics | Guide DEC-005 approval matrix = repository DEC-007. Guide DEC-011 residency: no repository DEC; residency is G (SOL-006 7a ties it to DEC-001). Guide DEC-012 conditional activation: no repository DEC; nearest is DEC-021 and Q-04. Guide OQ-006 AI governance = repository OQ-011. Guide OQ-008 and OQ-009 volumes and NFRs = repository OQ-004 and SOL G-04, G-10; repository OQ-008 and OQ-009 are touchpoint and cycle-time definitions. Guide DEC-102 to DEC-104 do not exist | Repository meanings used throughout |
| T5-CF-03 | Task 4 guide section 14 expects a reviewed architecture with an Architecture Review Report | Task 04.7 not run; SOL-006 0.1 and SOL-001, SOL-002 0.1 unreviewed | Analysis proceeds on working drafts; flagged as the main limitation |
| T5-CF-04 | Release authority | OPS-002 PRC-02 D3 is a RESERVED_HUMAN_DECISION with UNRESOLVED authority; OPS-003 lists release as reserved "if DEC-007 requires it"; SAF-03 says CAP-015 release sits outside AR-09 | Kept as D; both positions preserved |
| T5-CF-05 | Dry run as a gate | CON-002 says validation and simulation "must occur" before hard commit; OPS-002 PRC-03 D2 gives an "optional" option; Q-06 and SAF-09 open | Not reconciled; recorded as D |
| T5-CF-06 | AI-003 and AI-004 have no stories | BIZ-007 maps them to PA-12, PA-13, PA-14; SAF-04 says there is no story for them; SPC-02 not applied | Both recorded; AI-003 and AI-004 stay CANDIDATE and DEFERRED |
| T5-CF-07 | DEC-014 scope | DEC-014 asks only about mapping suggestions; AI-003 defers its explanation acceptance criteria to DEC-014 | Possible scope gap (P); no decision covers explanation quality |
| T5-CF-08 | Inconsistent AIB lists for AI-001 to AI-004 | See section 7, point 2 | Reported, not corrected |
| T5-CF-09 | AIB-007 wording against the structural rule | AIB-007 text against SOL-003's "no write path" (DFF-07) | Both kept |
| T5-CF-10 | PCR-006 status | ARC-007 PENDING; BIZ-005 DEC-022 DECIDED (DGF-02) | DEC-022 treated as C |
| T5-CF-11 | Measurement scope | AR-08, LBB-15 and the KPI catalogue against OOS-018 and DEC-023 | Kept D |

## 14. Task 04.5 and Task 04.6 carry-forward findings

All remain open as their sources record them. None was resolved by this analysis.

- SOL-005: DFF-02, DFF-04, DFF-05 and DFF-07 to DFF-12 open. DFF-01, DFF-03 and DFF-06 were resolved in the Task 04.5 review.
- SOL-006: DGF-01 to DGF-06 open. Decision-relevant ones: DGF-02 (PCR-006) and DGF-05 (IC-06 route status).
- SAF-01 to SAF-12 and IAF-01 to IAF-10 open. Decision-relevant ones: SAF-03, SAF-04, SAF-06, SAF-07, SAF-08, SAF-09, SAF-12, IAF-06 and IAF-07.
- Not applied: PCR-002 to PCR-016 (PCR-001 applied outside Task 02), EPC-01 to EPC-05, SPC-01 to SPC-06, IPC-01 to IPC-08, and DPC-02, DPC-03 (names), DPC-05, DPC-06 and DPC-07.
- SOL-006 rendering was not performed and its validation was source-level only.

## 15. Quality review and acceptance checklist

| Check | Result |
| :-- | :-- |
| Material claims cite a source or carry A, G, D or P | Met |
| No invented rule, threshold, KPI target or obligation | Met; only the three Problem statement targets are quoted, as targets |
| AI advisory; human decision rights explicit | Met; authorities shown as UNRESOLVED where they are |
| Activation only through the deterministic workflow after checks and approval | Met (T5-DP-08, T5-DP-09) |
| No AI direct write or workflow bypass | Met |
| Analytics not treated as authority | Met |
| Identifiers and statuses preserved; conflicts reported | Met (section 13) |
| Task 04.5 and 04.6 findings visible | Met (section 14) |
| Mermaid validation | Not performed; no diagram produced |
| Internal consistency | Consistent, subject to the reported source conflicts and the limitation that not every source was read in full (section 3) |

## 16. Task 06 handover recommendations, in priority order

1. Decide whether to run Task 04.7 before Task 06, because the Task 4 guide expects a reviewed architecture (T5-CF-03).
2. Carry the 16 decision points (T5-DP-01 to T5-DP-16) as candidate specification anchors. Each has its rule, AI, human and gate responsibilities kept separate, and its authority marked UNRESOLVED where it is.
3. Carry the rule register as rule concepts with content placeholders bound to DEC-006, DEC-012, DEC-013, DEC-015 and DEC-019. Task 06 should not specify rule content until those decisions exist.
4. Carry the AI boundary for UISpec purposes:
   - Suggestions are marked as suggestions.
   - Uncertainty is always shown.
   - The validation result is always displayed next to an AI-003 explanation.
   - A manual path exists on every AI-assisted screen (AIB-012, FS-08).
   - Every acceptance or rejection is recorded (AIB-010).
5. Carry the decision-recording needs (IC-14, IC-15) with DEC-008 as the open dependency, and FS-14 as P only.
6. Carry KPI-001 to KPI-022 as measure definitions, and treat in-product measurement as conditional on DEC-023.
7. Ask the owners to resolve T5-CF-04 to T5-CF-08 before specification, in particular the missing AI-003 and AI-004 stories and the DEC-014 scope for explanations.

## 17. Governance statement

| Item | Status |
| :-- | :-- |
| Status | Task 05 working analysis, DRAFT, accepted by the user as a working draft for progression |
| Files created | One: docs/solution/SOL-007-rules-analytics-ai-decision-framework.md, written at the user's request after the read-only analysis |
| Existing files changed by the analysis | None |
| Proposed changes applied | None |
| Repository identifiers created | None other than SOL-007; T5 references are local |
| Formal human approval | Not obtained |

Task 05 analysis is a learning output and working proposal only. It is not formal approval, an approved baseline, or authorisation to modify repository artifacts or begin Task 06 implementation.

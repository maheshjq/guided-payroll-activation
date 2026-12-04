# Task 06, Structured Specifications and UISpec Contract: Working Draft

## Document control

- Artifact: SPEC-001
- Task: Task 06 (Structured Specifications and UISpec Contract)
- Version: 0.2
- Date: 2026-12-04
- Change history: 0.1 first draft. 0.2 adds the screen composition matrix (10.3.1), the missing workflow links on six screens, the UISpec envelope and payload example (10.11), the JSON Schema proposal and validation examples (11.1, 11.2), schema validation results (11.3) and a stricter V-09, following the diagram "UISpec Envelope and Schema, A Practical Example".
- Status: DRAFT. Working analysis. Ready for human review. Nothing has been approved.
- Approval record: None.
- Basis: docs/prompts/task-06-structured-specifications-uispec-contract-prompt.md, derived from the Task 6 learning guide Part II and the diagram "Eight Specifications to UISpec Contract".
- Authorisation: the user authorised, in the session of 2026-12-04, proceeding without Task 04.7 and writing this one file. No commit was authorised.

All SP- and UI- references in this document are local to SPEC-001. They are not repository identifiers. T5 references are local to SOL-007 and are cited as such.

## 1. Executive summary and status

SPEC-001 translates Task 01 to Task 05 into 124 structured specifications across the eight specification types and a technology-neutral UISpec contract of 15 screens composed from them. Every specification is traceable to a repository source, but most rule content, decision authority, state models, field lists and KPI baselines remain open decisions or gaps, so the catalogue is a contract skeleton and is not ready for implementation.

Status by type:

| Type | Local range | Count | Readiness |
| :-- | :-- | :-- | :-- |
| RULE | SP-RULE-01 to SP-RULE-27 | 27 | Concepts W; content mostly D or G |
| DECISION | SP-DEC-01 to SP-DEC-16 | 16 | Structure W; five reserved decisions have UNRESOLVED authority |
| WORKFLOW | SP-WF-01 to SP-WF-06 | 6 | Steps W; state model G (G-16) |
| COMPONENT | SP-CMP-01 to SP-CMP-16 | 16 | Responsibilities W; placement D (AD-01, AD-02) |
| INTEGRATION | SP-INT-01 to SP-INT-12 | 12 | Modelled dependencies only; every interface G |
| INFORMATION | SP-INF-01 to SP-INF-16 | 16 | Concept names W; data elements G for all |
| AI_CAPABILITY | SP-AI-01 to SP-AI-09 | 9 | Three advisory CANDIDATE, one DEFERRED, five prohibitions |
| KPI | SP-KPI-01 to SP-KPI-22 | 22 | Names W; baselines and targets PENDING |
| UISPEC | UI-SCR-01 to UI-SCR-15 | 15 screens | Composed contract P on W sources |

The metamodel, the type taxonomy, the local ID scheme, the YAML format proposal and every UISpec screen boundary are P. Validation actually run (section 11.3): a cross-reference check of every repository identifier cited in this file; a completeness check of the screen composition matrix; and validation of the illustrative UISpec example and ten invalid variants against the proposed JSON Schema, using a minimal standard-library validator. No full JSON Schema validator and no YAML parser were run.

## 2. Authorisation and execution boundary

| Activity | Authorised | Basis | Performed |
| :-- | :-- | :-- | :-- |
| Read-only inspection | Yes | Prompt section 1 | Yes |
| Proceed without Task 04.7 | Yes | User answer, 2026-12-04 | Yes |
| Create SPEC-001 | Yes, this file only | User answer, 2026-12-04 | Yes |
| Modify, move or delete existing files | No | Prompt section 1 item 9 | No |
| Scratch files in the repository | No | Prompt section 1 item 9 | No; the cross-reference script ran from the session scratchpad outside the repository |
| Dependency installation | No | Prompt section 1 item 9 | No |
| Git stage, commit, push | No | Prompt section 1 item 9 | No |

The repository has no authorisation register. Governance evidence is CLAUDE.md, the validation records in the root validation folder (Task 01 to Task 03 Part 1 only) and the document control blocks of SOL-001 to SOL-007 (G). The prompt names docs/validation; the folder is at the repository root (P observation, recorded in section 13).

Branch at start: claude/magical-mayer-itgbof. Working tree at start: docs/project-recap.md modified, and the Task 06 prompt untracked.

## 3. Repository and source inventory

| Path | Artifact, version, status | Inspection | Class | Used for |
| :-- | :-- | :-- | :-- | :-- |
| CLAUDE.md | Project instructions | Full | C for rules it states | Carry-forward rules |
| docs/business/BIZ-003-stakeholder-register.yaml | BIZ-003 | IDs and names | W | STK-001 to STK-013 |
| docs/business/BIZ-004-business-objectives-and-kpi-catalogue.yaml | BIZ-004, DRAFT | IDs and names | W; baselines and targets PENDING | SP-KPI |
| docs/business/BIZ-005, BIZ-008 | DRAFT | Through SOL-007 citations | W | DEC, OQ, CON, OOS |
| docs/business/BIZ-007-ai-opportunity-assessment.yaml | BIZ-007, BINDING_ON_APPROVAL for AIB | AI-001 to AI-004 names; rest through SOL-007 | W | SP-AI |
| docs/architecture/ARC-006-business-architecture-blueprint.md | ARC-006 | Through SOL-007 section 5 | W | BR-001 to BR-009 |
| docs/operations/OPS-002-operational-process-model.yaml | OPS-002 | All steps, performers, classifications | W | SP-WF, UI-SCR |
| docs/operations/OPS-003, OPS-009 | Task 03 Part 1 | Through SOL-007 citations | W | EXC, Q, A |
| docs/solution/SOL-003-solution-architecture-blueprint.md | SOL-003 0.x DRAFT | LBB table, FS table, G-16 | W | SP-CMP, FS |
| docs/solution/SOL-004-integration-architecture.md | SOL-004 DRAFT | Outline, sections 3.3, 7, 10 | W | SP-INT |
| docs/solution/SOL-005-data-flows.md | SOL-005 0.2 DRAFT | Outline, section 3 | W | SP-INF |
| docs/solution/SOL-006-architecture-diagrams.md | SOL-006 0.1, unreviewed | Document control and summary | W, unreviewed | Limitation only |
| docs/solution/SOL-007-rules-analytics-ai-decision-framework.md | SOL-007 0.1, accepted as working draft | Sections 5 to 16 in full | W | Primary input |
| product-backlog.md | Backlog | Story titles; PA-03 to PA-06 criteria in full | W | Test references |
| epic-01 to epic-06 | Epics | Not reread; cited through OPS-002 and SOL-007 | W | Traceability |
| docs/learning (Task 6 guide) | Learning guide | Provided by the user as a PDF; no Task 6 guide file in docs/learning | n/a | Method |

## 4. Source completeness and limitations

1. Task 04.7 (Architecture Review) has not run, and SOL-006 0.1, SOL-001 0.1 and SOL-002 0.1 are unreviewed (SOL-007 T5-CF-03). Every COMPONENT and INTEGRATION specification therefore rests on unreviewed architecture. This is the main limitation.
2. There is no approved state model, decision model, requirements catalogue or controls catalogue (G-16, SOL-003 section 2). All UI states below map to state words used in OPS-002 and SOL-003, not to an approved model.
3. No field lists exist for any information concept (DEC-009, DEC-012; SOL-005 section 3). UISpec fields are therefore specified at concept level; only the illustrative screen names placeholder fields.
4. No accessibility, responsive or localisation requirement exists in any source artifact (repository search on 2026-12-04, excluding the learning folder). These areas are G.
5. BIZ-005, BIZ-008, ARC-006, OPS-003, OPS-009 and the epics were not reread in full for this task; their content is cited as SOL-007 recorded it. A reviewer should spot-check against the originals.
6. SOL-004 and SOL-005 were read in outline and in the sections cited; findings IAF-01 to IAF-10 and DFF-01 to DFF-12 are carried by reference, not re-analysed.

## 5. Common metamodel (P)

### 5.1 Envelope

Every specification uses one envelope. Mandatory (M), conditional (C) and optional (O) properties:

| Group | Property | M, C, O | Rule |
| :-- | :-- | :-- | :-- |
| Identity | specification_id | M | Stable, never recycled; pattern SP-TYPE-NN or UI-KIND-NN |
| Identity | specification_type | M | RULE, DECISION, WORKFLOW, COMPONENT, INTEGRATION, INFORMATION, AI_CAPABILITY, KPI or UISPEC |
| Identity | name, version | M | Version starts 0.1 |
| Meaning | purpose, scope | M | Plain language, testable |
| Provenance | source_references | M | Exact repository IDs and sections; at least one |
| Provenance | derived_from | C | Required when the specification restates a T5 item |
| Governance | evidence_status | M | One of C, W, A, G, D, P |
| Governance | lifecycle_status | M | DRAFT, IN_REVIEW, BASELINED, SUPERSEDED |
| Governance | approval_status | M | NOT_APPROVED until an approval record exists |
| Governance | decision_references | C | Required when any element depends on an open DEC, Q, AD or OQ |
| Relationships | requirements, capabilities, components, information, rules, decisions, tests | O | Typed references only to existing IDs |
| Contract | inputs, outputs, preconditions, postconditions, constraints | C | Only evidence-supported content; otherwise UNKNOWN with a gap or decision reference |
| Validation | acceptance_criteria, test_references | C | PA acceptance criteria where they exist; otherwise GAP |
| Lifecycle | change_history | M | One entry per version |

Evidence status, lifecycle status and approval status are independent. A BASELINED specification can still hold G elements, and nothing in this document is beyond DRAFT and NOT_APPROVED.

Unknowns are represented as a value of UNKNOWN plus a reference, for example "UNKNOWN (DEC-006)". An empty property means not applicable, never unknown.

### 5.2 Type-specific payloads

| Type | Payload properties |
| :-- | :-- |
| RULE | rule_concept, character (deterministic, policy, governance, scope), content_status, placeholder, enforced_by, applies_at |
| DECISION | decision_point, performer, authority, outcomes, gate_next_step, recording, failure_path, ai_role |
| WORKFLOW | stages, steps (id, performer, classification), decision_points, transitions, exceptions, states |
| COMPONENT | responsibility, realises (AR, CAP, LL), provides, depends_on, placement_options |
| INTEGRATION | counterpart (XC-P), pattern, direction, information, result_states, failure_behaviour, interface_status |
| INFORMATION | concept_name, origin, producers, consumers, candidate_sensitivity, retention_status, data_elements |
| AI_CAPABILITY | use_case_status, purpose, inputs_and_trust, outputs, prohibited_actions, human_oversight, precedence, evaluation, manual_path, masking, uncertainty, recording |
| KPI | measure_name, question, formula_status, data_sources, baseline_status, target_status, decision_conditions |
| UISPEC | journey, screens, fields, actions, states, messages, permissions, contributing_specifications |

### 5.3 Format proposal (D)

docs/business and docs/operations hold structured artifacts as YAML, so YAML is the proposed specification format, one file per type with a shared envelope. This is a decision for human approval (local decision SP-D-01). The illustrative envelope below is not a source fact and is not an executable schema.

```yaml
# Illustrative only. Not an approved schema.
specification_id: SP-DEC-08
specification_type: DECISION
name: Approve activation
version: "0.1"
source_references: [OPS-002 PRC-04 S2, "SOL-007 T5-DP-08", "SOL-007 T5-H-06"]
evidence_status: D
lifecycle_status: DRAFT
approval_status: NOT_APPROVED
decision_references: [DEC-007, Q-01, PCR-012]
payload:
  performer: UNKNOWN (DEC-007)
  authority: UNRESOLVED (DEC-007)
  outcomes: [approved, not approved]   # outcome words from OPS-002; EXC-19 when not approved
  failure_path: FS-11 decision waits; no default approval
  ai_role: none (AI-008 rejected)
```

## 6. Specification taxonomy and conventions (P)

The eight types follow the diagram. UISpec is not a ninth peer type: its envelope carries a contributing_specifications property, and every screen element must reference at least one specification of the eight types. A UISpec element with no contributing specification is invalid (validation rule V-09, section 11).

Conventions:

- Local IDs: SP-RULE-NN, SP-DEC-NN, SP-WF-NN, SP-CMP-NN, SP-INT-NN, SP-INF-NN, SP-AI-NN, SP-KPI-NN; UI-SCR-NN screens, UI-ACT-NN actions, UI-ST-NN states, UI-MSG-NN messages, UI-CR-NN contract rules. Where a one-to-one source exists the number matches it (SP-RULE-05 is T5-R-05, SP-CMP-05 is LBB-05, SP-INF-05 is IC-05, SP-KPI-05 is KPI-005, SP-AI-05 is AI-005).
- Names of information concepts are exactly as SOL-005 section 3.
- Rule content is never written; a placeholder is bound to the deciding item.

## 7. RULE, DECISION and WORKFLOW findings

### 7.1 RULE specifications

Each SP-RULE-NN derives from SOL-007 T5-R-NN, which holds the quotation or paraphrase. The table records the specification view: where it is enforced, where it applies, its UI effect and its placeholder.

| Spec | Source | Rule concept | Enforced by | Applies at | UI effect | Content placeholder | Class |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| SP-RULE-01 | BR-001 | Activation-blocking issue prevents activation | LBB-04, LBB-07 | SP-DEC-06, SP-DEC-08, SP-DEC-09 | Blocked records cannot be selected for activation | "Blocking criteria, pending DEC-006" | W; content D |
| SP-RULE-02 | BR-002 | Invalid record never hides other records' status | LBB-06, LBB-01 | SP-DEC-10, SP-DEC-16 | UI-CR-04 | None | W |
| SP-RULE-03 | BR-003 | Partial commit preserves required controls | LBB-07 | SP-WF-03, SP-WF-04 | None direct | "Required controls, pending DEC-015, OQ-002" | W; content G |
| SP-RULE-04 | BR-004 | Ambiguity is surfaced, never guessed | LBB-03 | SP-DEC-03 to SP-DEC-05 | Requiring-review state on mappings and assignments | "Ambiguity criteria, not defined" | W |
| SP-RULE-05 | BR-005 | Corrections are rechecked before proceeding | LBB-06, LBB-08 | SP-DEC-14 | UI-CR-05 | "Dry run on corrections, pending Q-07, PCR-014" | W |
| SP-RULE-06 | BR-006 | Dry run creates no live effect | LBB-05 | SP-DEC-07 | Dry-run results labelled non-committing | Feasibility A (ASM-006) | W |
| SP-RULE-07 | BR-007 | Bulk fix shows affected records and fields first | LBB-08 | SP-DEC-13, SP-DEC-14 | UI-CR-06 | "Eligible fields, pending DEC-019" | W |
| SP-RULE-08 | BR-008 | No duplicate activation effects on failure or retry | LBB-07 | SP-DEC-09, SP-DEC-11 | Retry action only after safe-retry check | "Retry behaviour, pending DEC-017" | W |
| SP-RULE-09 | BR-009 | Sensitive detail hidden from unauthorised users | LBB-10 | SP-DEC-15 | UI-CR-09 | "Visibility rules, pending DEC-008" | W |
| SP-RULE-10 | CON-002 | Validation and simulation before hard commit | LBB-06 | SP-DEC-07 | Activation request gated on results | "Dry-run mandatory or optional, pending Q-06, DEC-016" (T5-CF-05) | W |
| SP-RULE-11 | CON-003 | Isolate invalid records, keep valid status | LBB-06 | SP-DEC-10 | UI-CR-04 | "Stop conditions, pending DEC-006" | W |
| SP-RULE-12 | CON-004 | Protect identity, compensation, tax, benefit, banking data | LBB-10, LBB-11 | All screens | Masked display of high-sensitivity concepts | "Legal basis, pending DEC-001; retention DEC-008" | W; content G |
| SP-RULE-13 | CON-005 | No jurisdiction assumed without authoritative source | LBB-03, LBB-05 | SP-DEC-04 | Jurisdiction shown with its source, or flagged | "Jurisdictions, pending DEC-001, OQ-002" | C |
| SP-RULE-14 | CON-006, AIB-012 | AI optional; never blocks core activation | LBB-11 | SP-DEC-03, SP-DEC-12 | UI-CR-03 | None | W |
| SP-RULE-15 | CON-008 | No fixed error-rate suspension threshold without policy | LBB-04 | SP-DEC-10 | No threshold indicator shown | Policy absent | W |
| SP-RULE-16 | CON-007 | Historical payroll migration excluded | n/a | Scope | No screen offers history import | None | C |
| SP-RULE-17 | PRC-01 D1 | Input usable, or rejected with a specific reason | LBB-02 | SP-DEC-01 | File-level message (UI-MSG-01) | "Formats and fields, pending DEC-009" | W |
| SP-RULE-18 | PRC-03 D1 | Each finding classed blocking, review or informational | LBB-04 | SP-DEC-06 | Severity shown per finding | "Severity classification policy, pending DEC-006" | W; content D |
| SP-RULE-19 | PRC-04 D2 | Isolate the record or stop the batch | LBB-04, LBB-06 | SP-DEC-10 | Stopped state shows reason and scope | "Stop conditions, pending DEC-006" | W; content D |
| SP-RULE-20 | PRC-05 D2 | Field eligible for bulk fix or routed | LBB-04 | SP-DEC-13 | Bulk-fix action enabled only for eligible issues | "Eligible fields, pending DEC-019" | W; content D |
| SP-RULE-21 | DEC-015, DEP-001 | Authoritative validation and statutory rules | XC-P03 via LBB-05 | SP-DEC-06 | Findings attributed to their source | "Statutory rules, pending DEC-015" | G / D |
| SP-RULE-22 | DEC-012, DEP-002 | Required source fields and pay-code mapping rules | LBB-03 | SP-DEC-03 | Required-unmapped indicator | "Required fields and mapping rules, pending DEC-012" | G / D |
| SP-RULE-23 | DEC-013, DEP-003 | Inheritance from parent entity | LBB-03 | SP-DEC-04 | Effective value with its source | "Inheritance rules, pending DEC-013" | G / D |
| SP-RULE-24 | FS-11 | Approval waits; no default approval | LBB-09 | SP-DEC-05, SP-DEC-08, SP-DEC-14 | UI-CR-07; waiting-for-approval state | "Authority, pending DEC-007" | W |
| SP-RULE-25 | FS-14 | No decision or commit without recordable evidence | LBB-14 | All recording points | Action fails visibly if evidence cannot be recorded | Not in baseline (SAF-08, SPC-05) | P |
| SP-RULE-26 | SAF-06, TV-15 | Result stale after upstream change | LBB-04 | SP-DEC-07 | Stale indicator on results | No staleness rule (SPC-03; EXC-11 PROPOSED) | P |
| SP-RULE-27 | Q-08 | Required field confirmable as not applicable, and by whom | LBB-09 | SP-DEC-03 | No "not applicable" action until decided | "Pending Q-08" | G / D |

Precedence: approved rules prevail over AI (AIB-002, AIB-004). No precedence among BR items, or between LBB-04 rules and XC-P03 findings, is recorded (G).

### 7.2 DECISION specifications

Each SP-DEC-NN derives from SOL-007 T5-DP-NN. Authority comes from the T5-H rows; role assignments from ARC-004 are A.

| Spec | Decision point | Performer, authority | Outcomes (sourced) | Rules | AI role | Recording | Failure | UI screen | Class |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| SP-DEC-01 | PRC-01 D1 input usable | System | Continue, or EXC-01 | SP-RULE-17 | None | IC-08 | FS-06 | UI-SCR-02 | W |
| SP-DEC-02 | PRC-01 D2 continue to mapping | STK-001 (A) | To PRC-02; resume or abandon open | DEC-010 context | None | IC-09 | EXC-20; DEC-011, Q-02 | UI-SCR-02 | W; resume D |
| SP-DEC-03 | PRC-02 D1 accept, edit or reject mapping | STK-001 (T5-H-01, A) | Accepted, edited, rejected | SP-RULE-04, SP-RULE-22, SP-RULE-27 | AI-001, AI-002 advisory | IC-10, IC-15 (AIB-010) | FS-08, FS-09; EXC-02, EXC-03, EXC-05 | UI-SCR-03, UI-SCR-04 | W |
| SP-DEC-04 | PRC-02 D2 entity or jurisdiction | STK-001 performs, STK-003 accountable (T5-H-02, A) | Resolved or flagged | SP-RULE-04, SP-RULE-13, SP-RULE-23 | None (AI-005 rejected) | IC-10 | FS-07; EXC-04 | UI-SCR-05 | W |
| SP-DEC-05 | PRC-02 D3 release to validation | UNRESOLVED (T5-H-03, DEC-007) | Released or held | SP-RULE-04, SP-RULE-24 | None | IC-14 | FS-11 | UI-SCR-06 | D |
| SP-DEC-06 | PRC-03 D1 severity class | System; policy STK-003 (T5-H-04, D) | Blocking, review, informational | SP-RULE-18, SP-RULE-21 | None (AI-006 rejected) | IC-11 | FS-01, FS-10; EXC-06 to EXC-09 | UI-SCR-07 | W; content D |
| SP-DEC-07 | PRC-03 D2 dry-run gate | UNRESOLVED (T5-H-05); whether a gate exists is Q-06 | To PRC-04, wait, or PRC-05 | SP-RULE-06, SP-RULE-10 | None (AI-007 rejected) | IC-11 | FS-02; EXC-10 | UI-SCR-07 | D |
| SP-DEC-08 | PRC-04 D1 approve activation | UNRESOLVED (T5-H-06, DEC-007, Q-01) | Processing starts, or EXC-19 | SP-RULE-01, SP-RULE-03, SP-RULE-24 | None (AI-008 rejected) | IC-14 with deciding person (AIB-008) | FS-11 | UI-SCR-08 | D; no story (PCR-012) |
| SP-DEC-09 | Commit, part of PRC-04 | System (LBB-07) | Per-record outcome | Eligibility and approval rechecked before commit | None | IC-12 | FS-03, FS-04, FS-05 | UI-SCR-09 | W |
| SP-DEC-10 | PRC-04 D2 isolate or stop | System; rule owner STK-003 (A) | EXC-12 isolate, EXC-13 stop | SP-RULE-11, SP-RULE-15, SP-RULE-19 | None | IC-12, IC-08 | FS-13 | UI-SCR-09 | W; content D |
| SP-DEC-11 | PRC-04 D3 safe retry | STK-005 performs, STK-004 accountable (T5-H-07, A) | Retry, or EXC-14 | SP-RULE-08 | None | IC-12 | FS-12; DEC-017 | UI-SCR-10 | A; Q-05 |
| SP-DEC-12 | PRC-05 D1 corrective suggestion | STK-001 | Correction, or EXC-15 manual | SP-RULE-05 | AI-003 explains; AI-004 deferred | IC-13, IC-15 | DEC-020 | UI-SCR-11 | W |
| SP-DEC-13 | PRC-05 D2 bulk-fix eligibility | System; rule owner STK-003 (A) | Proceed, or EXC-17 | SP-RULE-07, SP-RULE-20 | None (AI-009 rejected) | IC-13 | DEC-019 | UI-SCR-12 | W; content D |
| SP-DEC-14 | PRC-05 D3 authorise sensitive change or bulk fix | UNRESOLVED (T5-H-08, DEC-007) | Apply (S7) or reject | SP-RULE-07, SP-RULE-09, SP-RULE-24 | None | IC-14 | FS-11; EXC-18 | UI-SCR-13 | D |
| SP-DEC-15 | PRC-06 D1 visibility of sensitive detail | System; rule owner STK-011 (T5-H-09, inferred) | Shown or withheld | SP-RULE-09, SP-RULE-12 | None | Not stated | DEC-008 | All screens | A; D |
| SP-DEC-16 | PRC-06 D2 ready to leave review | STK-001 for the batch; cohort with unresolved records UNRESOLVED (T5-H-10) | VSB-01 boundary, or back to PRC-05 | SP-RULE-02 | None | IC-12, IC-15 | EXC-21; RSK-012 | UI-SCR-14 | W; cohort D |

Every reserved decision with UNRESOLVED authority (SP-DEC-05, SP-DEC-07, SP-DEC-08, SP-DEC-14 and the cohort part of SP-DEC-16) waits, and there is no default approval (FS-11). T5-H-11 (fraud indicator, dispute, tax escalation; EXC-22, EXC-23 PROPOSED) and T5-H-12 (AI governance) have no decision point and no specification; they are carried as gaps (section 13).

### 7.3 WORKFLOW specifications

States are named only where OPS-002 or SOL-003 uses the word; the state model is G (G-16).

| Spec | Process | Steps (performer, classification) | Decision points | Exceptions | State words used in sources | Stories | Class |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| SP-WF-01 | PRC-01 Prepare and inspect an activation batch | S1 STK-001 det; S2 STK-001 review; S3 STK-001 det; S4 System det; S5 STK-001 review; S6 System det | D1 (SP-DEC-01), D2 (SP-DEC-02) | EXC-01, EXC-20 | Batch found and continued later | PA-01, PA-02 | W; context D (DEC-010, PCR-011) |
| SP-WF-02 | PRC-02 Map data and resolve activation context | S1 det; S2 AI_SUPPORTED; S3 STK-001 review; S4 det; S5 AI_SUPPORTED; S6 STK-001 review; S7 det; S8 det; S9 STK-001 review; S10 reserved | D1 to D3 (SP-DEC-03 to SP-DEC-05) | EXC-02 to EXC-05 | Mapped, unmapped, requiring review; flagged; held | PA-03 to PA-06 | W |
| SP-WF-03 | PRC-03 Validate and simulate before activation | S1 STK-001; S2 to S8 System det; S9 STK-001 det; S10 STK-001 review; S11 System, routing | D1 (SP-DEC-06), D2 (SP-DEC-07) | EXC-06 to EXC-11 | Blocking, review, informational; eligible; limitation | PA-07, PA-08 | W; gate D |
| SP-WF-04 | PRC-04 Approve and process activation with partial commit | S1 STK-001 review; S2 UNRESOLVED reserved; S3 to S6 System det; S7 STK-005 | D1 (SP-DEC-08), D2 (SP-DEC-10), D3 (SP-DEC-11); commit SP-DEC-09 | EXC-12 to EXC-14, EXC-19 | Processing; activated; failed; attention-required; stopped; interrupted; outcome unknown | PA-09 to PA-11 | W; approval D |
| SP-WF-05 | PRC-05 Remediate exceptions and revalidate corrected records | S1 STK-001 review; S2, S3 AI_SUPPORTED; S4, S5 STK-001 review; S6 UNRESOLVED reserved; S7, S8 System det | D1 to D3 (SP-DEC-12 to SP-DEC-14) | EXC-15 to EXC-18 | Corrected; awaiting revalidation | PA-12 to PA-14 | W; authority D |
| SP-WF-06 | PRC-06 Review outcomes and activation history | S1 to S3 System det; S4 STK-006 review; S5 to S7 System det; S8 STK-001 review | D1 (SP-DEC-15), D2 (SP-DEC-16) | EXC-21 | Activated, failed, attention-required; still processing; reviewed | PA-15, PA-16 | W; retention D (DEC-008); S7 conditional (DEC-023) |

Transitions sourced in OPS-002 and SOL-007 section 8: PRC-01 to PRC-02 after SP-DEC-02; PRC-02 to PRC-03 after SP-DEC-05; PRC-03 to PRC-04 for eligible records and to PRC-05 for records with issues; PRC-04 failures to PRC-05; PRC-05 S8 returns only corrected records to PRC-03 S1 (BR-005); PRC-06 exits at the VSB-01 boundary. Resume and abandon behaviour across sessions is D (DEC-011, Q-02).

## 8. COMPONENT, INTEGRATION and INFORMATION findings

### 8.1 COMPONENT specifications

Each SP-CMP-NN is LBB-NN from SOL-003. Placement options (inside XC-P01 or as a separate service) remain D (AD-01, AD-02).

| Spec | Component | Responsibility (SOL-003, abridged) | Realises decisions or rules | UI contribution | Open items |
| :-- | :-- | :-- | :-- | :-- | :-- |
| SP-CMP-01 | LBB-01 Guided activation experience | One guided path through all stages | All user-facing steps | Hosts every UI-SCR | Placement AD-01 |
| SP-CMP-02 | LBB-02 Batch intake and inspection | Accept input; separate file and record problems | SP-DEC-01 | UI-SCR-02 | Formats DEC-009 |
| SP-CMP-03 | LBB-03 Mapping and context resolution | Reconcile data to fields, pay codes, entities, jurisdictions | SP-DEC-03, SP-DEC-04 | UI-SCR-03 to UI-SCR-05 | DEC-012, DEC-013 |
| SP-CMP-04 | LBB-04 Business rule and policy evaluation | Deterministic decisions reserved for rules | SP-DEC-06, SP-DEC-10, SP-DEC-13 | Severity, eligibility | DEC-006, DEC-019 |
| SP-CMP-05 | LBB-05 Validation and simulation coordination | Authoritative findings and non-committing dry run | SP-RULE-06, SP-RULE-21 | UI-SCR-07 | I-1, I-2 interfaces G |
| SP-CMP-06 | LBB-06 Workflow and batch orchestration | Stage progression, routing, revalidation loop | SP-WF-01 to SP-WF-06 | Progress and state | G-16 |
| SP-CMP-07 | LBB-07 Activation commit coordination | Activate each eligible, approved record once | SP-DEC-09 | UI-SCR-09 | I-3, DEC-017 |
| SP-CMP-08 | LBB-08 Remediation management | Correct failing records without restarting | SP-DEC-12 to SP-DEC-14 | UI-SCR-11, UI-SCR-12 | DEC-019, DEC-020 |
| SP-CMP-09 | LBB-09 Approval and authority enforcement | Reserved decisions attributable and authorised | SP-DEC-05, SP-DEC-08, SP-DEC-14 | UI-SCR-06, UI-SCR-08, UI-SCR-13 | DEC-007 |
| SP-CMP-10 | LBB-10 Access and data protection control | Limit who sees what, and for how long | SP-DEC-15 | Masking and visibility on all screens | DEC-008, IX-02 |
| SP-CMP-11 | LBB-11 AI advisory mediation | Keep AI in bounds; keep function without AI | SP-AI-01 to SP-AI-04 | AI advisory panels | PCR-013 |
| SP-CMP-12 | LBB-12 Optional AI suggestion | Advisory suggestions where justified | SP-AI-01 to SP-AI-03 | Suggestion content | DEC-014 |
| SP-CMP-13 | LBB-13 Batch working state and information management | Hold working information before commit | All IC working copies | Saved progress | AD-02 |
| SP-CMP-14 | LBB-14 Activation history and evidence | Traceable record of changes, decisions, outcomes | SP-RULE-25 | UI-SCR-15 | DEC-008, IX-03 |
| SP-CMP-15 | LBB-15 Outcome reporting and measurement | Results and measures | SP-KPI | Outcome reporting, conditional | DEC-023, OOS-018 |
| SP-CMP-16 | LBB-16 Integration coordination | Mediate every external exchange | SP-INT-01 to SP-INT-12 | Result states from integrations | Interfaces G |

### 8.2 INTEGRATION specifications

A logical relationship records a need, not a deployed interface (SOL-004 section 3.3). No counterpart has a verified interface, owner or endpoint. XC-P02 and XC-P03 are not redesigned (OOS-002), and XC-P06 is not replaced (OOS-003).

| Spec | Relationship | Pattern (SOL-004 section 7) | Internal end | Result states usable by UI (sourced) | Failure behaviour | Interface status |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| SP-INT-01 | I-1 Statutory and configuration validation | Request and result | LBB-05 | Finding, or limitation (never a pass) | FS-01, EXC-09; re-run Q-03 | G |
| SP-INT-02 | I-2 Non-committing dry run | Request and result, non-committing | LBB-05 | Result with stated limitations | FS-02, EXC-10; proceed D (DEC-016, Q-06) | G (ASM-006) |
| SP-INT-03 | I-3 Per-record activation commit | Commit and outcome, per record | LBB-07 | Activated, failed, unknown | FS-03, FS-04, FS-05; retry DEC-017; owner Q-05; safe repeat G-01 | G; D (AD-01, AD-02) |
| SP-INT-04 | I-4 Source data intake | Inbound intake | User step | Readable or file-level reason | FS-06 | Mechanism G; D (DEC-009, DEC-003) |
| SP-INT-05 | I-5 Pay-code catalogue | Read of reference data | LBB-03 | Available, or unavailable leaving mappings unresolved | FS-07 | G (G-11) |
| SP-INT-06 | I-6 Entity hierarchy | Read of reference data | LBB-03 | Available, or unavailable leaving assignments unresolved | FS-07 | G (G-11, DEC-013) |
| SP-INT-07 | I-7 Verification or statutory-data providers | Request and result | LBB-05 | Not specified | Not specified | G; D (DEC-004); existence G-12 |
| SP-INT-08 | I-8 Hand-off to first live payroll | Boundary hand-off | XC-P01 | None; VSB-01 boundary | Not designed | Only if DEC-021 brings it in scope |
| SP-INT-09 | I-9 Outcome measurement | Measurement intake | G | None | Not specified | D (DEC-023) |
| SP-INT-10 | IX-01 Approval authority | Authority check and decision capture | LBB-09 | Authorised, not authorised, waiting | FS-11, no default | D (DEC-007) |
| SP-INT-11 | IX-02 Identity provider | Identity assertion | User sign-in | Signed in, denied | Not specified | G (G-13) |
| SP-INT-12 | IX-03 Record-keeping or audit facility | Evidence recording | LBB-14 | Recorded, not recorded | FS-14 (P) | D (DEC-008); G-09 |

No retries, timeouts, rollback, compensation, idempotency mechanism, recovery objectives, availability or service levels are specified, because none is evidenced. IAF-01 to IAF-10 and SAF-12 (unmodelled routes, including user notification) remain open.

### 8.3 INFORMATION specifications

Each SP-INF-NN is IC-NN, with the name exactly as SOL-005 section 3. Data elements, format, volume, owner, system of record, retention period and residency are G for all sixteen (DEC-009, DEC-012, G-04, AD-02, DEC-008, DEC-001).

| Spec | Concept | Origin | Candidate sensitivity (unvalidated) | Produced by | Shown on | Open items |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| SP-INF-01 | IC-01 Employee identity data | XC-P05 | High | Source input | UI-SCR-03, UI-SCR-11 (masked) | CON-004, STK-011 |
| SP-INF-02 | IC-02 Compensation data | XC-P05 | High | Source input | UI-SCR-07, UI-SCR-11 (masked) | CON-004 |
| SP-INF-03 | IC-03 Tax withholding data | XC-P05 | High | Source input | UI-SCR-05, UI-SCR-07 (masked) | CON-005 |
| SP-INF-04 | IC-04 Banking data | XC-P05 | High | Source input | UI-SCR-07, UI-SCR-11 (masked, never full values per PRC-03 S6) | AIB-006 |
| SP-INF-05 | IC-05 Benefit data | XC-P05 | High | Source input | UI-SCR-07, UI-SCR-11 (masked) | CON-004 |
| SP-INF-06 | IC-06 Pay-code reference and client pay codes | XC-P07 and XC-P05 | To be classified | I-5, I-4 | UI-SCR-04 | DGF-05 route status |
| SP-INF-07 | IC-07 Organisational entity data and hierarchy | XC-P08 and XC-P05 | To be classified | I-6, I-4 | UI-SCR-05 | DEC-013 |
| SP-INF-08 | IC-08 Batch and lifecycle status | Solution | To be classified | LBB-06 | UI-SCR-02, UI-SCR-09, UI-SCR-14 | States G-16 |
| SP-INF-09 | IC-09 Activation context | Solution, from STK-001 | To be classified | UI-SCR-01 | UI-SCR-01 | Content D (DEC-010); no story (PCR-011) |
| SP-INF-10 | IC-10 Mappings and review decisions, entity and jurisdiction assignments | Solution | To be classified | LBB-03, STK-001 | UI-SCR-03 to UI-SCR-06 | Effective value and source |
| SP-INF-11 | IC-11 Validation findings with severity, and dry-run results with stated limitations | Solution, with XC-P03 | Inherits record sensitivity | LBB-05, LBB-04 | UI-SCR-07, UI-SCR-11 | DEP-001, DEP-004 |
| SP-INF-12 | IC-12 Per-record activation outcome | Solution, with XC-P01 | To be classified | LBB-07 | UI-SCR-09, UI-SCR-14 | IAF-03 |
| SP-INF-13 | IC-13 Remediation items and corrections, including bulk-fix previews | Solution | Inherits field sensitivity | LBB-08 | UI-SCR-11, UI-SCR-12 | DEP-009 |
| SP-INF-14 | IC-14 Approvals and authorizations, with the deciding person | Solution | To be classified | LBB-09 | UI-SCR-06, UI-SCR-08, UI-SCR-13, UI-SCR-15 | PCR-010; DEC-007 |
| SP-INF-15 | IC-15 Activation history, including AI suggestions and the human decision on each | Solution | Highest referenced | LBB-14 | UI-SCR-15 | DEC-008; not immutable (OOS-016) |
| SP-INF-16 | IC-16 Outcome measures | Solution, with I-9 sources | To be classified | LBB-15 | Outcome reporting, conditional | DEC-023, DEC-005 |

Unnamed concepts used by flows in SOL-005 (for example the eligible profile, the activated cohort and the decision request) have no INFORMATION specification (G).

## 9. AI_CAPABILITY and KPI findings

### 9.1 AI_CAPABILITY specifications

AI is reached only through LBB-11, which masks inputs, marks outputs as suggestions, records them and switches to the manual path (SOL-007 section 7). Confidence is not proof of correctness.

| Spec | Use case | Status | Purpose and output | Inputs and trust | Prohibited | Human oversight | Manual path | Masking | Uncertainty | Recording | Evaluation |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| SP-AI-01 | AI-001 Source-to-payroll field mapping suggestions | CANDIDATE | Advisory target-field suggestion per source column | Column names, masked samples (untrusted, SG-08); prior mappings only if DEC-008 permits | Accepting, releasing or validating a mapping | STK-001 decides every suggestion (SP-DEC-03) | AIB-012, FS-08 | AIB-006, pending PCR-013 | AIB-003, FS-09; never auto-accepted | AIB-010 to IC-15 | D (DEC-014) |
| SP-AI-02 | AI-002 Custom pay-code mapping suggestions | CANDIDATE | Advisory pay-code match | Client pay codes (I-4), catalogue (I-5, A) | Treating a code as resolved | STK-001; unmatched codes surfaced, not guessed | AIB-012, FS-08 | Not listed for AI-002 in BIZ-007 (T5-CF-08); PCR-013 | FS-09 | AIB-010 | D (DEC-014) |
| SP-AI-03 | AI-003 Plain-language explanation of validation messages | CANDIDATE | Explanation of an existing finding | Finding, rule ID, field, masked | Contradicting or replacing the finding | STK-001 decides any correction | Finding readable without AI | PCR-013 | Shown with the authoritative result (UI-CR-02) | AIB-010 | No criteria; DEC-014 scope gap (T5-CF-07); no story (SAF-04) |
| SP-AI-04 | AI-004 Drafting corrective suggestions for exceptions | DEFERRED | None in this version | n/a | All behaviour until DEC-019 and DEC-020 decide | Explicit approval under DEC-007 if ever enabled | Manual correction | n/a | n/a | n/a | Not specified |
| SP-AI-05 | AI-005 Determine entity or jurisdiction | REJECTED | Prohibition | n/a | AI must not determine entity or jurisdiction | STK-001, STK-003 | n/a | n/a | n/a | n/a | Test: no AI output on UI-SCR-05 |
| SP-AI-06 | AI-006 Decide validity or blocking | REJECTED | Prohibition | n/a | AI must not decide validity or severity | Rules and statutory engines | n/a | n/a | n/a | n/a | Test: severity source is always LBB-04 or XC-P03 |
| SP-AI-07 | AI-007 Simulate or calculate payroll | REJECTED | Prohibition | n/a | AI must not simulate or calculate (AIB-011) | XC-P03 | n/a | n/a | n/a | n/a | Test: dry-run results come only from I-2 |
| SP-AI-08 | AI-008 Approve or activate | REJECTED | Prohibition | n/a | AI must not approve, activate or commit (AIB-007) | Reserved human decision | n/a | n/a | n/a | n/a | Test: no approve or activate action is bound to AI (UI-CR-07) |
| SP-AI-09 | AI-009 Apply bulk fixes autonomously | REJECTED | Prohibition | n/a | AI must not apply bulk fixes | SP-DEC-14 | n/a | n/a | n/a | n/a | Test: bulk fix applies only after UI-ACT-15 |

AIB-007 ("AI cannot approve, activate or commit") is narrower than SOL-003's structural rule of no AI write path to any system of record (DFF-07, T5-CF-09). Both are kept. AI governance owner and framework are G (OQ-011, G-15, T5-H-12); model location is G (IAF-06).

### 9.2 KPI specifications

All KPIs are DRAFT with baseline_status PENDING and target_status PENDING (BIZ-004). Formulas, numerators, denominators, refresh frequency and owners are not specified here because the sources used for this task do not supply them; a reviewer should confirm against BIZ-004 whether any formula fields exist. Delivery as in-product measurement depends on DEC-023 and OOS-018; baselines on DEC-005.

| Spec | KPI | Name (BIZ-004) | Analytics question (SOL-007) | Target status |
| :-- | :-- | :-- | :-- | :-- |
| SP-KPI-01 | KPI-001 | End-to-end activation cycle time reduction | T5-AN-01 | Programme target: 65% faster (not approved) |
| SP-KPI-02 | KPI-002 | Implementation support touchpoints per 1,000 employee activations | T5-AN-02 | Programme target: 75% fewer (not approved) |
| SP-KPI-03 | KPI-003 | First-time-right payroll run rate for newly activated cohorts | T5-AN-03 | Programme target: 99.8% (not approved) |
| SP-KPI-04 | KPI-004 | Batch setup completion time | T5-AN-01 | NONE_ESTABLISHED |
| SP-KPI-05 | KPI-005 | Setup-related support touchpoints | T5-AN-02 | NONE_ESTABLISHED |
| SP-KPI-06 | KPI-006 | Manual reconciliation effort | T5-AN-05 | NONE_ESTABLISHED |
| SP-KPI-07 | KPI-007 | Mapping correction rate | T5-AN-05, T5-AN-13 | NONE_ESTABLISHED |
| SP-KPI-08 | KPI-008 | Unresolved entity and jurisdiction assignments | T5-AN-05 | NONE_ESTABLISHED |
| SP-KPI-09 | KPI-009 | Issues detected before activation | T5-AN-04 | NONE_ESTABLISHED |
| SP-KPI-10 | KPI-010 | Issues first found in the first live payroll | T5-AN-03, T5-AN-04 | NONE_ESTABLISHED |
| SP-KPI-11 | KPI-011 | Validation and simulation completion time | T5-AN-01 | NONE_ESTABLISHED |
| SP-KPI-12 | KPI-012 | Batch restart frequency | T5-AN-06 | NONE_ESTABLISHED |
| SP-KPI-13 | KPI-013 | Records activated without a full-batch restart | T5-AN-06 | NONE_ESTABLISHED |
| SP-KPI-14 | KPI-014 | Duplicate activation effect incidents | T5-AN-07 | NONE_ESTABLISHED |
| SP-KPI-15 | KPI-015 | Exception resolution time | T5-AN-08 | NONE_ESTABLISHED |
| SP-KPI-16 | KPI-016 | Remediation completion rate | T5-AN-08 | NONE_ESTABLISHED |
| SP-KPI-17 | KPI-017 | Error-correction support touchpoints | T5-AN-02 | NONE_ESTABLISHED |
| SP-KPI-18 | KPI-018 | Time to understand batch outcomes | T5-AN-09 | NONE_ESTABLISHED; method G |
| SP-KPI-19 | KPI-019 | Support requests for activation status | T5-AN-02 | NONE_ESTABLISHED |
| SP-KPI-20 | KPI-020 | Completeness of the agreed activation history | T5-AN-10 | NONE_ESTABLISHED; events D (DEC-008) |
| SP-KPI-21 | KPI-021 | Activations committed without passing required checks | T5-AN-11 | Scope CANDIDATE; a complete audit record is not established while recording paths are unresolved |
| SP-KPI-22 | KPI-022 | Activation to first live payroll elapsed time | T5-AN-01 | NONE_ESTABLISHED; depends on DEC-021 |

No measure confers authority over a decision; analytics inform and never gate (SOL-007 section 8). Data-source assumptions (ASM-011, UNVALIDATED) do not prove data availability. No AI-specific quality measure exists (T5-AN-13, G).

## 10. UISpec contract and illustrative model

### 10.1 Conceptual model (P)

A journey contains screens. A screen realises one or more workflow steps and shows information concepts through fields, offers actions bound to decisions, enters states, emits messages and is restricted by permissions. Every element carries contributing_specifications that reference the eight types. AI advisory panels are components whose content comes only from an SP-AI specification and whose actions are only human actions.

### 10.2 Property dictionary (P)

| Element | Properties | Notes |
| :-- | :-- | :-- |
| Screen | id, name, purpose, workflow_steps, roles, states, contributing_specifications | Stable UI-SCR id |
| Field | id, label_key, concept (IC), type, requiredness, constraints, sensitivity, validation_reference | type and constraints UNKNOWN until DEC-009 and DEC-012 |
| Action | id, triggering_role, preconditions, effect, confirmation, failure_behaviour, denied_behaviour, decision (SP-DEC) | No action has AI as triggering role |
| State | id, name, source_word, workflow_mapping | Maps to source words; model G-16 |
| Message | id, severity, coordinates (batch, record, field), text_reference, recovery_guidance | Text not authored; no legal or policy wording |
| Permission | role, action, resource, denied_behaviour | Only STK roles and T5-H authority |
| AI panel | id, ai_spec, marking, uncertainty, accept, edit, reject, manual_path | Never pre-accepted |
| Feedback | id, trigger, recorded_to | Recorded to IC-15 (AIB-010) |

### 10.3 Journey and screen inventory

The journey follows PRC-01 to PRC-06. Entry is a batch start by STK-001; exit is the VSB-01 boundary after SP-DEC-16. Permitted navigation: forward by the transitions in section 7.3; back to remediation from outcomes; resume of a saved batch is D (DEC-011, Q-02).

The contributing specifications column below is a summary. The composition matrix in section 10.3.1 is authoritative.

| Screen | Purpose | Steps | Roles | Contributing specifications (summary) | Stories | Class |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| UI-SCR-01 Batch start and context | Start a batch and capture context | PRC-01 S1, S2 | STK-001 | SP-WF-01, SP-CMP-01, SP-INF-08, SP-INF-09 | PA-01; S2 has no story (PCR-011) | W; context D (DEC-010) |
| UI-SCR-02 Input and inspection | Provide input, read inspection, continue | PRC-01 S3 to S6 | STK-001; STK-002 consulted | SP-WF-01, SP-DEC-01, SP-DEC-02, SP-RULE-17, SP-CMP-02, SP-INT-04, SP-INF-08, SP-KPI-04 | PA-02 | W |
| UI-SCR-03 Field mapping review | Review, accept, edit or reject field mappings | PRC-02 S1 to S3 | STK-001 | SP-WF-02, SP-DEC-03, SP-RULE-04, SP-RULE-22, SP-RULE-27, SP-CMP-03, SP-CMP-11, SP-INT-04, SP-INF-10, SP-AI-01, SP-KPI-06, SP-KPI-07 | PA-03, PA-06 | W; illustrated in 10.10 |
| UI-SCR-04 Pay-code mapping review | Review and resolve pay-code mappings | PRC-02 S4 to S6 | STK-001 | SP-WF-02, SP-DEC-03, SP-RULE-04, SP-CMP-03, SP-INT-05, SP-INF-06, SP-AI-02, SP-KPI-07 | PA-04, PA-06 | W |
| UI-SCR-05 Entity and jurisdiction review | Review assignments with effective value and source | PRC-02 S7 to S9 | STK-001; STK-003 accountable (A) | SP-WF-02, SP-DEC-04, SP-RULE-13, SP-RULE-23, SP-INT-06, SP-INF-07, SP-INF-10, SP-AI-05 (prohibition), SP-KPI-08 | PA-05 | W |
| UI-SCR-06 Release to validation | Confirm reviewed mappings and assignments | PRC-02 S10 | UNRESOLVED (DEC-007) | SP-WF-02, SP-DEC-05, SP-RULE-24, SP-CMP-09, SP-INT-10, SP-INF-14 | None specific (T5-CF-04) | D |
| UI-SCR-07 Validation and dry-run results | Run validation and dry run; review findings and limitations | PRC-03 S1, S8 to S11 | STK-001 | SP-WF-03, SP-DEC-06, SP-DEC-07, SP-RULE-06, SP-RULE-10, SP-RULE-18, SP-RULE-21, SP-RULE-26, SP-CMP-05, SP-INT-01, SP-INT-02, SP-INF-11, SP-AI-06, SP-AI-07 (prohibitions), SP-KPI-09, SP-KPI-11 | PA-07, PA-08 | W; gate D |
| UI-SCR-08 Activation request and approval | Request activation; approver decides | PRC-04 S1, S2 | STK-001 requests; approver UNRESOLVED | SP-WF-04, SP-DEC-08, SP-RULE-01, SP-RULE-24, SP-CMP-09, SP-INT-10, SP-INF-14, SP-AI-08 (prohibition) | None (PCR-012) | D |
| UI-SCR-09 Batch progress | Show asynchronous progress and per-record outcomes | PRC-04 S3 to S6 | STK-001 | SP-WF-04, SP-DEC-09, SP-DEC-10, SP-RULE-02, SP-RULE-11, SP-RULE-19, SP-CMP-06, SP-CMP-07, SP-INT-03, SP-INF-08, SP-INF-12, SP-KPI-12, SP-KPI-13 | PA-09, PA-10 | W |
| UI-SCR-10 Recovery | Check safe retry and recover interrupted processing | PRC-04 S7 | STK-005; STK-004 accountable (A) | SP-WF-04, SP-DEC-11, SP-RULE-08, SP-CMP-07, SP-INT-03, SP-INF-12, SP-KPI-14 | PA-11 | A; Q-05 |
| UI-SCR-11 Record exception and correction | Read record and field reason; correct; resubmit | PRC-05 S1 to S4, S8 | STK-001 | SP-WF-05, SP-DEC-12, SP-RULE-05, SP-CMP-08, SP-CMP-11, SP-INF-11, SP-INF-13, SP-AI-03, SP-AI-04 (deferred), SP-KPI-15 | PA-12, PA-13 | W |
| UI-SCR-12 Bulk-fix preview | Prepare a bulk fix and preview affected records and fields | PRC-05 S5, S7 | STK-001 | SP-WF-05, SP-DEC-13, SP-RULE-07, SP-RULE-20, SP-CMP-08, SP-INF-13, SP-AI-09 (prohibition), SP-KPI-16 | PA-14 | W; eligible fields D |
| UI-SCR-13 Change authorisation | Authorise a sensitive change or bulk fix | PRC-05 S6 | UNRESOLVED (DEC-007) | SP-WF-05, SP-DEC-14, SP-RULE-07, SP-RULE-09, SP-RULE-24, SP-CMP-09, SP-INT-10, SP-INF-14 | PA-14 partly | D |
| UI-SCR-14 Batch outcome summary | Summarise activated, failed and attention-required records; mark reviewed | PRC-06 S1, S2, S8 | STK-001 | SP-WF-06, SP-DEC-16, SP-RULE-02, SP-INF-08, SP-INF-12, SP-KPI-18, SP-KPI-19 | PA-15 | W; cohort D |
| UI-SCR-15 Activation history review | Review changes and decisions | PRC-06 S3 to S5 | STK-006 | SP-WF-06, SP-DEC-15, SP-RULE-09, SP-CMP-14, SP-INT-12, SP-INF-14, SP-INF-15, SP-KPI-20 | PA-16 | W; events D (DEC-008) |

#### 10.3.1 Composition matrix: screens against the eight specification types

Every cell states either the contributing specifications or "n/a" with a reason. An empty cell is invalid (V-09). LBB-01 (SP-CMP-01) hosts every screen.

| Screen | RULE | DECISION | WORKFLOW | COMPONENT | INTEGRATION | INFORMATION | AI_CAPABILITY | KPI |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| UI-SCR-01 | n/a: context rules not defined (DEC-010) | n/a: no decision point at S1, S2 | SP-WF-01 | SP-CMP-01, SP-CMP-13 | SP-INT-11 (sign-in) | SP-INF-08, SP-INF-09 | n/a: no AI use at JS-01, JS-02 | SP-KPI-04 |
| UI-SCR-02 | SP-RULE-17 | SP-DEC-01, SP-DEC-02 | SP-WF-01 | SP-CMP-01, SP-CMP-02 | SP-INT-04 | SP-INF-08 | n/a: no AI use at intake | SP-KPI-04, SP-KPI-05 |
| UI-SCR-03 | SP-RULE-04, SP-RULE-22, SP-RULE-27 | SP-DEC-03 | SP-WF-02 | SP-CMP-01, SP-CMP-03, SP-CMP-11, SP-CMP-12 | SP-INT-04 | SP-INF-01, SP-INF-10 | SP-AI-01 (advisory) | SP-KPI-06, SP-KPI-07 |
| UI-SCR-04 | SP-RULE-04, SP-RULE-22 | SP-DEC-03 | SP-WF-02 | SP-CMP-01, SP-CMP-03, SP-CMP-11, SP-CMP-12 | SP-INT-04, SP-INT-05 | SP-INF-06, SP-INF-10 | SP-AI-02 (advisory) | SP-KPI-07 |
| UI-SCR-05 | SP-RULE-04, SP-RULE-13, SP-RULE-23 | SP-DEC-04 | SP-WF-02 | SP-CMP-01, SP-CMP-03 | SP-INT-06 | SP-INF-03, SP-INF-07, SP-INF-10 | SP-AI-05 (prohibition) | SP-KPI-08 |
| UI-SCR-06 | SP-RULE-04, SP-RULE-24 | SP-DEC-05 | SP-WF-02 | SP-CMP-01, SP-CMP-09 | SP-INT-10 | SP-INF-10, SP-INF-14 | n/a: no AI use at release (AIB-007) | n/a: no measure defined for release |
| UI-SCR-07 | SP-RULE-06, SP-RULE-10, SP-RULE-18, SP-RULE-21, SP-RULE-26 | SP-DEC-06, SP-DEC-07 | SP-WF-03 | SP-CMP-01, SP-CMP-04, SP-CMP-05 | SP-INT-01, SP-INT-02 | SP-INF-11 | SP-AI-06, SP-AI-07 (prohibitions) | SP-KPI-09, SP-KPI-10, SP-KPI-11 |
| UI-SCR-08 | SP-RULE-01, SP-RULE-03, SP-RULE-24 | SP-DEC-08 | SP-WF-04 | SP-CMP-01, SP-CMP-09 | SP-INT-10 | SP-INF-14 | SP-AI-08 (prohibition) | SP-KPI-21 |
| UI-SCR-09 | SP-RULE-02, SP-RULE-11, SP-RULE-19 | SP-DEC-09, SP-DEC-10 | SP-WF-04 | SP-CMP-01, SP-CMP-06, SP-CMP-07 | SP-INT-03 | SP-INF-08, SP-INF-12 | n/a: no AI use in processing | SP-KPI-12, SP-KPI-13 |
| UI-SCR-10 | SP-RULE-08 | SP-DEC-11 | SP-WF-04 | SP-CMP-01, SP-CMP-07 | SP-INT-03 | SP-INF-12 | n/a: no AI use in recovery | SP-KPI-14 |
| UI-SCR-11 | SP-RULE-05 | SP-DEC-12 | SP-WF-05 | SP-CMP-01, SP-CMP-08, SP-CMP-11, SP-CMP-12 | n/a: no external exchange; revalidation runs on UI-SCR-07 | SP-INF-11, SP-INF-13 | SP-AI-03 (advisory), SP-AI-04 (deferred) | SP-KPI-15 |
| UI-SCR-12 | SP-RULE-07, SP-RULE-20 | SP-DEC-13 | SP-WF-05 | SP-CMP-01, SP-CMP-08 | n/a: preview is internal | SP-INF-13 | SP-AI-09 (prohibition) | SP-KPI-16 |
| UI-SCR-13 | SP-RULE-07, SP-RULE-09, SP-RULE-24 | SP-DEC-14 | SP-WF-05 | SP-CMP-01, SP-CMP-09 | SP-INT-10 | SP-INF-13, SP-INF-14 | n/a: no AI use in authorisation (AIB-007) | n/a: no measure defined for authorisation |
| UI-SCR-14 | SP-RULE-02 | SP-DEC-16 | SP-WF-06 | SP-CMP-01, SP-CMP-06 | n/a: I-8 hand-off not designed (DEC-021) | SP-INF-08, SP-INF-12 | n/a: no AI use in outcome review | SP-KPI-18, SP-KPI-19 |
| UI-SCR-15 | SP-RULE-09, SP-RULE-12 | SP-DEC-15 | SP-WF-06 | SP-CMP-01, SP-CMP-10, SP-CMP-14 | SP-INT-12 | SP-INF-14, SP-INF-15 | n/a: AI suggestions appear only as recorded history (IC-15) | SP-KPI-20 |

Result: all eight types contribute directly or are explicitly not applicable on every screen. RULE, DECISION, WORKFLOW, COMPONENT and INFORMATION contribute to every screen except where stated. AI_CAPABILITY contributes advisory behaviour to three screens (UI-SCR-03, UI-SCR-04, UI-SCR-11) and prohibitions to four (UI-SCR-05, UI-SCR-07, UI-SCR-08, UI-SCR-12). COMPONENT, INTEGRATION and KPI contribute indirectly: they name the responsible block, the result states of an external dependency, and the measures a screen informs without gating.

PRC-06 S6 (retention) has no screen; it is system behaviour, D (DEC-008). PRC-06 S7 (report against target metrics) has no screen because in-product measurement is conditional on DEC-023 and OOS-018 excludes a general reporting product (T5-CF-11).

### 10.4 Actions

| Action | Screen | Triggering role | Preconditions | Effect | Confirmation | Failure, denied behaviour | Decision |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| UI-ACT-01 Start batch | UI-SCR-01 | STK-001 | None | Batch identity created (IC-08) | None | Denied if not signed in (IX-02) | n/a |
| UI-ACT-02 Provide input | UI-SCR-02 | STK-001 | Batch exists | Inspection runs | None | File-level reason (UI-MSG-01) | SP-DEC-01 |
| UI-ACT-03 Continue to mapping | UI-SCR-02 | STK-001 | Input readable | To PRC-02 | None | Disabled while file problems remain | SP-DEC-02 |
| UI-ACT-04 Accept suggestion | UI-SCR-03, 04 | STK-001 | Suggestion shown and reviewed | Mapping set; decision recorded (IC-15) | None | Not available to AI | SP-DEC-03 |
| UI-ACT-05 Edit mapping | UI-SCR-03, 04 | STK-001 | None | Mapping changed; recorded | None | Recording failure blocks (SP-RULE-25, P) | SP-DEC-03 |
| UI-ACT-06 Reject suggestion | UI-SCR-03, 04 | STK-001 | Suggestion shown | Suggestion discarded; recorded | None | n/a | SP-DEC-03 |
| UI-ACT-07 Resolve assignment | UI-SCR-05 | STK-001 | Record flagged | Assignment set with source | None | Unavailable hierarchy leaves record flagged (FS-07) | SP-DEC-04 |
| UI-ACT-08 Release to validation | UI-SCR-06 | UNRESOLVED | No requiring-review items (BR-004) | To PRC-03 | Required; form D | Waits; no default (FS-11) | SP-DEC-05 |
| UI-ACT-09 Run validation | UI-SCR-07 | STK-001 | Released | Findings produced | None | Unavailable engine gives limitation, never pass (FS-01) | SP-DEC-06 |
| UI-ACT-10 Run dry run | UI-SCR-07 | STK-001 | Validation run | Non-committing result | None | Limitations shown (FS-02) | SP-DEC-07 |
| UI-ACT-11 Request activation | UI-SCR-08 | STK-001 | Eligible records exist; gate per Q-06 | Approval requested | Required | Blocked records not selectable (SP-RULE-01) | SP-DEC-08 |
| UI-ACT-12 Approve activation | UI-SCR-08 | UNRESOLVED | Request exists | Processing starts; IC-14 with deciding person | Required | Waits; no default (FS-11); never AI | SP-DEC-08 |
| UI-ACT-13 Retry safely | UI-SCR-10 | STK-005 | Safe-retry check passed | Resume without duplicates | Required | Disabled while outcome unknown (FS-04) | SP-DEC-11 |
| UI-ACT-14 Correct record | UI-SCR-11 | STK-001 | Record failed or attention-required | Correction saved (IC-13) | None | Sensitive change routes to UI-SCR-13 | SP-DEC-12 |
| UI-ACT-15 Prepare bulk fix | UI-SCR-12 | STK-001 | Issue eligible (SP-RULE-20) | Preview of records and fields | Required after preview | Ineligible routes to EXC-17 | SP-DEC-13 |
| UI-ACT-16 Authorise change | UI-SCR-13 | UNRESOLVED | Preview or change exists | Apply (PRC-05 S7) | Required | Waits; no default (FS-11) | SP-DEC-14 |
| UI-ACT-17 Resubmit corrected records | UI-SCR-11 | STK-001 (S8 classification includes HUMAN_REVIEW) | Corrections applied | Only corrected records to PRC-03 S1 | None | Other records not reprocessed (BR-005) | SP-DEC-14 |
| UI-ACT-18 Mark batch reviewed | UI-SCR-14 | STK-001 | Outcomes shown | Batch reviewed; VSB-01 | Required | Cohort with unresolved records D (DEC-021, Q-04) | SP-DEC-16 |
| UI-ACT-19 Use manual path | UI-SCR-03, 04, 11 | STK-001 | Always available | Continue without AI | None | Never blocked by AI state (FS-08) | SP-RULE-14 |

### 10.5 States

| State | Source word | Applies to | Mapping |
| :-- | :-- | :-- | :-- |
| UI-ST-01 Loading | P | All screens | Technical state, no workflow meaning |
| UI-ST-02 Empty | P | Lists | Technical state |
| UI-ST-03 Error | P | All screens | Screen-level failure, distinct from record findings |
| UI-ST-04 Read-only | P | UI-SCR-14, UI-SCR-15; denied actions | Permission outcome |
| UI-ST-05 Mapped, unmapped, requiring review | OPS-002 PRC-02 S1 | Mappings | W |
| UI-ST-06 Flagged | PA-05 | Assignments | W |
| UI-ST-07 Held | SOL-007 T5-DP-05; FS-10 | Batch at release; records | W |
| UI-ST-08 Waiting for approval | FS-11 | Reserved decisions | W |
| UI-ST-09 Processing | OPS-002 PRC-04 S3 | Batch | W |
| UI-ST-10 Activated, failed, attention-required | OPS-002 PRC-06 S1 | Records, batch | W |
| UI-ST-11 Stopped | OPS-002 PRC-04 S5; FS-13 | Batch | W |
| UI-ST-12 Interrupted | FS-12 | Batch | W |
| UI-ST-13 Outcome unknown | FS-04 | Records | W; never shown as success or failure |
| UI-ST-14 Stale | SP-RULE-26 | Results | P |
| UI-ST-15 Reviewed | OPS-002 PRC-06 S8 | Batch | W |

These words do not form an approved state model (G-16). Transitions between them are not specified beyond section 7.3.

### 10.6 Messages

Message text is not authored here; each message has a stable ID, severity and coordinates, and text is a reference to be written and approved later.

| Message | Severity | Coordinates | Source | Recovery guidance |
| :-- | :-- | :-- | :-- | :-- |
| UI-MSG-01 File-level input problem | Error | Batch | EXC-01, FS-06 | Provide new input |
| UI-MSG-02 Mapping requires review | Warning | Record, field | BR-004 | Review mapping |
| UI-MSG-03 Required field unmapped | Error | Field | PA-03 | Map the field |
| UI-MSG-04 Finding (blocking, review, informational) | Per SP-DEC-06 | Record, field | IC-11 | Per finding |
| UI-MSG-05 Rule not evaluated (limitation) | Warning | Record | FS-01, FS-10 | Re-run when available (Q-03) |
| UI-MSG-06 Dry-run limitation | Warning | Batch or record | FS-02, DEC-016 | Per policy (Q-06) |
| UI-MSG-07 Waiting for authorised decision | Information | Batch or record | FS-11 | None until authority defined |
| UI-MSG-08 Record isolated at commit | Error | Record | FS-05, EXC-12 | Remediate |
| UI-MSG-09 Batch stopped | Error | Batch | FS-13 | Reason and scope shown |
| UI-MSG-10 Outcome unknown | Warning | Record | FS-04, EXC-14 | Safe-retry check by STK-005 |
| UI-MSG-11 AI unavailable | Information | Screen | FS-08 | Manual path |
| UI-MSG-12 AI suggestion uncertain | Warning | Field | FS-09 | Manual review required |
| UI-MSG-13 Evidence could not be recorded | Error | Action | SP-RULE-25 (P) | Retry later |
| UI-MSG-14 Activation completed | Success | Record | IC-12 | None |

### 10.7 Permissions

Only BIZ-003 roles and T5-H authority are used. No role is invented for approval.

| Role | May act | May not act | Denied behaviour |
| :-- | :-- | :-- | :-- |
| STK-001 Client payroll administrator | UI-ACT-01 to UI-ACT-07, 09 to 11, 14, 15, 17 to 19 | Approve (unless DEC-007 assigns it) | Action not offered; reason shown |
| STK-005 Payroll operations user | UI-ACT-13 | Other decisions unless assigned | Not offered |
| STK-006 Authorized payroll or compliance reviewer | View UI-SCR-15 | Not specified | Read-only |
| Approver for SP-DEC-05, 08, 14 | UI-ACT-08, 12, 16 | n/a | UNRESOLVED (DEC-007); until defined the action waits (FS-11) |
| AI (LBB-12) | None | Every action | No AI-bound action exists |

Visibility of sensitive detail on every screen follows BR-009, with rules pending DEC-008 and owner STK-011 inferred (A).

### 10.8 Contract rules for every screen

| Rule | Statement | Source |
| :-- | :-- | :-- |
| UI-CR-01 | AI suggestions are visibly marked as suggestions, show uncertainty and are never pre-accepted | AIB-003, FS-09, PA-06 |
| UI-CR-02 | An AI explanation is always shown with the authoritative validation result | SOL-007 T5-AI-03 |
| UI-CR-03 | Every AI-assisted interaction has a manual path that works without AI | AIB-012, FS-08, CON-006 |
| UI-CR-04 | A record-level failure never hides the status of other records | BR-002 |
| UI-CR-05 | Only corrected records are resubmitted for revalidation | BR-005 |
| UI-CR-06 | A bulk fix shows affected records and fields before it is applied | BR-007 |
| UI-CR-07 | No screen offers an approve or activate action to AI, or a default approval | AIB-007, FS-11 |
| UI-CR-08 | Dry-run limitations are shown | epic-03, DEC-016 |
| UI-CR-09 | Sensitive detail is shown only to authorised roles, masked otherwise | BR-009, CON-004 |
| UI-CR-10 | An unknown commit outcome is shown as unknown | FS-04 |
| UI-CR-11 | Every acceptance, edit or rejection of an AI suggestion is recorded (feedback) | AIB-010 |

### 10.9 Elements dependent on open decisions

| Element | Depends on |
| :-- | :-- |
| UI-ACT-11 gating and UI-SCR-07 exit | Dry-run gate, Q-06, DEC-016 |
| UI-ACT-17 and whether the dry run repeats | Q-07, PCR-014 |
| Resume or abandon a saved batch | DEC-011, Q-02 |
| Controls during processing on UI-SCR-09 | DEC-018 |
| Errors without a safe recommendation on UI-SCR-11 | DEC-020 |
| UI-ACT-08, 12, 16 role | DEC-007, Q-01 |
| Masking rules on all screens | DEC-008, PCR-013 |
| UI-SCR-01 fields | DEC-010, PCR-011 |
| All field types and constraints | DEC-009, DEC-012 |
| Accessibility and responsive behaviour | No source (G); decision needed (SP-D-02) |

Accessibility, keyboard, focus, contrast, responsive and localisation requirements are G. No targets are set.

### 10.10 Illustrative screen: UI-SCR-03 Field mapping review (illustrative)

This example is illustrative. Field names and values are placeholders, not source facts, and no real employee data is used.

| Specification type | What it determines on this screen | Reference |
| :-- | :-- | :-- |
| RULE | Each source field shows mapped, unmapped or requiring review; ambiguity is never silently guessed; a required unmapped field is flagged | SP-RULE-04, SP-RULE-22, PA-03 |
| DECISION | STK-001 accepts, edits or rejects each mapping; the decision is attributed and recorded | SP-DEC-03, T5-H-01 |
| WORKFLOW | Screen sits at PRC-02 S1 to S3; next is pay-code review; release waits for SP-DEC-05 | SP-WF-02 |
| COMPONENT | LBB-03 provides deterministic mapping; LBB-11 mediates AI; LBB-01 hosts the screen | SP-CMP-01, 03, 11 |
| INTEGRATION | Source data arrives through I-4; its result is readable or a file-level reason | SP-INT-04 |
| INFORMATION | Mappings and review decisions (IC-10); identity data in samples is masked (IC-01) | SP-INF-10, SP-INF-01 |
| AI_CAPABILITY | AI-001 suggestion panel, marked advisory, with uncertainty; never pre-accepted; manual path always present | SP-AI-01, UI-CR-01, UI-CR-03 |
| KPI | Informs, without gating, KPI-006 and KPI-007 | SP-KPI-06, SP-KPI-07 |

Layout sketch in words (no visual design): a list of source columns, each row showing a placeholder source name (for example "[source column A]"), the current target field or "unmapped", a status (UI-ST-05) and, where available, an AI suggestion panel labelled "Suggestion" with an uncertainty indicator and accept, edit and reject actions (UI-ACT-04 to UI-ACT-06). A manual mapping control is present on every row (UI-ACT-19). When AI is unavailable, UI-MSG-11 shows and the screen works unchanged.

Tests from PA-03 and PA-06 acceptance criteria:

| Test reference | Given, when, then (from product-backlog.md) |
| :-- | :-- |
| PA-03 AC1 | Each relevant source field shows as mapped, unmapped or requiring review |
| PA-03 AC2 | A required payroll field with no mapping is clearly identified |
| PA-03 AC3 | A saved mapping change is used by later validation and simulation |
| PA-06 AC1 | A suggestion is identified as a suggestion and can be accepted, edited or rejected |
| PA-06 AC2 | An uncertain or conflicting suggestion shows uncertainty and requires manual review |
| PA-06 AC3 | An unreviewed suggestion does not count as an approved mapping |

### 10.11 UISpec envelope and payload: UI-SCR-03 (illustrative)

This is the UISpec for the illustrative screen in section 10.10, written in the proposed format. It is illustrative and P: the format is pending SP-D-01, and every field type and requiredness waits on DEC-009 and DEC-012. UI-SPEC-NN identifies a UISpec document and UI-FLD-NN a field; both are local to SPEC-001.

Envelope, the common identity and governance structure shared by all nine specification types:

```yaml
# Illustrative only. Envelope proposal pending SP-D-01.
specification_id: UI-SPEC-01
specification_type: UISPEC
name: Field mapping review
version: "0.1"
purpose: Let the client payroll administrator review, accept, edit or reject source-to-payroll field mappings
source_references:
  - OPS-002 PRC-02 S1 to S3   # workflow steps
  - PA-03                     # business requirement (story)
  - PA-06                     # optional suggestions story
  - SOL-007 T5-DP-03          # decision point
  - SOL-007 T5-AI-01          # AI use case
evidence_status: P
lifecycle_status: DRAFT
approval_status: NOT_APPROVED
decision_references: [DEC-009, DEC-012, DEC-014, DEC-008, PCR-013, Q-08]
payload:
  # UISpec-specific content below
```

Payload, the user-interaction definition, composed from the eight specification types:

```yaml
payload:
  screens:
    - screen_id: UI-SCR-03
      name: Field mapping review
      workflow_steps: [PRC-02 S1, PRC-02 S2, PRC-02 S3]
      roles: [STK-001]
      contributing_specifications:
        RULE: [SP-RULE-04, SP-RULE-22, SP-RULE-27]
        DECISION: [SP-DEC-03]
        WORKFLOW: [SP-WF-02]
        COMPONENT: [SP-CMP-01, SP-CMP-03, SP-CMP-11, SP-CMP-12]
        INTEGRATION: [SP-INT-04]
        INFORMATION: [SP-INF-01, SP-INF-10]
        AI_CAPABILITY: [SP-AI-01]
        KPI: [SP-KPI-06, SP-KPI-07]
      fields:
        - field_id: UI-FLD-01
          label_key: mapping.source_column
          concept: IC-10
          data_type: UNKNOWN (DEC-009)
          required: UNKNOWN (DEC-012)
          sensitivity: To be classified (STK-011)
        - field_id: UI-FLD-02
          label_key: mapping.target_field
          concept: IC-10
          data_type: UNKNOWN (DEC-012)
          required: UNKNOWN (DEC-012)
          sensitivity: To be classified (STK-011)
        - field_id: UI-FLD-03
          label_key: mapping.status
          concept: IC-10
          data_type: "enumeration: mapped, unmapped, requiring review"   # OPS-002 PRC-02 S1
          required: true
          sensitivity: To be classified (STK-011)
        - field_id: UI-FLD-04
          label_key: mapping.sample_value
          concept: IC-01
          data_type: UNKNOWN (DEC-009)
          required: false
          sensitivity: High, masked (CON-004, AIB-006 pending PCR-013)
      actions:
        - {action_id: UI-ACT-04, label_key: mapping.accept_suggestion, triggering_role: STK-001, decision: SP-DEC-03}
        - {action_id: UI-ACT-05, label_key: mapping.edit, triggering_role: STK-001, decision: SP-DEC-03}
        - {action_id: UI-ACT-06, label_key: mapping.reject_suggestion, triggering_role: STK-001, decision: SP-DEC-03}
        - {action_id: UI-ACT-19, label_key: mapping.manual_path, triggering_role: STK-001, decision: SP-DEC-03}
      states: [UI-ST-01, UI-ST-05]
      messages: [UI-MSG-02, UI-MSG-03, UI-MSG-11, UI-MSG-12]
      ai_advisory:
        ai_spec: SP-AI-01
        marked_as_suggestion: true
        pre_accepted: false
        uncertainty_shown: true
        manual_path: true
        decision_authority: HUMAN (STK-001, SP-DEC-03)
        feedback_recorded_to: IC-15 (AIB-010)
```

Label keys are placeholders; no label text is authored (no content-key convention exists in the repository, section 10.9). The diagram's banking example cites banking-scenario rule and decision identifiers that do not exist in this repository; this example uses repository identifiers instead.

## 11. Schema and validation approach and actual results

Proposed validation rules (P):

| Rule | Check |
| :-- | :-- |
| V-01 | Envelope conformance: all mandatory properties present |
| V-02 | specification_type within the nine allowed values |
| V-03 | IDs unique and match the local pattern |
| V-04 | evidence_status in C, W, A, G, D, P; lifecycle and approval status in their enumerations |
| V-05 | Every source_reference resolves to an existing repository identifier |
| V-06 | Relationship targets exist and have the right type |
| V-07 | No AI_CAPABILITY output or UISpec action grants approval, activation, commit or validity |
| V-08 | No DECISION with UNRESOLVED authority has a default outcome |
| V-09 | Every UISpec screen states, for each of the eight specification types, at least one contributing specification or "n/a" with a reason; an omitted type is invalid |
| V-10 | Every element depending on an open decision lists it in decision_references |
| V-11 | No KPI carries a baseline or target beyond the three programme targets |

### 11.1 JSON Schema proposal (simplified)

A simplified JSON Schema (draft 2020-12) for the common envelope, with the UISpec payload rules applied when specification_type is UISPEC. It is a proposal pending SP-D-01, not an approved schema. It enforces V-01 to V-04, the UISpec part of V-07 and V-09; V-05, V-06, V-08, V-10 and V-11 need cross-document checks that a schema cannot express.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SPEC-001 specification envelope with UISpec payload (proposal, pending SP-D-01)",
  "type": "object",
  "required": ["specification_id", "specification_type", "name", "version", "purpose", "source_references",
               "evidence_status", "lifecycle_status", "approval_status", "payload"],
  "properties": {
    "specification_id": { "type": "string", "pattern": "^(SP-(RULE|DEC|WF|CMP|INT|INF|AI|KPI)|UI-SPEC)-[0-9]{2}$" },
    "specification_type": { "enum": ["RULE", "DECISION", "WORKFLOW", "COMPONENT", "INTEGRATION", "INFORMATION", "AI_CAPABILITY", "KPI", "UISPEC"] },
    "name": { "type": "string", "minLength": 1 },
    "version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+$" },
    "purpose": { "type": "string", "minLength": 1 },
    "source_references": { "type": "array", "minItems": 1, "items": { "type": "string" } },
    "evidence_status": { "enum": ["C", "W", "A", "G", "D", "P"] },
    "lifecycle_status": { "enum": ["DRAFT", "IN_REVIEW", "BASELINED", "SUPERSEDED"] },
    "approval_status": { "enum": ["NOT_APPROVED", "APPROVED"] },
    "decision_references": { "type": "array", "items": { "type": "string" } },
    "payload": { "type": "object" }
  },
  "if": { "properties": { "specification_type": { "const": "UISPEC" } } },
  "then": {
    "properties": {
      "specification_id": { "pattern": "^UI-SPEC-[0-9]{2}$" },
      "payload": {
        "type": "object",
        "required": ["screens"],
        "properties": {
          "screens": {
            "type": "array",
            "minItems": 1,
            "items": {
              "type": "object",
              "required": ["screen_id", "name", "workflow_steps", "contributing_specifications", "fields", "actions"],
              "properties": {
                "screen_id": { "type": "string", "pattern": "^UI-SCR-[0-9]{2}$" },
                "name": { "type": "string" },
                "workflow_steps": { "type": "array", "minItems": 1, "items": { "type": "string" } },
                "contributing_specifications": {
                  "type": "object",
                  "required": ["RULE", "DECISION", "WORKFLOW", "COMPONENT", "INTEGRATION", "INFORMATION", "AI_CAPABILITY", "KPI"],
                  "additionalProperties": { "type": "array", "minItems": 1, "items": { "type": "string" } }
                },
                "fields": {
                  "type": "array",
                  "items": {
                    "type": "object",
                    "required": ["field_id", "label_key", "concept", "data_type", "required", "sensitivity"],
                    "properties": {
                      "field_id": { "type": "string", "pattern": "^UI-FLD-[0-9]{2}$" },
                      "concept": { "type": "string", "pattern": "^IC-[0-9]{2}$" }
                    }
                  }
                },
                "actions": {
                  "type": "array",
                  "minItems": 1,
                  "items": {
                    "type": "object",
                    "required": ["action_id", "label_key", "triggering_role", "decision"],
                    "properties": {
                      "action_id": { "type": "string", "pattern": "^UI-ACT-[0-9]{2}$" },
                      "triggering_role": { "type": "string", "pattern": "^(STK-[0-9]{3}|UNRESOLVED \\(DEC-007\\))$" }
                    }
                  }
                },
                "ai_advisory": {
                  "type": "object",
                  "required": ["ai_spec", "marked_as_suggestion", "pre_accepted", "uncertainty_shown", "manual_path", "decision_authority"],
                  "properties": {
                    "marked_as_suggestion": { "const": true },
                    "pre_accepted": { "const": false },
                    "uncertainty_shown": { "const": true },
                    "manual_path": { "const": true },
                    "decision_authority": { "type": "string", "pattern": "^HUMAN" }
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

Design notes (P):

- An "n/a" composition cell is written as a one-item list, for example `KPI: ["n/a: no measure defined for release"]`, so an omitted type fails while a reasoned exclusion passes.
- The triggering_role pattern admits only BIZ-003 roles or the unresolved approver, so an action bound to AI fails. This enforces UI-CR-07 structurally.
- The ai_advisory constants enforce UI-CR-01 and UI-CR-03: a suggestion that is pre-accepted, unmarked, without uncertainty or without a manual path fails, and decision authority must be human.
- Field data_type and required accept the UNKNOWN value with a decision reference, so the schema does not force invented types.

### 11.2 Validation examples

| Check | Valid example | Invalid example | Why it is invalid |
| :-- | :-- | :-- | :-- |
| specification_id pattern | UI-SPEC-01 | 001 | Does not match the local pattern |
| specification_type | UISPEC | SCREEN | Not one of the nine allowed types |
| lifecycle_status | DRAFT | COMPLETED | Not in DRAFT, IN_REVIEW, BASELINED, SUPERSEDED |
| screens | A list of screens | A text string | Must be a list |
| screens | One or more screens | An empty list | At least one screen required |
| contributing_specifications | All eight types present | KPI omitted | Every type must be stated, or marked n/a (V-09) |
| ai_advisory.pre_accepted | false | true | Suggestions are never pre-accepted (UI-CR-01) |
| ai_advisory.decision_authority | HUMAN (STK-001, SP-DEC-03) | AI | Decision authority must be human (AIB-007) |
| actions.triggering_role | STK-001 | AI | No action may be triggered by AI (UI-CR-07) |
| source_references | At least one source | An empty list | Every specification needs provenance |

### 11.3 Results actually obtained

| Level | Status |
| :-- | :-- |
| Schema designed | Yes: tables in section 5 and the JSON Schema in section 11.1 |
| Syntax checked | JSON Schema and the JSON form of the example: parsed by Python's standard JSON module without error. YAML in sections 5.3 and 10.11: not parsed, because the YAML module is not installed |
| Sample validated | Yes, with limits: the JSON equivalent of the UI-SPEC-01 example in section 10.11 was validated against the section 11.1 schema, together with the ten invalid cases in section 11.2. The valid example passed and all ten invalid cases failed for the stated reason (11 of 11 as expected). The YAML text was transcribed by hand from that JSON and was not machine-compared |
| Validator used | A minimal validator written for this check with Python's standard library, supporting only the keywords the schema uses (type, required, properties, additionalProperties, items, minItems, minLength, pattern, enum, const, if and then). It is not a full JSON Schema 2020-12 implementation; the jsonschema package is not installed and was not installed |
| Full catalogue validated against V-01 to V-11 | Not performed by tool; the catalogue is in tables, not YAML files. V-07, V-08 and V-09 were checked by reading, and V-09 for the composition matrix was checked by script (section 12.2) |
| Cross-reference check (V-05) | Performed: a Python standard-library script, run from the session scratchpad, extracted every repository identifier cited in this file and searched the repository for each. Result in section 12.3 |
| Renderer or runtime tests | Not applicable; no diagram or UI produced |

## 12. Traceability

### 12.1 Specification to source and test

| Specification group | Requirements | Process | Rules, decisions | Components | Information | Tests |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| SP-DEC-01, 02; UI-SCR-01, 02 | PA-01, PA-02; epic-01 | PRC-01 | SP-RULE-17; DEC-009, DEC-010, DEC-011 | LBB-01, LBB-02, LBB-06 | IC-08, IC-09 | PA-01, PA-02 criteria; S2 none (PCR-011) |
| SP-DEC-03 to 05; UI-SCR-03 to 06 | PA-03 to PA-06; epic-02 | PRC-02 | SP-RULE-04, 13, 22, 23, 27; DEC-007, DEC-012, DEC-013, DEC-014 | LBB-03, LBB-09, LBB-11, LBB-12 | IC-06, IC-07, IC-10 | PA-03 to PA-06 criteria; release none |
| SP-DEC-06, 07; UI-SCR-07 | PA-07, PA-08; epic-03 | PRC-03 | SP-RULE-06, 10, 18, 21, 26; DEC-006, DEC-015, DEC-016, Q-06 | LBB-04, LBB-05 | IC-11 | PA-07, PA-08 criteria |
| SP-DEC-08 to 11; UI-SCR-08 to 10 | PA-09 to PA-11; epic-04 | PRC-04 | SP-RULE-01, 02, 08, 11, 19, 24; DEC-007, DEC-017, Q-01, Q-05 | LBB-06, LBB-07, LBB-09 | IC-12, IC-14 | PA-09 to PA-11 criteria; approval none (PCR-012) |
| SP-DEC-12 to 14; UI-SCR-11 to 13 | PA-12 to PA-14; epic-05 | PRC-05 | SP-RULE-05, 07, 20; DEC-019, DEC-020, Q-07 | LBB-08, LBB-09, LBB-11 | IC-13, IC-14 | PA-12 to PA-14 criteria; AI-003, AI-004 none (SAF-04) |
| SP-DEC-15, 16; UI-SCR-14, 15 | PA-15, PA-16; epic-06 | PRC-06 | SP-RULE-02, 09, 12; DEC-008, DEC-021 | LBB-10, LBB-14, LBB-15 | IC-12, IC-15, IC-16 | PA-15, PA-16 criteria |
| SP-AI-01 to 09 | PA-06; epic-02, epic-05 | PRC-02, PRC-05 | AIB-001 to AIB-012; DEC-014, PCR-013 | LBB-11, LBB-12 | IC-15 | PA-06 criteria; prohibition tests in 9.1 |
| SP-INT-01 to 12 | n/a | All | IAF-01 to IAF-10 | LBB-16 | IC per relationship | None; interfaces G |
| SP-KPI-01 to 22 | BO objectives (BIZ-004) | PRC-06 S7 | DEC-005, DEC-023 | LBB-15 | IC-16 | None; baselines PENDING |

### 12.2 Coverage

| Check | Result |
| :-- | :-- |
| Every T5-DP has a DECISION specification | Met: SP-DEC-01 to SP-DEC-16 |
| Every user-facing PRC step has a UISpec entry | Met for all STK-performed and user-visible System steps; PRC-06 S6 and S7 deliberately have no screen (section 10.3) |
| Every retained AI use case has an advisory specification | Met: SP-AI-01 to SP-AI-03; AI-004 deferred as SP-AI-04 |
| Every rejected AI use case appears as a prohibition | Met: SP-AI-05 to SP-AI-09, each with a test |
| Every LBB, I, IX and IC has a specification | Met |
| Every UISpec screen states all eight specification types (V-09) | Met: the composition matrix (section 10.3.1) has 15 screen rows and 120 non-empty cells, checked by script |

### 12.3 Cross-reference check result

The script removed SPEC-001 local identifiers, extracted every remaining repository-style identifier, and searched all .md and .yaml files outside docs/specifications, docs/learning and docs/prompts.

First run: 288 distinct repository identifiers cited; one not found, a two-digit typing error for KPI-005 in section 6. It was corrected, and the check was run again.

Final run on version 0.1: 287 distinct repository identifiers cited; none not found. Run on version 0.2: see section 16.

Limits of this check: it proves that each identifier appears somewhere in the repository, not that it is cited with the right meaning or from the right section. Meaning was checked by reading only.

## 13. Conflicts, assumptions, gaps and decisions

Carried from SOL-007 without resolution: T5-CF-01 to T5-CF-11. Those that most affect specifications are T5-CF-03 (unreviewed architecture), T5-CF-04 (release authority), T5-CF-05 (dry-run gate), T5-CF-06 (AI-003 and AI-004 stories), T5-CF-07 (DEC-014 scope) and T5-CF-08 (AIB lists).

Open items and their effect on SPEC-001:

| Item | Effect |
| :-- | :-- |
| DEC-007, Q-01 | Approver for SP-DEC-05, 08, 14 and UI-ACT-08, 12, 16 unknown |
| DEC-006 | Severity, blocking and stop content of SP-RULE-01, 18, 19 |
| DEC-008 | Visibility, masking, retention, recorded events (UI-CR-09, SP-INF-15, SP-KPI-20) |
| DEC-009, DEC-012 | All field types and constraints |
| DEC-010, PCR-011 | UI-SCR-01 context fields |
| DEC-011, Q-02 | Resume or abandon |
| DEC-014, PCR-013 | AI evaluation and masking |
| DEC-016, Q-06, Q-07 | Dry-run gate and dry run on corrections |
| DEC-017, Q-05 | Retry behaviour on UI-SCR-10 |
| DEC-018 | Controls during processing |
| DEC-019, DEC-020 | Bulk-fix eligibility; errors without a safe recommendation; AI-004 |
| DEC-021, Q-04 | Cohort with unresolved records; I-8 |
| DEC-023, DEC-005 | In-product measurement and baselines |
| AD-01, AD-02 | Component placement and system of record |
| G-16 | No approved state model |
| SAF-04, SAF-08, SAF-12 | Missing AI stories; evidence-recording hold; unmodelled routes |
| IAF-01 to IAF-10, DFF open items, DGF-01 to DGF-06 | Carried by reference; not re-analysed |
| T5-H-11 | Fraud indicator, dispute, tax escalation (EXC-22, EXC-23 PROPOSED) have no specification |
| T5-H-12 | AI governance owner and framework unknown |

Gaps with no story or acceptance criterion: AI-003 and AI-004 (SAF-04); activation approval (PCR-012); activation context (PCR-011); release to validation (T5-CF-04); accessibility and responsive behaviour.

Local decisions proposed by this task (D): SP-D-01 adopt YAML and the envelope in section 5; SP-D-02 set accessibility and responsive requirements; SP-D-03 accept the 15-screen boundary in section 10.3.

Assumptions used: role assignments from ARC-004 (A); ASM-006 dry-run feasibility; ASM-011 measurability; AD-02 working assumption that XC-P01 or XC-P04 is the system of record.

Observation (P): the Task 06 prompt names docs/validation, but the validation records are in the root validation folder.

## 14. Quality findings and recommendations

Quality review:

| Check | Result |
| :-- | :-- |
| No invented rule content or thresholds | Met; all content is placeholders bound to decisions |
| AI advisory only | Met; no AI-bound action exists (section 10.7) |
| No technology selection | Met; YAML is proposed as a document format for decision, and no framework, API style or store is named |
| No default approval | Met; FS-11 carried on every UNRESOLVED decision |
| Identifiers preserved | Subject to the check in 12.3 |
| Validation claims match checks run | Met; section 11 states what was not run |

Recommendations, highest priority first:

1. Decide the approval model (DEC-007, Q-01) and add the missing activation approval story (PCR-012). Five decisions and three screens cannot be completed without it.
2. Run Task 04.7, or have a reviewer accept SOL-001 to SOL-006, before COMPONENT and INTEGRATION specifications are baselined.
3. Approve or replace the metamodel and format (SP-D-01) before converting this catalogue to YAML files.
4. Decide DEC-006, DEC-009 and DEC-012 so RULE content and UISpec field types can be written.
5. Commission a state model (G-16) so UI-ST states can map to approved workflow states.
6. Add stories for AI-003 and AI-004 or confirm their exclusion (SAF-04, T5-CF-06), and widen DEC-014 to cover explanation quality (T5-CF-07).
7. Set accessibility and responsive requirements (SP-D-02).
8. Spot-check the sources cited through SOL-007 (section 4 item 5) against the originals.

## 15. Task 07 handover

Task 07 scope is not defined in this repository, so this handover does not assume it. It provides:

- A specification catalogue of 124 items with local IDs and a proposed envelope.
- A UISpec contract of 15 screens, 19 actions, 15 states, 14 messages and 11 contract rules, each traced to contributing specifications.
- An illustrative screen with tests drawn from PA-03 and PA-06.
- An open-items register (section 13) that must be resolved before any element moves past DRAFT.

Nothing in SPEC-001 is approved, and no element is suitable for implementation while its decision references remain open.

## 16. Files and actions

Files read (in full or in the sections cited): CLAUDE.md; docs/prompts/task-06-structured-specifications-uispec-contract-prompt.md; docs/solution/SOL-003 to SOL-007; docs/business/BIZ-003, BIZ-004, BIZ-007; docs/operations/OPS-002; product-backlog.md; docs/project-recap.md.

File created: docs/specifications/SPEC-001-structured-specifications-and-uispec-contract.md (this file).

Files modified: none.

Commands: read-only git branch and status; read-only grep, sed and awk extraction; Python standard-library scripts run from the session scratchpad outside the repository: the cross-reference check (version 0.2 result: all cited repository identifiers found), the composition matrix check (15 rows, 120 non-empty cells, all 106 matrix specification IDs defined), a comparison confirming the JSON Schema in section 11.1 is identical to the one validated, and the minimal schema validator (11 of 11 cases as expected). No dependency installed, no setting changed, nothing staged, committed or pushed.

Governance statement: only SPEC-001 was created. No existing file was changed. No proposed change (PCR, EPC, SPC, IPC, DPC, DGC) was applied. Nothing was committed. No formal approval was made or claimed.
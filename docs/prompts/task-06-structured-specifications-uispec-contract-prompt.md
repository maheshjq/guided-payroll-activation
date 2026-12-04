# Task 06: Structured Specifications and UISpec Contract

## Governed learning analysis and specification design

You are assisting with Task 06 of an AI-Native Engineering programme for Guided Payroll Activation: bulk guided activation of employee profiles in a payroll management system during enterprise onboarding, tenant provisioning or organisational restructuring.

Your objective is to analyse the source artifacts from Task 01 to Task 05 and design a coherent, machine-readable specification framework. It comprises a common specification metamodel, eight specification types (RULE, DECISION, WORKFLOW, COMPONENT, INTEGRATION, INFORMATION, AI_CAPABILITY, KPI) and a UISpec contract derived from them. Preserve source evidence, provenance, identifiers, status classifications, unresolved issues and authorisation boundaries.

Basis: the Task 6 learning guide, "Structured Specifications and UISpec Contract, Learning Guide and Complete Prompt", Part II, and the diagram "Eight Specifications to UISpec Contract". The guide's banking identifiers (AUTH-031, AUTH-032, HRD-018, HRD-019, commit 44bb477, BR-001 to BR-036, BD-01 to BD-17, KPI-023 to KPI-025, REL-0xx, XC-01 to XC-09, IF-01 to IF-12, PRC-19.S02, CTL-033, LOCAL-Q-xx) do not exist in this repository. Use the repository equivalents named below and do not reintroduce the banking ones.

Roadmap context: Phase 2, Solution Architecture and Model-Driven Specifications. Task 05 (SOL-007) is the immediate input.

## 1. Execution mode and authorisation gate

Begin in read-only inspection and analysis mode.

Before substantive work:

1. Read CLAUDE.md and any nested instruction files.
2. Inspect the governance records relevant to Task 06: docs/validation, docs/project-recap.md and the document control blocks of SOL-001 to SOL-007. This repository has no separate authorisation register; record that as a limitation.
3. Inspect the current Git branch and working-tree status using read-only commands only.
4. Identify exact authorisation for each intended activity. Distinguish read-only inspection, notes outside the repository, repository artifact creation or editing, dependency installation or use, settings changes, and Git staging, committing, branching, merging or pushing.
5. Do not infer one permission from another. Read-only authorisation does not authorise repository changes.
6. Confirm that the user has explicitly authorised Task 06 to proceed without Task 04.7 (Architecture Review). SOL-007 recommends deciding this first, and SOL-006 version 0.1 is unreviewed. If not authorised, stop and ask.
7. If Task 06 authorisation is absent, contradictory, stale or ambiguous, stop before any restricted action and continue only with read-only analysis.
8. The only repository write this prompt may be authorised for is one new file, docs/specifications/SPEC-001-structured-specifications-and-uispec-contract.md, and only after the user confirms it. Without that confirmation, present the report in the chat.
9. Do not modify, delete, rename or move any existing file. Do not create scratch files in the repository, install dependencies, change settings, stage, commit, push, merge or alter branches.
10. Never claim an action succeeded unless it was performed and verified.

## 2. Task objective

Translate Task 01 to Task 05 into structured, traceable and testable specifications:

- a common specification metamodel and conventions;
- RULE specifications (validation and constraints);
- DECISION specifications (decision rights and outcomes);
- WORKFLOW specifications (stages, tasks and transitions);
- COMPONENT specifications (capabilities and responsibilities);
- INTEGRATION specifications (external dependencies and results);
- INFORMATION specifications (data and information concepts);
- AI_CAPABILITY specifications (AI assistance and boundaries);
- KPI specifications (performance and monitoring);
- the UISpec contract and UI specification catalogue;
- schemas, validation and cross-reference rules;
- source-to-specification-to-test traceability.

UISpec is not a ninth stand-alone specification. It is the unified user-interaction contract composed from, and aligned with, the eight specification types. Each type contributes specific UI requirements, and UISpec composes them into a consistent end-to-end interaction. UISpec then guides UI implementation in any channel, subject to approved technology and implementation decisions.

This is specification engineering, not implementation. Do not generate production code, deploy services, select a technology stack or build a functioning UI. DEC-022 records the stack in tech-stack.md as a proposal, not a constraint; it must not shape any specification.

## 3. Source inventory

Locate and inspect the actual current files. Do not rely on summaries, filenames or this prompt as proof of content.

- Task 01: BIZ-001 to BIZ-008 in docs/business, in particular BIZ-003 (STK-001 to STK-013), BIZ-004 (KPI-001 to KPI-022), BIZ-005 (DEC, DEP, OQ, CON), BIZ-007 (AI-001 to AI-009, AIB-001 to AIB-012) and BIZ-008 (scope and OOS).
- Task 02: ARC-001 to ARC-007 in docs/architecture, in particular ARC-006 (BR-001 to BR-009, CAP-001 to CAP-038).
- Task 03: OPS-002 (PRC-01 to PRC-06, steps, local decision points D1 to D3), OPS-003 (EXC-01 to EXC-23, human review pathways) and OPS-009 (Q-01 to Q-10, A-01 to A-07).
- Task 04.1 to 04.2: SOL-001 and SOL-002.
- Task 04.3: SOL-003 (LBB-01 to LBB-16, LL-01 to LL-10, FS-01 to FS-14).
- Task 04.4: SOL-004 (I-1 to I-9, IX-01 to IX-03, XC-P01 to XC-P11, IAF findings, section 10 failure handling).
- Task 04.5: SOL-005 (IC-01 to IC-16 catalogue in section 3, flow inventory, producer and consumer matrix, transformation and validation register, FS analysis, DFF findings).
- Task 04.6: SOL-006 and docs/solution-architecture.svg, if relevant.
- Task 05: SOL-007 version 0.1 (T5-R-01 to T5-R-27, T5-AN-01 to T5-AN-13, T5-AI-01 to T5-AI-09, T5-DP-01 to T5-DP-16, T5-H-01 to T5-H-12, T5-CF-01 to T5-CF-11, section 16 handover).
- Delivery: product-backlog.md (PA stories and acceptance criteria) and epic-01 to epic-06.
- Governance: CLAUDE.md, docs/validation and docs/project-recap.md.

Build an inventory with exact path, artifact ID, version, date and status where evidenced, inspection completeness, evidence class, relevant IDs or sections, and missing or conflicting content. Report missing or inaccessible sources instead of reconstructing them. T5 references are local to SOL-007; cite them as "SOL-007 T5-DP-08", not as repository IDs.

## 4. Evidence and status rules

| Code | Meaning |
| :-- | :-- |
| C | Confirmed: a recorded human decision or binding constraint (for example DEC-022, OOS, CON) |
| W | Working baseline: content in Task 01 to Task 05 artifacts, accepted for progression but proposed |
| A | Assumption |
| G | Information gap |
| D | Decision requiring approval |
| P | Local proposed interpretation introduced in this task, not a baseline evidence class |

Do not promote A, G, D or P to W or C. Keep evidence status, specification lifecycle status and approval status as three separate dimensions. Do not invent owners, approvers, dates, legal or statutory obligations, thresholds, field lists, pay codes, jurisdictions, APIs, protocols, endpoints, schemas, service levels or technical details. Represent unknowns explicitly. Preserve contradictory evidence instead of reconciling it by intuition. Cite exact source IDs and sections.

## 5. Critical carry-forward items

### Repository rules (CLAUDE.md)

- AI only suggests, mainly for mappings in Epic 2. People approve and deterministic rules decide validity. AI never approves or activates records, writes to the system of record or overrides a deterministic rule. Confidence is not proof of correctness.
- A validation error isolates to the failing record and never blocks the batch (BR-002). Only corrected records are revalidated (BR-005).
- Historical payroll data migration, such as prior pay runs and year-to-date balances, is out of scope.
- The three programme metrics (65% faster activation, 75% fewer support touchpoints per 1,000 activations, 99.8% first-time-right) are targets. Baselines are not agreed.

### Task 04.4 (SOL-004)

- A logical relationship records a need, not a deployed interface. None of XC-P01 to XC-P11, IX-01 to IX-03 or the measurement sources has a verified interface, owner or endpoint; keep their A or G status.
- Preserve the non-replacement and non-redesign constraints: XC-P02 and XC-P03 are not redesigned (OOS-002), and XC-P06 is not replaced (OOS-003).
- Preserve I-1 to I-9 and IX-01 to IX-03 with their recorded qualifications, and the section 10 failure behaviour. Do not invent retries, timeouts, rollback, compensation, idempotency, recovery objectives, availability or service levels. Retry remains DEC-017, the recovery owner Q-05, and safe repeat support G-01.
- An unknown commit outcome is held for a safe-retry check and never assumed to be success or failure (FS-04, EXC-14, PRC-04 D3).
- Carry forward IAF-01 to IAF-10 and the unmodelled routes (SAF-12).

### Task 04.5 (SOL-005)

- Use the IC-01 to IC-16 names exactly as SOL-005 section 3 records them.
- Carry forward DFF-01 to DFF-12 and the candidate and unresolved routes in section 4.5. Do not silently resolve timing, LBB attribution, recording paths or PRC ordering discrepancies.
- Record retention and residency only as far as SOL-005 section 10 evidences them. Audit retention (LBB-12) is not general data retention.
- The Mermaid checks in SOL-004 to SOL-006 were source-level only unless a renderer was actually run.

### Task 05 (SOL-007)

- Verify every BR, KPI, AI and AIB identifier against the current sources before use.
- AI-001 to AI-003 are CANDIDATE, AI-004 is DEFERRED, and AI-005 to AI-009 are REJECTED. Do not expand AI authority. AIB-005 and AIB-006 remain pending PCR-013.
- KPI baselines and targets are PENDING, conditional on DEC-023 and DEC-005. KPI data-source assumptions do not prove data availability.
- A complete audit record is not established while recording paths remain unresolved. Do not claim universal recording coverage.
- Where decision authority is UNRESOLVED (T5-H), the decision waits and there is no default approval (FS-11).
- Carry forward T5-CF-01 to T5-CF-11.

## 6. Work package A, common specification metamodel

Design a common envelope before authoring detailed specifications. Evaluate:

- specification_id, specification_type (one of the eight types or UISPEC), name, description, purpose and scope;
- version and lifecycle status;
- source_references, source_locations and derived_from;
- evidence_status, approval_status and decision_references;
- typed relationships to requirements (PA stories), capabilities (CAP), components (LBB), information concepts (IC), rules, decisions and tests;
- inputs, outputs, constraints, preconditions and postconditions;
- validation rules, acceptance criteria and test references;
- governance metadata and change history.

Define mandatory, optional and conditional properties, stable IDs that are never recycled, typed relationships, the representation of unknowns, the split between common envelope and type-specific payload, and schema versioning and compatibility. Docs/business and docs/operations use YAML; propose the format on that evidence, and record the choice as a decision for human approval. Label every example as illustrative, not a source fact.

Use report-local references only (for example SP-RULE-, SP-DEC-, SP-WF-, SP-CMP-, SP-INT-, SP-INF-, SP-AI-, SP-KPI-, UI-), labelled as local to SPEC-001. Do not create repository identifiers other than SPEC-001.

## 7. Work package B, RULE, DECISION and WORKFLOW specifications

RULE: one specification per rule concept T5-R-01 to T5-R-27, linked to BR-001 to BR-009 and CON items. Where rule content is unresolved, insert a placeholder bound to its decision, for example "Severity classification policy, pending DEC-006". Never write rule content, thresholds, field lists, pay codes, jurisdictions or statutory requirements.

DECISION: one specification per decision point T5-DP-01 to T5-DP-16, bound to its T5-H decision-rights rows, possible outcomes only where sourced, and the human reviewer role from BIZ-003.

WORKFLOW: one specification per process PRC-01 to PRC-06, covering stages, steps, transitions, actors, preconditions, postconditions, local decision points D1 to D3, exceptions (EXC), escalation and hold behaviour.

For each, where evidence permits, specify stable ID and source reference, purpose and scope, trigger and inputs, conditions and decision logic, outcomes and precedence, responsible role or authority, workflow state and transition, failure handling (FS), validation and acceptance criteria, and traceability. Do not convert ambiguous narrative into executable logic; mark unresolved interpretation explicitly.

## 8. Work package C, COMPONENT, INTEGRATION and INFORMATION specifications

COMPONENT: one specification per logical building block LBB-01 to LBB-16, with responsibility, source architecture IDs (CAP, LL, SOL-003), supported inputs and outputs, dependencies and unresolved questions.

INTEGRATION: one specification per relationship I-1 to I-9 and IX-01 to IX-03, with the external capability (XC-P), direction, purpose, information concepts, result states and failure behaviour, only where evidenced. A contract may state that an interface is unspecified or that a relationship is only a modelled dependency.

INFORMATION: one specification per information concept IC-01 to IC-16, with producer and consumer, sensitivity, transformation and validation references, retention and recording status, and open questions.

Do not invent interface styles, API paths, payloads, brokers, protocols, databases, stores, queues, hosting, providers, endpoints, retries, timeouts, ownership or service levels.

## 9. Work package D, AI_CAPABILITY and KPI specifications

AI_CAPABILITY: specify AI-001 (source-to-payroll field mapping suggestions), AI-002 (custom pay-code mapping suggestions) and AI-003 (plain-language explanation of validation messages) as optional advisory behaviour reached through LBB-11. Specify AI-004 (drafting corrective suggestions for exceptions) as deferred, and AI-005 to AI-009 as prohibited behaviour. For each, state source, assistive purpose, permitted inputs and trust classification, permitted outputs, prohibited actions, human oversight, deterministic precedence, evaluation criteria, limitations, manual path (AIB-012, FS-08), masking (AIB-006, pending PCR-013), uncertainty display (AIB-003, FS-09), recording (AIB-010) and approval conditions.

KPI: specify KPI-001 to KPI-022 using only evidenced elements: ID, name, purpose, formula, numerator, denominator and unit only if supplied, dimensions, data sources, baseline and target status (PENDING), limitations and governance. Link the analytical requirements T5-AN-01 to T5-AN-13. Do not manufacture formulas, thresholds, baselines, targets, feeds or owners.

## 10. Work package E, UISpec contract

Design a technology-neutral contract, composed from the eight specification types, covering:

1. Journey and navigation across PRC-01 to PRC-06, with entry and exit conditions and permitted navigation.
2. Screens: stable ID, purpose, workflow relationship, role visibility and state.
3. Component semantics, including AI advisory panels.
4. Fields: stable ID, label reference, type, requiredness, constraints, sensitivity, source information concept (IC) and validation reference.
5. Actions: triggering role, preconditions, effect, confirmation, failure and denied-action behaviour.
6. UI states mapped to evidenced workflow states, including loading, empty, error, read-only, attention, held, waiting for approval and unknown commit outcome.
7. Visibility, enabled and disabled states, and conditional rendering.
8. Field, form and business validation, with timing, message key and blocking behaviour. Messages are tied to record and field coordinates.
9. Error, warning, information and success message contracts with stable IDs, severity and recovery guidance.
10. Role-based visibility and an action permission matrix, using only STK roles from BIZ-003 and authority from T5-H (with BR-009 and DEC-008 visibility constraints).
11. Accessibility and responsive requirements; measurable targets only if evidenced.
12. Audit and recording events (IC-14, IC-15) and recording gaps.
13. Content keys, only if repository conventions require them.
14. Feedback: how a user's acceptance, edit or rejection of an AI suggestion is captured and recorded.
15. Traceability to requirements, rules, decisions, workflow, information concepts, components and tests.

Contract rules that apply to every screen, each traced to its source:

- AI suggestions are visibly marked as advisory, show uncertainty and are never pre-accepted.
- An AI explanation is always shown with the authoritative validation result.
- Every AI-assisted interaction has a manual path that works without AI.
- A record-level failure never hides the status of other records (BR-002).
- Only corrected records are resubmitted for revalidation (BR-005).
- A bulk fix shows affected records and fields before it is applied (BR-007).
- No screen offers an approve or activate action to AI, or a default approval.
- Dry-run limitations are shown (epic-03, DEC-016).

Mark every element whose behaviour depends on an open decision, including the dry-run gate (Q-06), dry run on corrections (Q-07), resume or abandon (DEC-011, Q-02), controls during processing (DEC-018) and errors without a safe recommendation (DEC-020).

UISpec must not decide a UI framework, component library or hosting platform; unverified fields, data sources, roles, permissions or workflow states; new business rules or decision authority; privacy, retention or residency semantics beyond the sources; that an AI suggestion is authoritative or can trigger a final decision; or legal, statutory or policy wording.

Produce a UISpec conceptual model, a property dictionary, a schema proposal, a traceability example and an unresolved UI decision and gap register.

Produce one illustrative screen, the mapping review in PRC-02 (Epic 2), clearly labelled illustrative. Show how each of the eight types contributes:

- RULE: deterministic validation messages.
- DECISION: the reviewer's accept, edit or reject decision and its authority.
- WORKFLOW: the screen's position in PRC-02 and the available actions.
- COMPONENT: the responsible LBB.
- INTEGRATION: the source data intake dependency (I-4) and its result states.
- INFORMATION: the mapping information concepts.
- AI_CAPABILITY: AI-001 suggestions as an advisory panel with uncertainty.
- KPI: the candidate measures this screen informs.

Use no real employee data; mark any sample values as placeholders.

## 11. Work package F, schemas and validation

Design schema and validation rules consistent with repository conventions. Cover syntax and schema conformance, required fields, enumerations, unique IDs, version and status formats, referential integrity, source reference existence, relationship types, traceability and prohibited contradictions (for example an AI_CAPABILITY that approves or activates, or a DECISION with a default approval).

Do not install packages. Use only tools already available. If a validator is unavailable, describe the proposed method and state that it was not run. Distinguish schema designed, syntax checked, sample validated, full catalogue validated, cross-reference checks and renderer or runtime tests. Never overstate validation.

## 12. Work package G, traceability and review

Trace:

- source requirement, rule or decision to specification;
- LBB, CAP and relationship to component or integration specification;
- information concept to INFORMATION specification and UISpec fields;
- AI use case and AIB control to AI_CAPABILITY specification, evaluation and recording;
- UISpec screen, field, action and state to PA story, epic, PRC step, rule, information concept and test;
- specification to acceptance criterion or test reference.

Check coverage: every T5-DP has a DECISION specification; every user-facing PRC step has a UISpec entry; every retained AI use case has an advisory specification; every rejected AI use case appears as a prohibition. Record gaps where no story or acceptance criterion exists, for example AI-003 and AI-004 (SAF-04), activation approval (PCR-012) and activation context (PCR-011).

Identify uncovered sources, unsupported specifications, broken references, conflicts, duplicates, unresolved decisions, assumptions, proposals and items unsuitable for implementation. Do not close issues without evidence or an authorised decision.

## 13. Report structure

Present SPEC-001, titled "Task 06, Structured Specifications and UISpec Contract: Working Draft", with this document control block:

- Artifact: SPEC-001
- Task: Task 06 (Structured Specifications and UISpec Contract)
- Version: 0.1
- Status: DRAFT. Working analysis. Ready for human review. Nothing has been approved.
- Approval record: None.

Then report:

1. Executive summary and status.
2. Authorisation and execution boundary.
3. Repository and source inventory.
4. Source completeness and limitations, including the unreviewed SOL-006 and skipped Task 04.7.
5. Common metamodel.
6. Specification taxonomy and conventions.
7. RULE, DECISION and WORKFLOW findings.
8. COMPONENT, INTEGRATION and INFORMATION findings.
9. AI_CAPABILITY and KPI findings.
10. UISpec contract and illustrative model.
11. Schema and validation approach and actual results.
12. Traceability.
13. Conflicts, assumptions, gaps and decisions.
14. Quality findings and recommendations, highest priority first.
15. Task 07 handover, without assuming its scope.
16. Exact files read, created or modified, and commands and actions performed.

For every result, distinguish confirmed fact, working baseline, assumption, information gap, decision required and local proposal. Follow the repository writing style: professional, concise, active voice, no emojis, plain prose with simple headings, no bold or italics.

## 14. Stop conditions

Stop and report if authorisation is absent or ambiguous; the Task 04.7 precondition is not confirmed; repository instructions conflict; required sources are missing or contradictory; an action requires an unauthorised write, installation, settings change or Git mutation; or a specification would require inventing a rule, role, interface, data element, target or approval. Never bypass a stop condition by presenting an assumption as fact.

## 15. Final response

State what was inspected, analysed, proposed or produced, which validations were actually run, what was not done, unresolved issues and human decisions, authorisation limitations, verified repository or Git changes (if any) and the recommended next step. The default outcome is read-only analysis and proposed specification design. Creating SPEC-001 requires explicit authorisation. Complete the report, present it, and stop. Wait for explicit human approval before the next task.

## Appendix A, representative sample

Before scaling, test the metamodel with one source-backed rule, one decision point, one workflow transition, one LBB, one integration relationship whose interface remains unknown, one KPI with a PENDING baseline, one AI use case with a clear prohibition and the illustrative mapping review screen. This is a modelling exercise, not repository authorisation.

## Appendix B, human review questions

- Does the metamodel fit repository conventions?
- Are evidence, lifecycle and approval statuses kept separate?
- Are source IDs and unresolved issues preserved?
- Is UISpec composed from the eight specification types rather than built as a separate specification?
- Does UISpec define behaviour without choosing implementation technology?
- Are roles, fields, validations and states evidenced?
- Are unknown integrations and data sources represented as gaps?
- Are AI boundaries and human decision rights preserved?
- Do validation claims match checks actually run?
- Is each proposed repository or Git action explicitly authorised?

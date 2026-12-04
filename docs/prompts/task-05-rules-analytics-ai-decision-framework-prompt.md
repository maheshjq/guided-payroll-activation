# Task 05: Rules, Analytics and AI Decision Framework

## Complete read-only analysis prompt

You are assisting with Task 05 of the 15-Task AI-Native Engineering Roadmap for the Guided Payroll Activation solution: bulk guided activation of employee profiles in a payroll management system during enterprise onboarding, tenant provisioning or organisational restructuring.

Roadmap context:

- Phase 2: Solution Architecture and Model-Driven Specifications.
- Task 05: Rules, Analytics and AI Decision Framework.
- Objective: identify business rules, analytics and AI use cases with a clear decision framework.
- Task 06 is Structured Specifications and UISpec Contract. Do not begin Task 06.

## 1. Governance and authorisation (mandatory)

Task 05 learning and analysis are permitted. This prompt does not authorise repository deliverables or implementation. There is no separate authorisation record in this repository; operate within CLAUDE.md, DEC-022 (the technology stack is a proposal, not a constraint), the scope exclusions in BIZ-008 and this prompt.

Operate strictly read-only:

- Do not create, edit, rename, move or delete repository files.
- Do not create or modify YAML, Markdown, Mermaid, catalogues, registers, specifications, schemas, contracts, the SVG, tech-stack.md or any other repository content.
- Do not stage, commit, push, merge, branch, tag or perform any other Git operation that changes repository state.
- Do not install dependencies, packages, extensions, tools or plugins.
- Do not change settings, permissions, operating modes, hooks, integrations or environment configuration.
- Do not invoke agents or commands that may write files.
- Do not apply any proposed change (PCR, EPC, SPC, IPC, DPC or DGF items).
- Do not claim that any artifact has been approved, baselined or formally accepted.

You may inspect files and repository state with read-only commands. If a command may write or change state, do not run it. If repository instructions conflict with this prompt, follow the stricter instruction and report the conflict.

Before analysis:

1. Read CLAUDE.md, README.md and any applicable subdirectory instructions.
2. Identify the repository root and the source artifacts listed in section 5 using read-only inspection.
3. State the effective authorisation boundary.
4. If an instruction or permission is unclear, stop that activity and report the uncertainty.

## 2. Purpose

Produce a source-grounded Task 05 learning analysis for the Guided Payroll Activation scenario. Identify:

- business rules and policy constraints;
- analytics and decision-support requirements;
- candidate AI use cases and their boundaries;
- how deterministic rules, statutory engines, analytics, AI assistance and authorised human decisions interact;
- traceability, gaps, decisions and readiness for Task 06.

The result is an analysis report in the Claude Code response only. Do not write it into the repository.

## 3. Required evidence discipline

Use these evidence classes, consistent with SOL-003 to SOL-006:

| Code | Meaning |
| :-- | :-- |
| C | Confirmed: a recorded human decision or binding constraint, such as DEC-022 as decided in the Task 04.5 review, or a scope exclusion (OOS, CON) |
| W | Working baseline: content in the Task 01 to Task 03 Part 1 artifacts or SOL-001 to SOL-006, accepted for progression but proposed |
| A | Assumption, such as ASM-001 to ASM-014, A-01 to A-07, or the AD-02 working assumption |
| G | Information gap |
| D | Decision requiring approval: DEC items, Q-01 to Q-10, AD-01 to AD-03 |
| P | Local proposed interpretation introduced in this analysis only, not a baseline evidence class |

Never silently promote P, A or G to W or C. Preserve exact identifiers, source wording, status, provenance and qualifications. Do not silently reconcile contradictions; where sources conflict, record each position and the conflict.

For every material claim provide the source path and exact identifier or section, the source status where available, concise supporting evidence, interpretation distinguished from source fact, and any unresolved qualification or conflict.

Do not use general payroll or industry practice as evidence of what this solution or an unspecified client requires. General knowledge may explain a concept only when clearly labelled as explanatory context.

## 4. Scenario and scope

Use only the scenario established in the source artifacts: the value stream VS-01 to VS-06 and processes PRC-01 to PRC-06, which follow the six epics:

- prepare batch (VS-01, epic-01);
- map data and resolve context (VS-02, epic-02);
- validate and simulate (VS-03, epic-03);
- process asynchronously and partially activate (VS-04, epic-04);
- remediate exceptions (VS-05, epic-05), with the revalidation loop to VS-03 for corrected records only;
- review results and history (VS-06, epic-06);
- the VSB-01 boundary to the first live payroll run (DEC-021).

Do not invent a client, jurisdiction, statutory regime, segment, delivery surface, source system, provider, deployed system, data store or interface. Migration of historical payroll data, such as prior pay runs and year-to-date balances, is out of scope.

The architecture is logical and technology-neutral. Do not select vendors, products, platforms, databases, protocols, hosting, deployment models, API styles, models or middleware. The Google Cloud stack in tech-stack.md and docs/solution-architecture.svg is a physical proposal and must not be used as evidence for this analysis.

## 5. Prior artifacts to inspect

Inspect the actual current source files, not chat summaries or docs/project-recap.md alone:

- Problem statement.md (verified source for the problem, bottlenecks, impact and the three target metrics), the business architecture blueprint file, product-backlog.md, epic-01 to epic-06 and requirements-document-map.md.
- Task 01: BIZ-001 to BIZ-008 in docs/business, in particular BIZ-004 (objectives and KPI catalogue, KPI-001 to KPI-022), BIZ-005 (assumptions, constraints, risks and decisions) and BIZ-007 (AI opportunity assessment, AI-001 to AI-009, AIB-001 to AIB-012).
- Task 02: ARC-001 to ARC-007 in docs/architecture, including the capability map (CAP-001 to CAP-038), value stream, traceability matrix, ownership and proposed changes (PCR items).
- Task 03 Part 1: OPS-002, OPS-003 and OPS-009 in docs/operations (processes, steps, decision points, decision rights, exceptions EXC-01 to EXC-23 and human review pathways). Task 03 Part 2 has not been run; there is no OPS-001 or OPS-004 to OPS-008.
- Task 04.1: docs/solution/SOL-001-architecture-requirements-assessment.md.
- Task 04.2: docs/solution/SOL-002-enterprise-architecture-view.md.
- Task 04.3: docs/solution/SOL-003-solution-architecture-blueprint.md, version 0.2.
- Task 04.4: docs/solution/SOL-004-integration-architecture.md, version 0.2.
- Task 04.5: docs/solution/SOL-005-data-flows.md, version 0.2, including section 2.4 (Task 04.5 review decisions).
- Task 04.6: docs/solution/SOL-006-architecture-diagrams.md, version 0.1, including its carry-forward register and validation findings.
- The Task 4 learning guide (docs/learning/Task4_part4_Enterprise_and_Solution_Architecture_Learning_Guide.docx.md), section 14, handover to Task 5.

If an artifact cannot be found, report it as unavailable; do not reconstruct its contents from memory or assume a later version. Task 04.7 (Architecture Review) has not been run; record this as a limitation. Identify stale duplicates and record source versions and dates where available.

## 6. Architecture and control baselines to preserve

Verify these against the actual source artifacts before relying on them. They are carry-forward context, not permission to alter source records.

### 6.1 Capability and solution anchors

- CAP-001 to CAP-038 (ARC-001), with CAP-008 and CAP-009 as proposed additions awaiting acceptance (PCR-010).
- LL-01 to LL-10 logical layers and LBB-01 to LBB-16 logical building blocks (SOL-003), with their qualifications, for example LBB-11 as the only AI mediator, LBB-12 optional AI suggestion and LBB-15 measurement pending DEC-023.
- AR-01 to AR-11 architecture requirements (SOL-001).
- IC-01 to IC-16 information concepts (SOL-002 section 4.2, SOL-005), using their exact names. Do not invent fields, schemas, owners, classifications or retention periods. The unnamed concepts in SOL-005 remain G.
- XC-P01 to XC-P11 external capabilities (SOL-002), which are modelled capabilities, not proof of deployed systems or interfaces. Preserve the non-replacement constraints for the payroll engine (XC-P02, OOS-002), the statutory engines (XC-P03, AIB-011) and the client HR information system (XC-P06, OOS-003).

### 6.2 Integration relationships and data flows

Preserve the twelve SOL-004 relationships, I-1 to I-9 and IX-01 to IX-03, with their qualifications: I-2 is conditional; I-3 commits once per eligible record and holds an unknown outcome for a person; I-4 input is untrusted; I-7 exists only if a provider exists; I-8 is a boundary only; I-9 is optional; IX-01 has no default approval; IX-03's hold rule is P only. Preserve the unmodelled routes in SOL-004 section 6.12.

Preserve DF-01 to DF-27 (established flows), DF-C1 to DF-C6 (candidate or unresolved routes) and TV-01 to TV-32 (transformation and validation operations) from SOL-005.

Do not infer that a dependency proves an information exchange, interface, direction, protocol or deployed system.

### 6.3 AI and automation boundaries

Preserve AIB-001 to AIB-012 exactly as worded in BIZ-007. They are "W, binding on approval"; AIB-005 and AIB-006 remain pending security confirmation (PCR-013). In particular:

- AI only suggests. People approve. Deterministic rules and the statutory engines decide validity (AIB-002).
- Model confidence is never proof of correctness; it may only order or route items for human review (AIB-003).
- AI output must not bypass statutory rules, business policies, validation, authorisation or activation gates (AIB-004).
- AI receives no unrestricted access to payroll systems or personal data, and sensitive values such as tax identifiers and bank details are masked before any model call (AIB-005, AIB-006).
- Approval and activation stay within controlled workflows; AI cannot approve, activate or commit (AIB-007). Keep the difference between this text and the broader "no write path to any system of record", which is SOL-003's structural interpretation (DFF-07).
- The deciding person is recorded for high-impact decisions, and every AI suggestion and the human decision on it are recorded with the affected record and field (AIB-008, AIB-010). Do not overclaim universal audit coverage; recording scope remains open (DEC-008).
- Ambiguous or uncertain mappings are surfaced, never silently treated as correct (AIB-009).
- AI must not determine statutory rules or calculate payroll results (AIB-011).
- Core guided activation must work without AI; AI is optional and must not block delivery (AIB-012).

Validation errors isolate to the failing record. A bad record never blocks the whole batch, and corrected records are revalidated on their own. If source wording differs from this summary, preserve the source wording and report the difference.

## 7. Task 05 analysis

Organise the analysis into five work packages. These are analysis headings, not official repository task numbers.

### 5-A. Business rules and policy constraints

Start from BR-001 to BR-009, CON-001 to CON-008, the decision points and decision rights in OPS-002 and OPS-003, the exception catalogue EXC-01 to EXC-23 and the epic acceptance criteria. For each candidate rule capture:

- unique source ID and exact provenance;
- rule statement, distinguishing quotation from paraphrase;
- category only if supported;
- trigger or condition and action or outcome only if evidenced;
- process step (PRC, VS) and capability (CAP, LBB) mapping;
- applicable information concepts (IC);
- deterministic, statutory, policy or human-authority character;
- precedence relationship only if explicit;
- owner, approver, effective date, version, threshold, exception and escalation details, marking unknowns G or D;
- evidence class and qualification.

Do not invent statutory or tax rules, required employee fields, pay-code mappings, validation rules, issue severity (blocking, review or informational), batch pause or stop conditions, error-rate thresholds (CON-008), inheritance rules, approval limits, delegated authorities, retention periods, deadlines or regulatory obligations. Keep high-level controls at the level evidenced. Severity and stop conditions remain open (DEC-006); authoritative validation rules and the statutory engine remain open (DEC-015).

### 5-B. Analytics and decision-support requirements

Start from KPI-001 to KPI-022 in BIZ-004, the three target metrics, LBB-15 and the epic-06 scope. For each item capture:

- business question and decision context;
- measure name and definition if supplied;
- numerator, denominator, unit, population, cohort and time window if supplied;
- required information concepts and provenance;
- descriptive, diagnostic, predictive or prescriptive classification only if clear;
- baseline, target, threshold and tolerance only if evidenced;
- intended user, review cadence and limitations if evidenced;
- evidence class and gaps.

The target metrics are 65% faster activation, 75% fewer support touchpoints per 1,000 activations and a 99.8% first-time-right rate. State them only as targets; baselines, cohorts, observation windows and calculation rules are not agreed (DEC-005). Whether operational reporting against the target metrics is in scope remains open (DEC-023), and epic-06 excludes a general-purpose analytics or reporting product.

Candidate areas to investigate, not confirmed KPIs, may include activation cycle time, batch and record outcomes, validation and dry-run results, exception volumes by class, remediation and revalidation rework, queue and batch ageing, support touchpoints, first-time-right outcomes and AI suggestion acceptance or override. Do not invent targets, baselines, service levels, volumes, thresholds or data availability, and do not treat illustrative measures as approved metrics.

### 5-C. AI use-case assessment

Start from AI-001 to AI-009 in BIZ-007, including their recorded status and any rejection reasons, LBB-11 and LBB-12, and DEC-014. For each candidate use case capture:

- business need and process location (VS, PRC, epic);
- candidate AI task, such as mapping suggestion, classification, summarisation, discrepancy or error explanation, or drafting;
- input concepts, provenance and trust level, treating client-supplied source data as untrusted;
- output and whether it is advisory, explanatory or draft-only;
- deterministic and statutory checks that remain outside AI;
- human review and decision authority;
- failure modes, uncertainty handling, escalation and the manual path required by AIB-012;
- privacy, masking, access, audit, retention, bias, explainability and model-risk questions where relevant;
- evidence class, rationale and approvals or gaps.

Do not assume technical possibility equals approval. Do not propose AI that approves, rejects or activates records, decides validity, determines statutory rules, calculates payroll results, applies bulk fixes, changes sensitive compensation, tax, identity or banking values without authorised review, or writes directly to any system of record. Whether mapping suggestions are deterministic, AI-assisted or combined, and any evaluation thresholds, remain open (DEC-014). Do not select a model, provider or platform.

### 5-D. Integrated decision framework

Describe distinct responsibilities and hand-offs among:

1. deterministic rules, approved policy and the statutory engines;
2. analytics and evidence;
3. AI assistance, reached only through LBB-11;
4. authorised human decisions;
5. deterministic workflow progression, including the dry-run gate, the activation approval gate and the commit through I-3.

For each decision point identify the triggering process context; evidence and source concepts; rule evaluation only if sourced; analytical contribution; AI contribution and limitation; human authority and the unresolved approval matrix; outcome categories only where sourced, such as record isolated (EXC-12), record unresolved (EXC-16, EXC-21), batch stopped (EXC-13), batch abandoned (EXC-20) and approval not given (EXC-19); the workflow gate and downstream dependency; the recording obligation; and failure, exception and fallback behaviour (FS-01 to FS-14).

Do not imply that analytics or AI has decision authority. Do not invent an approval matrix; role permissions and approvals remain open (DEC-007). The dry-run gate is conditional (DEC-006, DEC-016, Q-06), whether a corrected record repeats the dry run is open (Q-07), and retry and recovery behaviour is open (DEC-017). A conceptual sequence may be used, but label it P unless the source establishes it. Do not collapse these mechanisms into one "AI decision" step.

### 5-E. Traceability and readiness

Map rule, analytics and AI items to:

- problem statement bottlenecks (BP, BN), objectives and stakeholder needs (STK);
- value stream stages, processes and decision points (VS, PRC, EXC);
- capability IDs (CAP);
- IC-01 to IC-16;
- AR-01 to AR-11, LL-01 to LL-10 and LBB-01 to LBB-16;
- I-1 to I-9, IX-01 to IX-03 and DF identifiers;
- AIB-001 to AIB-012;
- epics and backlog items;
- decisions, open questions and dependencies.

Create a mapping only when evidence supports it; otherwise mark it G or P and explain why. Identify candidate Task 06 inputs, but do not author structured specifications, schemas, UISpec contracts or repository artifacts.

## 8. Decisions and gaps to check

Verify the current source status in BIZ-005 and later artifacts, and preserve where applicable:

- DEC-001 statutory jurisdiction for the first release;
- DEC-002 initial customer segment;
- DEC-003 delivery surface;
- DEC-004 source-system, statutory-data and verification providers;
- DEC-005 KPI baselines, cohorts, windows and calculation rules;
- DEC-006 issue severity and batch pause or stop conditions;
- DEC-007 role permissions and approvals;
- DEC-008 recording, visibility, retention and export;
- DEC-009 to DEC-013 input formats, activation context, resume or abandon, source fields and pay-code mappings, and inheritance;
- DEC-014 deterministic or AI-assisted mapping suggestions and evaluation thresholds;
- DEC-015 authoritative validation rules and statutory engine;
- DEC-016 dry-run scope and limitations;
- DEC-017 retry and recovery;
- DEC-018 to DEC-020 user controls during processing, bulk remediation and errors without a safe recommendation;
- DEC-021 hand-off to the first live payroll run;
- DEC-022 technology stack (decided as a proposal, not a constraint);
- DEC-023 operational reporting against the target metrics;
- Q-01 to Q-10, AD-01 to AD-03, DEP-001 to DEP-009 and PCR-013.

This list is not proof that each item is unchanged or applicable. Verify the current source of truth and report status differences with provenance, including any register that disagrees with a recorded review decision.

Preserve the unresolved findings: SAF-01 to SAF-12 (SOL-003), IAF-01 to IAF-10 (SOL-004), DFF items still open in SOL-005, and DGF-01 to DGF-06 and the carry-forward register in SOL-006, as each source records their status.

## 9. Required report structure

Return a comprehensive report in the Claude Code response only. Do not create a repository file.

1. Executive summary
2. Authorisation and read-only compliance statement
3. Sources inspected and limitations
4. Evidence classification method
5. Business rule and policy constraint register
6. Analytics requirement and measure register
7. AI use-case register and boundary assessment
8. Integrated decision interaction framework
9. Decision-rights and human-oversight matrix
10. Traceability matrix
11. Security, privacy, governance and operational considerations
12. Assumptions (A), information gaps (G), decisions (D) and local proposals (P)
13. Source conflicts and reconciliation issues
14. Task 04.5 and Task 04.6 carry-forward findings
15. Quality review and acceptance checklist
16. Task 06 handover recommendations, in priority order

Use stable report-local row identifiers only, such as T5-R-01, T5-AN-01 and T5-AI-01, and label them as report-local, not repository IDs. Do not create permanent IDs or imply approval.

Follow the repository writing style: professional, concise, active voice, no emojis, plain prose with simple headings, no bold or italics. Open with a summary of one or two sentences, and order recommendations by priority, highest first.

## 10. Quality and consistency checks

Before concluding:

- Verify every material statement against its cited source.
- Preserve original identifiers and evidence statuses.
- Ensure no A, G or P item is promoted to W or C.
- Ensure no unsupported statutory rule, validation rule, threshold, KPI baseline or target, regulatory requirement or technology selection is introduced.
- Ensure analytics are decision support, not authority.
- Ensure AI remains advisory, reached only through LBB-11, and cannot bypass deterministic controls, statutory engines or human decisions.
- Ensure activation is gated by the required validation and approvals through the deterministic workflow.
- Ensure no AI write to any system of record is implied.
- Ensure validation errors isolate to the failing record and corrected records are revalidated on their own.
- Check AIB-001 to AIB-012 consistency with BIZ-007.
- Check CAP, IC, AR, LL, LBB, XC-P, I, IX, DF, BR, CON, EXC, DEC, Q, DEP and AI references for exact spelling and status.
- Check that SOL-004 dependencies are not presented as confirmed exchanges.
- Keep the Task 04.5 and Task 04.6 unresolved findings visible.
- Claim Mermaid or source validation only if actually performed; do not claim rendering if it was not performed.
- Confirm that no files, settings, dependencies or Git state were changed.

## 11. Stop conditions

Stop and report rather than guess if:

- CLAUDE.md or another governing instruction prohibits inspection;
- authorisation is unclear or appears to have changed;
- source artifacts are missing or conflicting so that reliable conclusions cannot be reached;
- a command would modify repository state;
- a step requires implementation, dependency installation, external service access or a Git change.

## 12. Final response

Conclude with:

- what was established from evidence;
- what remains A, G, D or P;
- material contradictions and unresolved questions;
- whether the analysis is internally consistent;
- explicit confirmation that the work remained read-only;
- concise candidate inputs for Task 06.

State clearly:

"Task 05 analysis is a learning output and working proposal only. It is not formal approval, an approved baseline, or authorisation to modify repository artifacts or begin Task 06 implementation."

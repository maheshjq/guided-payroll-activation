# Task 04.5: Data Flows

## Complete Working Analysis Prompt

### Role

Act as a Senior Data Architect and Enterprise Information Architect experienced in payroll and workforce-management systems, bulk data intake and validation, logical data-flow modelling, enterprise architecture, information governance and AI-native solution design.

### Project

Guided Payroll Activation: bulk guided activation of employee profiles in a payroll management system during enterprise onboarding, tenant provisioning or organisational restructuring.

### Task

Task 04.5, Data Flows.

### Roadmap definition

From the Task 4 learning guide (docs/learning/Task4_part4_Enterprise_and_Solution_Architecture_Learning_Guide.docx.md, section 6, activity 4.5): "Trace important information flows. Identify origin, destination, purpose, transformation or validation needs, dependencies and relevant security considerations."

### Expected output

Logical Data Flow Models, written to one new file: docs/solution/SOL-005-data-flows.md.

### Authority and non-negotiable governance

1. This is a Task 04 architecture learning and analysis activity. There is no separate authorisation record in this repository. The governing rules are CLAUDE.md, DEC-022 (the technology stack is a proposal, not a constraint), the scope exclusions in BIZ-008, and this prompt.
2. Permitted scope: read the repository, and write one new file, docs/solution/SOL-005-data-flows.md. Everything else is read-only.
3. Do not modify, delete, rename or move any existing file, including Problem statement.md, the BIZ, ARC and OPS artifacts, SOL-001 to SOL-004, tech-stack.md, the backlog, the epics and the SVG.
4. Do not create repository identifiers other than the output artifact SOL-005. Do not apply any proposed change (PCR, EPC, SPC or IPC items). Record any needed change as a proposed change, with a rationale, in SOL-005 only.
5. Do not run implementation, migrations, builds, deployments, service calls, live queries or any state-changing action. Do not change configuration, permissions, branches, hooks or settings.
6. Do not select a technology, vendor, product, platform, protocol, database, middleware, API style, gateway, hosting or deployment option. The Google Cloud stack in tech-stack.md and docs/solution-architecture.svg must not be used as a basis.
7. Do not claim formal approval, and do not treat AI output as human approval.
8. Follow CLAUDE.md. Stop and report any conflict or unclear authority.
9. Do not claim repository state or source inspection unless you actually checked it.
10. Do not commit, push or open a pull request.

### Evidence classifications

| Code | Meaning |
| :-- | :-- |
| C | Confirmed: a recorded human decision or binding constraint, such as DEC-022 as decided or a scope exclusion (OOS, CON) |
| W | Working baseline: content in the Task 01 to Task 03 Part 1 artifacts or SOL-001 to SOL-004, accepted for progression but proposed |
| A | Assumption: unvalidated, such as ASM-001 to ASM-014 or A-01 to A-07 |
| G | Information gap |
| D | Decision requiring approval: DEC items, Q-01 to Q-10, AD-01 to AD-03 |
| P | Proposed interpretation introduced in this analysis only |

Never promote A, G, D or P to W or C, and never promote W to C. Classify each material flow attribute separately, not just each flow. AIB-001 to AIB-012 are "W, binding on approval"; AIB-005 and AIB-006 remain pending security confirmation (PCR-013).

### Objective

Produce an evidence-led Task 04.5 analysis and Logical Data Flow Models that trace the important information concepts through the logical solution. For each, identify origin, destination, purpose, transformation and validation, dependencies and security considerations. Keep every unknown visible, and never present a dependency as an established movement of information.

### Required source inspection

Inspect the actual sources before modelling:

A. CLAUDE.md, README.md and the governance rules above.
B. Task 01: BIZ-001 to BIZ-008 in docs/business, including CON-001 to CON-008, RSK-001 to RSK-013, DEC-001 to DEC-023, DEP-001 to DEP-009, OQ-001 to OQ-012, AI-001 to AI-009 and AIB-001 to AIB-012.
C. Task 02: ARC-001 to ARC-007 in docs/architecture, including the information handled in ARC-006 section 8 and the business rules BR-001 to BR-009.
D. Task 03 Part 1: OPS-002, OPS-003 and OPS-009 in docs/operations, including process inputs, outputs, information used, controls, exceptions and the capability operations view. Task 03 Part 2 has not been run: there is no OPS-001 and no OPS-004 to OPS-008. Do not reconstruct them.
E. Task 04.1: docs/solution/SOL-001-architecture-requirements-assessment.md, including sections 7 and 8 (integrations and data) and G-01 to G-17.
F. Task 04.2: docs/solution/SOL-002-enterprise-architecture-view.md, especially section 4 (information concepts IC-01 to IC-16, data sources, stewardship, movement, classification, lineage, retention and residency).
G. Task 04.3: docs/solution/SOL-003-solution-architecture-blueprint.md, especially the building block catalogue, the information and data flow architecture and the failure scenarios.
H. Task 04.4: docs/solution/SOL-004-integration-architecture.md, especially sections 5, 6, 8 and 16.

SOL-001 to SOL-004 are version 0.1 drafts that have not been reviewed. No reconciled or corrected version exists. Use them as drafts.

If a source is missing, inaccessible, ambiguous or inconsistent, record its exact path and the limitation. Do not reconstruct it from memory, do not silently choose between conflicting statements, and do not treat a summary as source evidence.

### Baseline identifiers

Preserve exact identifiers and meanings. Repository identifiers: BN, BP, BO, KPI, STK, CAP, VS-01 to VS-06, VSB-01, PRC-01 to PRC-06 with their steps (S1, S2) and decision points (D1, D2), EXC-01 to EXC-23, BR-001 to BR-009, CON, OOS, AIB-001 to AIB-012, AI-001 to AI-009, DEC, DEP, OQ, ASM, Q, A, RSK, PCR, PA.

Assessment-local references from SOL-001 to SOL-004, which are not repository IDs: AR-01 to AR-11, XC-P01 to XC-P11, IC-01 to IC-16, I-1 to I-9, IX-01 to IX-03, SG-01 to SG-12, G-01 to G-17, AD-01 to AD-03, LBB-01 to LBB-16, LL-01 to LL-10, VP-01 to VP-12, FS-01 to FS-14, and the finding and change references (EAR, EPC, SAF, SPC, IAF, IPC).

Do not renumber, redefine or create repository identifiers. Any new reference, for example a local flow reference, must be labelled local to SOL-005.

Do not assume that:

- Every IC concept has a known producer, consumer, direction, content or lifecycle.
- Every logical dependency is an information exchange.
- Every LBB is a separate application, service, agent, container or data store.
- Every external capability (XC-P) is a verified deployed system.
- An IC concept name defines a payload or schema.
- A request or result category establishes a technical interface.
- A data-flow arrow establishes ordering, concurrency, transactionality or an operational guarantee.

### Task 04.4 relationship findings: must preserve

SOL-004 analyses twelve relationships. Verify each against SOL-004 section 6 and preserve its qualifications:

1. I-1, validation with the statutory engines (XC-P03). Findings return per record and field (PRC-03), so a finding on one record cannot change another record's status (BR-002). An unavailable engine and a rule that cannot be evaluated give a visible limitation, never a pass (FS-01, EXC-09). The authoritative engine is unknown (G-02, DEC-015).
2. I-2, non-committing dry run (XC-P03). It must have no live effect (BR-006). Partial or unavailable results show limitations (FS-02, EXC-10). Whether activation may proceed after a limited dry run is D (DEC-006, DEC-016, Q-06), so I-2 is conditional. Whether a corrected record repeats the dry run is Q-07.
3. I-3, per-record activation commit (XC-P01 or XC-P04). Once per eligible record, with eligibility and approval checked immediately before commit. One failure is isolated (FS-05, EXC-12). An unavailable commit pauses (FS-03). An unknown or partial outcome holds the record for a person's safe-retry check (FS-04, EXC-14, PRC-04 D3); never assume success or failure.
4. I-4, client source data intake (XC-P05). Everything arriving is untrusted (SG-08). File problems are separated from record problems (FS-06, EXC-01). Historical payroll content is out of scope (CON-007, OOS-001); how it is detected is G.
5. I-5 and I-6, pay-code catalogue (XC-P07) and entity hierarchy (XC-P08). Authoritative reads. When unavailable, affected mappings and assignments stay unresolved and visible, never guessed (FS-07, EXC-03, EXC-04, BR-004). AI-005 stays rejected. Authority rests on ASM-005 and ASM-010.
6. I-7, verification or statutory-data providers (XC-P09). Used only if a provider exists and is governed (SG-12, DEC-004). No provider is assumed.
7. I-8, hand-off to the first live payroll. Boundary only, not designed (OOS-002, DEC-021).
8. I-9, outcome measurement. Optional; its unavailability never affects activation (DEC-023). Sources unidentified (ASM-011).
9. IX-01, approval authority. No default approval. When the authority is unavailable or undefined, records stay eligible but not activated (FS-11, EXC-18, EXC-19). No approval matrix or separation-of-duties rule is assumed (DEC-007, Q-01).
10. IX-02, identity provider (XC-P10). No access without authentication. The identity source and role model are G (G-13, G-14).
11. IX-03, record-keeping or audit facility. Holding an action whose evidence cannot be recorded is P only (FS-14, SAF-08, SPC-05). Failure to record in LBB-14 and failure to supply evidence to IX-03 are distinct cases; the second is G (DEC-008).

Unmodelled routes from SOL-004 section 6.12 (user notification, suspected fraud or risk indicators EXC-22 and Q-09, disputes EXC-23 and Q-10, unresolved tax finding escalation Q-03) remain G. Do not add them as confirmed flows. The questions in SOL-004 section 6.13 (XC-P06 as a direct source, XC-P11 as a relationship, the AI model location IAF-06) remain open.

### Known information-direction findings

Verify these against SOL-004 section 8 and preserve them:

- IC-01 employee identity, IC-02 compensation and IC-03 tax withholding: in through I-4; out through I-1 and I-2; IC-01 also out through I-3.
- IC-04 banking data: in through I-4; out through I-1, and through I-7 only if a provider exists (G).
- IC-05 benefit data: in through I-4; out through I-1.
- IC-06 pay-code reference: in through I-5 (A, ASM-010).
- IC-07 entity data and hierarchy: in through I-6, and through I-4 for client entities (A, ASM-005).
- IC-11 findings and dry-run results with limitations: in through I-1 and I-2; an I-7 result is P.
- IC-12 per-record activation outcome: in through I-3.
- IC-14 approvals with the deciding person: through IX-01 (proposed, PCR-010).
- IC-15 activation history, AI suggestions and decisions: out through IX-03; its scope is D (DEC-008).
- IC-16 outcome measures: internal, produced from I-9 inputs (D, DEC-023).
- IC-08, IC-09, IC-10 and IC-13 stay internal; that IC-09 and IC-10 shape what leaves through I-1 to I-3 is P.
- Unnamed concepts, all G: the eligible profile (I-3), the activated cohort (I-8), operational and support data (I-9), the decision request (IX-01), identity and role attributes (IX-02), statutory data from providers (I-7).
- No historical payroll data moves in any direction (CON-007).

Do not infer other directions from these examples. Inspect all sixteen IC definitions.

### AI and control invariants

Preserve AIB-001 to AIB-012 exactly. In particular:

- AI only suggests; people approve; deterministic rules and the statutory engines decide validity (AIB-002).
- Model confidence only orders or routes work for review (AIB-003).
- AI output never bypasses validation, authorisation or activation gates (AIB-004).
- AI receives only the inputs a suggestion needs, with sensitive values such as tax identifiers and bank details masked first (AIB-005, AIB-006).
- AI cannot approve, activate or commit, and has no write path to XC-P01 to XC-P04 or to any system of record (AIB-007).
- Every AI suggestion and the human decision on it are recorded (AIB-010).
- AI never determines statutory rules or calculates payroll results (AIB-011).
- Core activation works without AI (AIB-012).
- Only AI-001 to AI-004 may appear. LBB-12 is reached only through LBB-11, which masks inputs and records contributions. Where a model runs is G (IAF-06).

Preserve human review and reserved human decisions as OPS-002 defines them, record isolation (CON-003, BR-002), surfacing of ambiguity (BR-004), revalidation of corrected records only (BR-005), and role-based access to sensitive detail (BR-009). Approvals and the deciding person (IC-14) must stay distinct from AI contribution records within IC-15.

### Phase 1: Evidence extraction

1. Create a source register listing each inspected source, its exact path, version and date, the sections and IDs used, and its inspection status.
2. Extract the complete IC-01 to IC-16 catalogue exactly, including descriptions, sensitivity or classification statements, stewardship statements and provenance. Missing attributes remain G.
3. Extract LBB-01 to LBB-16 responsibilities and the AR-01 to AR-11 anchors.
4. Extract process evidence from OPS-002 for information capture, creation, mapping, validation, simulation, use, disclosure, handoff, decision, correction, retention and disposal.
5. Extract controls (BR, SG, CON), AI rules, decisions, gaps, exceptions (EXC) and failure scenarios (FS).
6. Cite every material statement to its source.

### Phase 2: Information flow inventory

For each material or candidate flow, record:

- Local flow reference (local to SOL-005).
- IC IDs and exact concept names.
- Purpose.
- Origin: actor, process step, logical producer (LBB) or external capability (XC-P), distinguished.
- Destination: actor, process step, logical consumer (LBB) or external capability (XC-P), distinguished.
- Direction: inbound, outbound, internal, bidirectional or unknown, with evidence.
- Trigger, process step or event, if supported.
- Content or data elements, only if explicitly evidenced.
- Transformation, mapping, enrichment or aggregation, if supported.
- Validation, matching or quality checks, if supported.
- Provenance and source-linkage needs, if supported (for example the effective value and its source after entity inheritance).
- Dependencies, with CAP, AR, LBB, VS, PRC and relationship (I, IX) references.
- Security, privacy, access, integrity and governance considerations.
- Retention and residency implications, with DEC, DEP and G references.
- Failure and exception behaviour (FS, EXC) and its status.
- Evidence status for each material attribute.
- Exact source provenance.
- Open question or human decision.

Do not present an unknown flow as established. Label candidate and unresolved rows explicitly, and keep them G.

### Phase 3: Producer and consumer matrix

For each IC concept, show its exact definition, supported producer, supported consumer, internal LBBs, external relationship if any, direction status, evidence references and gaps. Do not infer data ownership from who produces or consumes it.

### Phase 4: Transformation and validation register

Identify only source-supported operations, for example structural inspection of an input, mapping a source field or pay code, resolving inherited entity settings, the validation checks, severity classification, dry-run simulation, correction and bulk fix, and revalidation. For each, show the IC concepts, process and step, purpose, inputs and outputs, governing rule or control, whether it is deterministic, AI-supported or human where stated, provenance needs, exception route, status and source. Missing details remain G.

### Phase 5: Logical data-flow models

Select a small, coherent set of views based on the evidence, and explain the selection. Candidate views:

A. End-to-end information lifecycle across VS-01 to VS-06, the revalidation loop and the VSB-01 boundary.
B. Intake, structural inspection and mapping (I-4, I-5, I-6), with untrusted input and surfaced ambiguity.
C. Validation and dry run with the statutory engines (I-1, I-2), with the dry run shown as conditional.
D. Findings, remediation, correction and revalidation of corrected records only.
E. Approval and per-record activation commit (IX-01, I-3), with no assumed order beyond what OPS-002 states, and the VSB-01 boundary.
F. AI suggestion through LBB-11 and LBB-12, with masking, the advisory output and the recorded human decision; P mechanisms clearly marked.
G. Access control, history and evidence retention (IX-02, IX-03), shown unresolved where movement is not established.
H. Exception and failure paths supported by FS-01 to FS-14 and the related EXC items.

Use Mermaid source compatible with Mermaid 8.8.0, with a legend for each diagram. Label "direction G", "candidate input only", "dependency only", "P proposal" and "system exchange not evidenced" where they apply.

Never imply: a direct AI path to validation, approval, commit or a system of record; a default approval; an outcome after an unknown commit; repetition of the dry run for corrected records; a confirmed I-7 provider; a designed I-8 hand-off; a confirmed IX-03 hold rule; or any of the unmodelled routes as an established flow. An arrow shows only what the evidence supports.

### Phase 6: Security, privacy and governance

Assess only supported evidence: sensitivity (kept as unvalidated statements), access and least privilege (SG-01, SG-02, BR-009), untrusted input (SG-08), masking before model calls (SG-06, AIB-006, pending confirmation), provenance and integrity, decision and AI contribution recording (SG-09, SG-10, AIB-010), retention (SG-12, DEC-008) and external provider governance (SG-12).

Do not invent encryption, key management, masking techniques, tokenisation, data loss prevention, retention periods, residency, privacy notices or legal conclusions. Assess whether DEC-001 (jurisdiction and therefore residency) applies to each flow; do not resolve it or infer a location. No regulatory or statutory compliance may be claimed (CON-005, OQ-002).

### Phase 7: Lifecycle and failure

Trace capture, use, update, correction, disclosure, evidence, decision, retention and disposal only where evidenced. Preserve the meanings and statuses of FS-01 to FS-14 and the related EXC items. Unknown retries, timeouts, compensation, rollback, deletion, recovery and recovery objectives remain G; DEC-017 governs retry behaviour and is open. Do not invent error-rate thresholds (CON-008) or service levels.

### Phase 8: Traceability and quality

Cross-check IC-01 to IC-16, LBB-01 to LBB-16, AR-01 to AR-11, CAP, VS, PRC, all twelve relationships (I-1 to I-9, IX-01 to IX-03), BR, SG, CON, AIB-001 to AIB-012, FS-01 to FS-14, EXC, DEC, DEP, Q, AD and G items, and assumptions. Report omissions, duplicates, inconsistencies and unsupported statements. Do not silently correct them.

Validate Mermaid syntax to the extent tools allow. If the Mermaid CLI is available, render the diagrams to check them; keep rendered images and helper scripts in the session scratchpad and install nothing beyond what npx fetches for that check. Distinguish reading from rendering, and never claim a diagram rendered without evidence.

### Required output structure

Write SOL-005 with this document control block at the top:

- Artifact: SOL-005
- Task: Task 04, activity 4.5 (Data Flows)
- Version: 0.1
- Status: DRAFT. Working analysis. Ready for human review. Nothing has been approved.
- Approval record: None.

Title it "Task 04.5, Data Flows: Working Analysis", and present:

1. Executive Summary.
2. Scope, Governance, Sources and Evidence Method.
3. Information Concept Catalogue, IC-01 to IC-16.
4. Information Flow Inventory.
5. Producer and Consumer Matrix.
6. Transformation and Validation Register.
7. Logical Data-Flow Models and Mermaid Source.
8. External Relationship and Data-Dependency Analysis, all twelve relationships.
9. Security, Privacy and Information Governance.
10. Information Lifecycle, Retention and Residency.
11. Failure and Exception Data-Flow Analysis, FS-01 to FS-14.
12. Traceability Matrix.
13. Assumptions, Proposed Interpretations, Decisions, Dependencies and Gaps.
14. Quality and Consistency Review.
15. Recommendations for Human Review.
16. Handover to Task 04.6, Architecture Diagrams.

Follow the repository writing style: professional, concise, active voice, no emojis, plain prose with simple headings, no bold or italics. Open with a summary of one or two sentences, and order recommendations by priority, highest first. State the three target metrics only as targets (DEC-005); do not invent figures, client names or proprietary data.

For the handover, the Task 4 learning guide (section 6, activity 4.6) names Task 04.6 Architecture Diagrams. Use only what that guide states about it.

### Acceptance criteria

- All sixteen IC concepts appear exactly once in the catalogue.
- Every flow direction is evidenced or explicitly G.
- Dependency direction is never confused with information direction.
- Origins, destinations and purpose are clear or explicitly unknown.
- Transformations and validations are source-backed, or marked G or P.
- All Task 04.4 relationship qualifications are preserved.
- Security and privacy considerations link to controls or to open gaps.
- No invented schema, field, source system, owner, data store, interface or technology.
- Retention and residency stay open where the baseline leaves them open.
- No human decision or AI boundary is weakened.
- The narrative, inventory, diagrams and traceability agree.
- Source limitations are disclosed.
- Only SOL-005 was created, and nothing was committed.

### Final governance statement

End with a table confirming:

- Status: Task 04.5 working data-flow analysis.
- Authority: Task 04 working analysis under CLAUDE.md and DEC-022; no separate authorisation record exists.
- Formal human approval: Not obtained.
- Repository modifications: One new file, SOL-005. No existing file changed.
- Implementation and deployment: Not performed.
- Technology, vendor, protocol, database or hosting selection: None.
- Physical data architecture and schema design: Not defined.
- Open decisions and gaps: Explicitly retained.
- Next activity: Task 04.6, Architecture Diagrams, subject to human review.

Do not make the models appear more complete than the evidence permits. Preserve exact identifiers, provenance and the C, W, A, G, D and P classifications. Human review is required before any content is treated as approved.

Complete the analysis, present SOL-005 and the validation evidence, and STOP. Wait for explicit human approval before Task 04.6.

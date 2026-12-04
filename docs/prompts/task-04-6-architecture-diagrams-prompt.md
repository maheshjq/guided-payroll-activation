# Task 04.6: Architecture Diagrams

## Consolidation and Validation

### Objective

Conduct Task 04.6 of the Guided Payroll Activation architecture work.

Produce a coherent, evidence-traceable architecture diagram pack for the Guided Payroll Activation solution: bulk guided activation of employee profiles in a payroll management system during enterprise onboarding, tenant provisioning or organisational restructuring.

The purpose is to communicate the architecture developed in Tasks 04.1 to 04.5 through consistent logical architecture diagrams. The Task 4 learning guide (docs/learning/Task4_part4_Enterprise_and_Solution_Architecture_Learning_Guide.docx.md, section 6, activity 4.6) defines this activity: "Create diagrams for enterprise context, solution components, interactions, integrations and end-to-end data movement. Keep labels consistent with the written architecture." Expected output: an architecture diagram set.

### Governance and execution boundaries

1. Operate within CLAUDE.md, DEC-022 (the technology stack is a proposal, not a constraint), the scope exclusions in BIZ-008 and this prompt. There is no separate authorisation record in this repository.
2. Permitted scope: read the repository, and write one new file, docs/solution/SOL-006-architecture-diagrams.md. Everything else is read-only.
3. Do not modify, delete, rename or move any existing file, including the BIZ, ARC and OPS artifacts, SOL-001 to SOL-005, tech-stack.md, docs/solution-architecture.svg and any existing diagram file.
4. Do not create repository identifiers other than the output artifact SOL-006. Do not apply any proposed change (PCR, EPC, SPC, IPC or DPC items). Record any needed change as a proposed change, with a rationale, in SOL-006 only.
5. Do not install dependencies or tools. If the Mermaid CLI is already available, or can be run through npx without adding anything to the repository, you may use it to render the diagrams; keep rendered images and helper scripts in the session scratchpad. If a tool is blocked, report it and do not work around it.
6. Do not select technologies, products, vendors, protocols, databases, hosting or deployment platforms. The Google Cloud stack in tech-stack.md and docs/solution-architecture.svg is a physical proposal and must not be used as the basis of any diagram.
7. Do not claim formal approval of any Task 04 artifact.
8. Do not commit, push or open a pull request.

### Source material

Inspect the relevant source artifacts:

- Problem statement.md, the business architecture blueprint file, product-backlog.md and the epic files.
- Task 01: BIZ-001 to BIZ-008 in docs/business.
- Task 02: ARC-001 to ARC-007 in docs/architecture, including the capability map and the value stream.
- Task 03 Part 1: OPS-002, OPS-003 and OPS-009 in docs/operations (processes, steps, decision rights, exceptions and the capability operations view). Task 03 Part 2 has not been run; there is no OPS-001 or OPS-004 to OPS-008.
- Task 04.1: docs/solution/SOL-001-architecture-requirements-assessment.md.
- Task 04.2: docs/solution/SOL-002-enterprise-architecture-view.md.
- Task 04.3: docs/solution/SOL-003-solution-architecture-blueprint.md, version 0.2.
- Task 04.4: docs/solution/SOL-004-integration-architecture.md, version 0.2.
- Task 04.5: docs/solution/SOL-005-data-flows.md, version 0.2, including section 2.4 (decisions recorded in the Task 04.5 review) and section 16 (handover to this task).

SOL-003 to SOL-005 version 0.2 were accepted as working drafts in the Task 04.5 review; SOL-001 and SOL-002 remain unreviewed drafts. None is formally approved. Where an expected source is unavailable, record the limitation instead of reconstructing it from memory.

### Evidence classification

| Code | Meaning |
| :-- | :-- |
| C | Confirmed: a recorded human decision or binding constraint, such as DEC-022 as decided in the Task 04.5 review, or a scope exclusion (OOS, CON) |
| W | Working baseline: content in the Task 01 to Task 03 Part 1 artifacts or SOL-001 to SOL-005, accepted for progression but proposed |
| A | Assumption, such as ASM-001 to ASM-014, A-01 to A-07, or the AD-02 working assumption recorded in the Task 04.5 review |
| G | Information gap |
| D | Decision requiring approval: DEC items, Q-01 to Q-10, AD-01 to AD-03 |
| P | Proposed interpretation introduced in an analysis only |

Never promote A, G, D or P to W or C. AIB-001 to AIB-012 are "W, binding on approval"; AIB-005 and AIB-006 remain pending security confirmation (PCR-013).

### Identifiers to preserve

Repository identifiers: CAP-001 to CAP-038, VS-01 to VS-06, VSB-01, PRC-01 to PRC-06 with their steps and decision points, EXC-01 to EXC-23, BR-001 to BR-009, CON-001 to CON-008, OOS, AIB-001 to AIB-012, AI-001 to AI-009, STK, DEC, DEP, Q, A, ASM.

Assessment-local references, which are not repository IDs: AR-01 to AR-11, XC-P01 to XC-P11, IC-01 to IC-16, I-1 to I-9, IX-01 to IX-03, SG-01 to SG-12, G-01 to G-17, AD-01 to AD-03 (SOL-001 and SOL-002); LBB-01 to LBB-16, LL-01 to LL-10, VP-01 to VP-12, FS-01 to FS-14 (SOL-003); DF-01 to DF-27, DF-C1 to DF-C6, TV-01 to TV-32 (SOL-005); and the finding and change references SAF, SPC, IAF, IPC, DFF and DPC.

Do not renumber or redefine them. Label any new reference as local to SOL-006.

### Required diagram pack

Produce the following eight logical architecture diagrams.

#### Diagram 1, Overall Enterprise Architecture

Show the enterprise context: client users (STK-001, STK-002) and reviewers (STK-006), client source data (XC-P05), the solution boundary, the logical solution layers (LL-01 to LL-10), the external capabilities XC-P01 to XC-P11 and the major governance boundaries.

Preserve the non-replacement constraints: the payroll engine (XC-P02, OOS-002), the statutory engines (XC-P03, AIB-011) and the client HR information system (XC-P06, OOS-003). Show the relationship with the payroll management system (XC-P01) as open under AD-01: either both options, or a boundary marked D.

#### Diagram 2, Layered Solution Architecture

Show the logical layers LL-01 to LL-10, the building blocks LBB-01 to LBB-16 placed in them, their responsibilities, and the cross-cutting capabilities (approval and authority, access and data protection, AI advisory mediation, history and evidence). Preserve the layer and LBB identifiers from SOL-003. Keep visible any LBB or layer that SOL-003 marks as proposed, optional or conditional, for example LBB-12 optional AI suggestion and LBB-15 measurement pending DEC-023.

#### Diagram 3, Business Process and Decision Architecture

Show VS-01 to VS-06, the processes PRC-01 to PRC-06, the revalidation loop from VS-05 to VS-03 for corrected records only, and the VSB-01 boundary. Show deterministic controls, reserved human decisions, optional AI advisory steps, the activation approval gate, and the alternative outcomes: record isolated (EXC-12), record unresolved (EXC-16, EXC-21), batch stopped (EXC-13), batch abandoned (EXC-20) and approval not given (EXC-19).

Do not invent sequence or outcomes where the baseline is unresolved. The dry-run gate is conditional (DEC-006, DEC-016, Q-06), and whether a corrected record repeats the dry run is open (Q-07).

#### Diagram 4, Application and Component Architecture

Show the logical building blocks LBB-01 to LBB-16, their responsibilities and relationships, and their traceability to AR-01 to AR-11. Do not imply that logical building blocks are deployed applications or physical services.

#### Diagram 5, Information and Data Flow Architecture

Use the Task 04.5 information catalogue IC-01 to IC-16 and its evidence-based flow analysis.

Preserve:

- DF-01 to DF-27, the established logical flows.
- DF-C1 to DF-C6, the candidate or unresolved routes, which must not be drawn as established.
- TV-01 to TV-32, the transformation and validation operations.
- The distinction between evidenced, candidate and unresolved flows.

Do not invent payload fields, schemas, data stores, ownership or information direction. The eight unnamed concepts in SOL-005 remain G.

#### Diagram 6, Enterprise Integration Architecture

Show the external capabilities XC-P01 to XC-P11 and all twelve relationships from SOL-004: I-1 to I-9 and IX-01 to IX-03.

Preserve the distinction between:

- Evidenced information exchanges.
- Modelled dependencies.
- Candidate exchanges.
- Unresolved relationships, including the unmodelled routes in SOL-004 section 6.12 (user notification, suspected fraud or risk indicators, disputes, unresolved tax finding escalation).

Preserve the SOL-004 qualifications: I-2 is conditional; I-3 commits once per eligible record and holds an unknown outcome for a person; I-4 input is untrusted; I-7 exists only if a provider exists; I-8 is a boundary only; I-9 is optional; IX-01 has no default approval; IX-03's hold rule is P only. Do not represent a dependency as a confirmed interface.

#### Diagram 7, Security and Governance Architecture

Show AIB-001 to AIB-012, the security and governance principles SG-01 to SG-12, the business rules and constraints that act as controls (BR-001 to BR-009, CON-001 to CON-008), human decision rights, privacy considerations, audit and evidence requirements, and unresolved governance decisions (DEC-001, DEC-007, DEC-008, G-15, PCR-013).

Do not represent proposed controls as implemented. Keep the difference between the AIB-007 text ("AI cannot approve, activate or commit") and the broader "no write path to any system of record", which is SOL-003's structural interpretation (DFF-07).

#### Diagram 8, Operational Resilience Architecture

Show FS-01 to FS-14 and the related exceptions, and the failure-handling behaviour for each. Distinguish established behaviour from proposed handling and unresolved recovery requirements. Do not invent retries, rollback, compensation, recovery times, error-rate thresholds (CON-008) or service-level targets. Retry and recovery behaviour is open (DEC-017).

### Diagram quality requirements

For every diagram:

1. Provide a clear title and purpose.
2. Identify its architecture viewpoint.
3. Use consistent identifiers and terminology, including the exact IC names from SOL-002 section 4.2.
4. Preserve the solution boundary.
5. Label important relationships.
6. Distinguish information flows from dependencies.
7. Use explicit legends for C, W, A, G, D and P.
8. Avoid ambiguous arrows and unsupported sequencing.
9. Preserve human decision authority and deterministic workflow controls.
10. Keep AI advisory only, reached only through LBB-11, with no approval, validation, activation or system-of-record write authority.
11. Show unresolved matters visibly.
12. Provide Mermaid source compatible with Mermaid 8.8.0. If one diagram becomes too complex, split it into labelled sub-views rather than omitting relationships.

Never draw as established: any DF-C route; an I-7 return; I-8 as designed; an IX-03 hold rule; any AI edge beyond LBB-11; a default approval; an outcome after an unknown commit; or repetition of the dry run for corrected records.

### Cross-diagram consistency review

After preparing the eight diagrams, check:

- LBB identifiers and responsibilities across all views.
- AR-01 to AR-11 traceability against SOL-003.
- IC-01 to IC-16 consistency with SOL-005.
- XC-P01 to XC-P11 consistency.
- I-1 to I-9 and IX-01 to IX-03 consistency with SOL-004.
- VS-01 to VS-06, the loop and VSB-01 consistency with ARC-002 and OPS-002.
- AIB, SG, BR and CON governance consistency.
- Consistency with the SOL-005 producer and consumer evidence, including LBB-06 as the producer of IC-08 and IC-06 arriving through I-4 (Task 04.5 review).
- Consistency between the AI advisory boundary and deterministic processing.
- Consistency between failure handling and the architecture.

### Carry-forward register

Create a visible register for unresolved or conflicting information. At a minimum include:

- The open SOL-005 findings: DFF-02, DFF-04, DFF-05 and DFF-07 to DFF-12.
- The SOL-003 and SOL-004 findings still open: SAF-01 to SAF-12 and IAF-01 to IAF-10, as each source records their status.
- The proposed changes not yet applied: PCR-001 to PCR-016, EPC-01 to EPC-05, SPC-01 to SPC-06, IPC-01 to IPC-08 and DPC-01 to DPC-07.
- The structural decisions: AD-01, AD-02 (working assumption, A) and AD-03.
- DEC-001, DEC-006, DEC-007, DEC-008, DEC-015, DEC-016, DEC-017, DEC-021, DEC-023, and Q-01 to Q-10.
- Any inconsistency between the Task 04.5 review decisions and the repository, for example a register that still shows DEC-022 as OPEN.
- Other relevant Task 04.1 to 04.5 gaps and decisions found during inspection.

For each item, state its effect on the affected diagrams. Do not resolve these by assumption.

### Validation

Perform source-level validation of every Mermaid diagram. If a renderer is available under the boundaries above, render each diagram and report whether rendering was actually performed; otherwise state clearly that validation was source-level only.

Check for:

- Missing nodes or identifiers.
- Duplicate or inconsistent identifiers.
- Broken references.
- Contradictory arrows.
- Unsupported information flows.
- Misleading certainty in labels or styling.
- Inconsistent legends.
- Cross-diagram contradictions.

### Required output

Write docs/solution/SOL-006-architecture-diagrams.md, titled "Task 04.6, Architecture Diagrams: Working Analysis", with this document control block:

- Artifact: SOL-006
- Task: Task 04, activity 4.6 (Architecture Diagrams)
- Version: 0.1
- Status: DRAFT. Working analysis. Ready for human review. Nothing has been approved.
- Approval record: None.

Present:

1. Executive summary.
2. Sources inspected and limitations.
3. Eight Mermaid diagrams, each with its title, purpose, viewpoint and legend.
4. Diagram-to-source traceability matrix.
5. Cross-diagram consistency assessment.
6. Carry-forward issue register.
7. Validation findings.
8. Handover to Task 04.7, Architecture Review. The Task 4 learning guide (section 6, activity 4.7) names it; use only what that guide states about it.
9. Governance statement confirming that only SOL-006 was created, no existing file changed, nothing was committed, and no formal approval was made.

Follow the repository writing style: professional, concise, active voice, no emojis, plain prose with simple headings, no bold or italics. Open with a summary of one or two sentences, and order recommendations by priority, highest first. State the three target metrics only as targets (DEC-005).

The output is a learning artifact for review, not an approved architecture baseline. Complete the diagram pack, present SOL-006 and the validation evidence, and STOP. Wait for explicit human approval before Task 04.7.

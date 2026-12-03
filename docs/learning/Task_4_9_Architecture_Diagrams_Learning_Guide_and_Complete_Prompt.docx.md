**TASK 4.6**

# **Architecture Diagrams**

Learning Guide and Complete Claude Code Prompt

15-Task AI-Native Engineering Programme \| Phase 2: Solution Architecture and Model-Driven Specifications

# **Purpose and governance status**

This guide supports Task 4.6 — Architecture Diagrams: Consolidation and Validation. It explains how to consolidate the architecture developed through Tasks 4.1–4.5 into a coherent, evidence-traceable set of logical diagrams.

This is a learning artefact, not an approved architecture baseline. Follow the currently applicable authorization and repository governance. The supplied execution prompt defines read-only activity unless separate, explicit authorization permits otherwise.

# **Document contents**

* Part I — Learning guide and modelling principles  
* Part II — Required eight-diagram pack  
* Part III — Execution workflow, validation and Task 4.7 handover  
* Part IV — Complete prompt reproduced from the user's supplied instructions

# **Part I — Learning Guide**

## **1\. What Task 4.6 does**

Task 4.6 turns the architecture work from the preceding activities into a consistent visual communication pack. Task 4.1 establishes architecture requirements; Task 4.2 provides enterprise viewpoints; Task 4.3 defines the logical solution blueprint; Task 4.4 describes integration relationships; and Task 4.5 analyses information flows. Task 4.6 consolidates these perspectives without replacing their underlying catalogues, process models or evidence.

The diagrams should help architects, reviewers and stakeholders understand the solution boundary, logical responsibilities, business workflow, information movement, enterprise dependencies, governance controls and operational failure behaviour.

## **2\. Learning objectives**

* Explain the purpose and audience of each architecture viewpoint.  
* Translate source-backed architecture content into clear logical diagrams.  
* Preserve traceability to source identifiers and evidence classifications.  
* Distinguish information flows from capability dependencies.  
* Keep human decision rights and deterministic controls explicit.  
* Show AI as advisory, without independent approval, activation or systems-of-record write authority.  
* Identify uncertainty, conflicts and unresolved decisions rather than silently resolving them.  
* Validate Mermaid source and prepare a useful handover to Task 4.7.

## **3\. Position in the Task 4 roadmap**

| Subtask | Activity |
| :---- | :---- |
| **4.1** | Architecture Requirements Assessment |
| **4.2** | Enterprise Architecture View |
| **4.3** | Solution Architecture Blueprint |
| **4.4** | Integration Architecture |
| **4.5** | Data Flows |
| **4.6** | Architecture Diagrams — current activity |
| **4.7** | Architecture Review — next activity |

## **4\. Core modelling principles**

* **One viewpoint, one main question —** Avoid overloading a diagram with unrelated detail.  
* **Logical, not physical —** LBBs represent logical responsibilities; do not imply deployment, infrastructure or vendor products.  
* **Traceable, not invented —** Nodes, arrows and labels must be source-backed or explicitly marked as proposed, assumed, unknown or requiring a decision.  
* **Flows are not dependencies —** A dependency does not prove an interface, exchange, direction, API or payload.  
* **Human authority remains explicit —** Preserve human approvals, screening dispositions, exception resolution and escalation.  
* **AI remains advisory —** AI outputs inform people or deterministic processing; they do not independently approve, activate or write to systems of record.  
* **Uncertainty remains visible —** Do not remove gaps or style uncertain relationships as confirmed.  
* **Consistent notation —** Use stable identifiers, evidence labels, arrow semantics and legends across the pack.

## **5\. Evidence classification legend**

| Class | Meaning | How to treat it |
| :---- | :---- | :---- |
| **C** | Confirmed | Source-supported fact or constraint. |
| **W** | Working baseline | Working architectural/process baseline; not automatically formal approval. |
| **A** | Assumption | Assumed but not verified. |
| **G** | Information gap | Missing or unconfirmed information. |
| **D** | Decision requiring approval | Requires an authorized decision. |
| **P** | Proposed interpretation | Local proposal, not a baseline evidence class. |

# **Part II — Required Eight-Diagram Pack**

| Diagram | Viewpoint | Required content | Key caution |
| :---- | :---- | :---- | :---- |
| **1\. Overall Enterprise Architecture** | Enterprise context and solution boundary | Actors, solution boundary, logical layers, XC-01–XC-09, major governance boundaries. | Show where onboarding fits in the enterprise and which capabilities it depends on. Qualify capability existence and interface status. |
| **2\. Layered Solution Architecture** | Logical structure and responsibilities | Architecture layers, LBB-01–LBB-16, responsibilities and cross-cutting capabilities. | Preserve established layer and LBB identifiers. Keep LBB-16's proposed status visible where applicable. |
| **3\. Business Process and Decision Architecture** | Workflow, decisions and controls | VS-01–VS-08, deterministic controls, human decisions, AI advisory activities, escalation holds and alternative outcomes. | Do not invent sequence or outcomes where the source leaves them unresolved. |
| **4\. Application and Component Architecture** | Logical component responsibilities | LBB-01–LBB-16, relationships and traceability to SOL-01–SOL-19. | Do not imply that logical building blocks are deployed applications or physical services. |
| **5\. Information and Data Flow Architecture** | Information concepts and movement | INF-01–INF-22; DF-01–DF-23; DF-X01–DF-X11; DF-U01–DF-U13; LOCAL-TV-01–TV-40. | Separate evidenced, candidate and unresolved flows. Do not invent schemas, fields, stores, ownership or direction. |
| **6\. Enterprise Integration Architecture** | External capability relationships | XC-01–XC-09 and all eleven REL identifiers across ten relationship groups. | Distinguish evidenced exchanges, modelled dependencies, candidate exchanges and unresolved relationships. |
| **7\. Security and Governance Architecture** | Controls, privacy and decision rights | AIB-001–AIB-010, CTL controls, human authority, privacy, audit and governance decisions. | Do not depict proposed controls as implemented. Preserve the difference between input isolation and consent. |
| **8\. Operational Resilience Architecture** | Failure handling and continuity | IF-01–IF-12 and relevant failure-handling behaviour. | Distinguish established, proposed and unresolved behaviour. Do not invent retries, rollback, compensation, recovery times or SLAs. |

## **6\. Cross-diagram consistency checks**

* LBB identifiers and responsibilities are consistent across all views.  
* SOL-01–SOL-19 traceability matches the solution blueprint.  
* INF-01–INF-22 concepts and flow attribution remain consistent with Task 4.5.  
* XC-01–XC-09 and applicable REL identifiers retain their evidence qualifications.  
* VS-01–VS-08 stages and outcomes remain consistent.  
* AIB constraints, CTL controls and human decision rights remain consistent.  
* Task 4.5 producer/consumer evidence is not contradicted by arrows or implied sequence.  
* AI advisory boundaries remain separate from deterministic workflow progression and account establishment.  
* Failure behaviour does not imply unapproved recovery mechanisms.

## **7\. Carry-forward issues**

| Reference | Issue to preserve |
| :---- | :---- |
| **LOCAL-Q-01** | INF-14 timing versus the XC-01 establishment request. |
| **LOCAL-Q-03** | AIB-007 recording obligation versus missing step-level INF-16 outputs. |
| **LOCAL-Q-04 to Q-06 and Q-09** | Differences in LBB information attribution. |
| **LOCAL-Q-13** | PRC-01 step ordering and TOQ-012. |
| **LOCAL-Q-14** | XC-04 ownership discrepancy. |
| **Other Task 4.1–4.5 matters** | Carry forward other relevant gaps, assumptions, decisions and inconsistencies discovered during inspection. |

These items are not to be resolved by assumption. Show them in a carry-forward register and identify their impact on the affected diagrams.

## **8\. Recommended execution workflow**

1. Read repository governance instructions and establish the currently applicable authorization before acting.  
2. Locate and inspect the source artefacts and available Task 4.1–4.5 materials. Record unavailable sources.  
3. Create a source-to-diagram mapping before drawing; identify the source for each important node, edge, label and status.  
4. Prepare Diagrams 1–4 from enterprise, solution, process and component baselines.  
5. Prepare Diagrams 5–6 from information-flow and integration evidence, distinguishing exchanges from dependencies.  
6. Prepare Diagrams 7–8 from security, AI, governance, decision-right and failure-handling evidence.  
7. Run cross-diagram consistency checks and populate the carry-forward register.  
8. Validate Mermaid source. Use an existing renderer only if already available; do not install tools.  
9. Return the analysis and Mermaid source in the session response and prepare the Task 4.7 handover.

## **9\. Acceptance checklist**

☐ All eight diagrams are present and each has a clear purpose and viewpoint.

☐ Nodes and relationships are traceable or explicitly qualified as P, A, G or D.

☐ Evidence legends and arrow semantics are consistent.

☐ Dependencies are not presented as confirmed information exchanges without evidence.

☐ AI has no independent approval, activation or systems-of-record write authority.

☐ Human decision rights and deterministic establishment controls are preserved.

☐ Specified identifiers and carry-forward issues are accounted for.

☐ No unsupported technology, interface, schema, hosting or deployment decision is introduced.

☐ Mermaid validation scope and limitations are reported honestly.

☐ The Task 4.7 handover identifies open issues and review priorities.

## **10\. Task 4.7 handover**

The handover should include the eight-diagram pack, source-to-diagram traceability, cross-view consistency findings, validation results and carry-forward issue register. Task 4.7 should review architectural correctness, completeness, evidence discipline, governance compliance and unresolved decisions. Producing diagrams does not itself approve the architecture.

# **Part IV — Complete Claude Code Prompt**

The following is the complete prompt supplied for Task 4.6, reproduced without shortening its requirements. Use it in the governed workspace subject to current repository instructions and authorization.

**Task 4.6 — Architecture Diagrams: Consolidation and Validation**

**Objective**

Conduct Task 4.6 of the 15-task AI-Native Engineering programme.

Produce a coherent, evidence-traceable architecture diagram pack for the AI-Native Customer Onboarding solution for a licensed financial institution.

The purpose is to communicate the architecture developed through Tasks 4.1–4.5 using consistent logical architecture diagrams.

**Governance and execution boundaries**

10. Operate within the currently applicable authorization and repository governance.  
11. Treat this as a read-only learning activity unless a separate, explicit authorization permits otherwise.  
12. Do not create, edit, delete, rename or stage repository files.  
13. Do not perform Git commits, pushes or other repository mutations.  
14. Do not install dependencies or tools.  
15. Do not select technologies, products, vendors, protocols, databases, hosting or deployment platforms.  
16. Do not claim formal approval of any Task 4 artefact.  
17. Return the analysis and Mermaid source in the session response only.

**Source material**

Inspect the relevant source artefacts and available Task 4 working materials.

Use:

* Task 1 business and operational baseline.  
* Task 2 business architecture and capability catalogue.  
* Task 3 operational processes, rules, controls and decision rights.  
* Task 4.1 Architecture Requirements Assessment.  
* Task 4.2 Enterprise Architecture View.  
* Task 4.3 Solution Architecture Blueprint.  
* Task 4.4 Integration Architecture.  
* Task 4.5 Data Flows report supplied for this learning activity.

Do not assume that a prior draft or working report has received formal approval.

If an expected source is unavailable, record the limitation instead of reconstructing it from memory.

**Required diagram pack**

Produce the following eight logical architecture diagrams.

**Diagram 1 — Overall Enterprise Architecture**

Show the enterprise context, business actors, solution boundary, logical solution layers, external enterprise capabilities and major governance boundaries.

**Diagram 2 — Layered Solution Architecture**

Show the logical architecture layers, LBB-01–LBB-16, their responsibilities and the cross-cutting capabilities.

**Diagram 3 — Business Process and Decision Architecture**

Show VS-01–VS-08, business workflow, human decision points, deterministic controls, AI advisory activities, escalation holds and alternative outcomes.

**Diagram 4 — Application and Component Architecture**

Show the logical building blocks, their responsibilities, relationships and traceability to SOL-01–SOL-19.

Do not imply that logical building blocks are deployed applications or physical services.

**Diagram 5 — Information and Data Flow Architecture**

Use the Task 4.5 information catalogue INF-01–INF-22 and its evidence-based flow analysis.

Preserve:

* DF-01–DF-23.  
* DF-X01–DF-X11.  
* DF-U01–DF-U13.  
* LOCAL-TV-01–TV-40.  
* The distinction between evidenced, candidate and unresolved flows.

Do not invent payload fields, schemas, data stores, ownership or information direction.

**Diagram 6 — Enterprise Integration Architecture**

Show all nine external capabilities XC-01–XC-09 and all eleven REL identifiers across their ten relationship groups.

Preserve the distinction between:

* Evidenced information exchanges.  
* Modelled dependencies.  
* Candidate exchanges.  
* Unresolved integration relationships.

Do not represent a dependency as a confirmed interface.

**Diagram 7 — Security and Governance Architecture**

Show the applicable AIB-001–AIB-010 constraints, CTL controls, human decision rights, privacy considerations, audit requirements and unresolved governance decisions.

Do not represent proposed controls as implemented controls.

**Diagram 8 — Operational Resilience Architecture**

Show IF-01–IF-12 and relevant failure-handling behaviour.

Distinguish established behaviour from proposed handling and unresolved recovery requirements.

Do not invent retries, rollback, compensation, recovery times or service-level targets.

**Diagram quality requirements**

For every diagram:

18. Provide a clear title and purpose.  
19. Identify its architecture viewpoint.  
20. Use consistent identifiers and terminology.  
21. Preserve the solution boundary.  
22. Label important relationships.  
23. Distinguish information flows from dependencies.  
24. Use explicit legends for C, W, A, G, D and P.  
25. Avoid ambiguous arrows and unsupported sequencing.  
26. Preserve human decision authority and deterministic workflow controls.

10\. Ensure AI remains advisory and has no independent approval, activation or system-of-record write authority.

11\. Identify unresolved matters visibly.

12\. Provide Mermaid source for each diagram.

**Cross-diagram consistency review**

After preparing the eight diagrams, check:

* LBB identifiers and responsibilities across all views.  
* SOL-01–SOL-19 traceability.  
* INF-01–INF-22 consistency.  
* XC-01–XC-09 external capability consistency.  
* REL-011 through REL-079 and the remaining applicable relationship identifiers.  
* VS-01–VS-08 process consistency.  
* AIB and CTL governance consistency.  
* Consistency with Task 4.5 producer/consumer evidence.  
* Consistency between the AI advisory boundary and deterministic processing.  
* Consistency between operational failure handling and the architecture.

**Carry-forward register**

Create a visible register for unresolved or conflicting information, including:

* LOCAL-Q-01: INF-14 timing versus the XC-01 establishment request.  
* LOCAL-Q-03: AIB-007 recording obligation versus missing step-level INF-16 outputs.  
* LOCAL-Q-04 to Q-06 and Q-09: differences in LBB information attribution.  
* LOCAL-Q-13: PRC-01 step ordering and TOQ-012.  
* LOCAL-Q-14: XC-04 ownership discrepancy.  
* Other relevant Task 4.1–4.5 gaps and decisions.

Do not resolve these by assumption.

**Validation**

Perform source-level validation of all Mermaid diagrams.

If a renderer or parser is already available, use it without installing anything and report whether rendering was actually performed.

Otherwise, state clearly that validation was source-level only.

Check for:

* Missing nodes or identifiers.  
* Duplicate or inconsistent identifiers.  
* Broken references.  
* Contradictory arrows.  
* Unsupported information flows.  
* Misleading certainty in labels or styling.  
* Inconsistent legends.  
* Cross-diagram contradictions.

**Final response structure**

Return:

27. Executive summary.  
28. Sources inspected and limitations.  
29. Eight Mermaid diagrams.  
30. Diagram-to-source traceability matrix.  
31. Cross-diagram consistency assessment.  
32. Carry-forward issue register.  
33. Validation findings.  
34. Task 4.7 Architecture Review handover.  
35. Governance statement confirming that no repository changes or formal approvals were made.

The output is a learning artefact for review, not an approved architecture baseline.

# **Document control and use**

Use this guide to understand and execute Task 4.6 as a controlled learning activity. The complete prompt is included so it can be copied into Claude Code without reconstructing or shortening the requirements. Always check live repository instructions and the currently applicable authorization before beginning.

Status: Learning guide and complete prompt. Not an architecture approval record.
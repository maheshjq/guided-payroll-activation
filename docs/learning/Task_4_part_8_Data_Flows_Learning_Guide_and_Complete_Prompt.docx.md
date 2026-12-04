**TASK 4.5**

# **Data Flows**

**Learning Guide & Complete Claude Code Working Prompt**

*AI-Native Customer Onboarding*

**READ-ONLY LEARNING AND ANALYSIS MATERIAL**

| Control item | Position |
| :---- | :---- |
| Roadmap activity | Task 4.5 — Data Flows |
| Official purpose | Trace important information flows; identify origin, destination, purpose, transformation or validation needs, dependencies and relevant security considerations. |
| Expected output | Logical Data Flow Models |
| Authority | AUTH-029, subject to current repository governance |
| Status | Working learning activity only; no formal human approval |
| Repository / implementation | Read-only; no repository deliverables, implementation or configuration changes authorised |
| Technology posture | Technology-neutral; no platform, database, API, protocol, middleware, hosting or vendor selection |

# **How to use this document**

Part I explains the purpose, learning objectives, evidence rules, modelling method and expected review checks. Part II contains the complete prompt for the repository-aware Claude Code session. Copy the complete prompt, not a shortened summary. Run it only after confirming that the governed source artefacts are available.

Task 4.5 is the course-roadmap activity definition. This guide does not assert that it is a repository-defined subtask unless a governed source establishes that status.

# **PART I — LEARNING GUIDE**

## **1\. Purpose of Task 4.5**

Task 4.5 takes the information concepts and relationship-level evidence identified in the enterprise architecture, solution blueprint and integration architecture, then traces important information movement through the logical onboarding solution. The aim is to make the information lifecycle understandable and reviewable without inventing payloads, data stores, interfaces, ownership, retention rules or technical implementation.

Task 4.4 described integration relationships and highlighted which information directions are evidenced, candidate-only or unknown. Task 4.5 refines the information perspective while preserving those qualifications. It must not convert a modelled capability dependency into a confirmed data exchange.

## **2\. Learning outcomes**

* Distinguish information concepts, data elements, records, evidence and audit/decision records.  
* Identify supported origin, logical producer, destination, logical consumer and business purpose for each important flow.  
* Distinguish confirmed/working information movement from candidate, proposed and unknown movement.  
* Trace extraction, mapping, validation, matching, enrichment and aggregation only where supported.  
* Model internal solution flows separately from external integration relationships.  
* Explain information dependencies without inventing process order or execution semantics.  
* Identify security, privacy, access, data-quality, integrity, provenance, retention and residency considerations with evidence status.  
* Trace flows to INF, LBB, SOL, BC, PRC, VS, REL, CTL, AIB, DEC, OQ, DEP and TDEC references where supported.  
* Produce logical data-flow models for later use in Task 4.6.

## **3\. Position in the Task 4 sequence**

| Activity | Role | Expected output |
| :---- | :---- | :---- |
| 4.1 Requirements assessment | Establish requirements, constraints, assumptions and gaps. | Architecture Requirements Assessment |
| 4.2 Enterprise architecture view | Place solution in enterprise context. | Enterprise Architecture View |
| 4.3 Solution architecture blueprint | Define logical building blocks and interactions. | Solution Architecture Blueprint |
| 4.4 Integration architecture | Examine capability relationships, information exchanged, triggers, patterns and failure needs. | Integration Architecture View and integration inventory |
| 4.5 Data flows | Trace origins, destinations, purpose, transformation/validation, dependencies and security. | Logical Data Flow Models |
| 4.6 Architecture diagrams | Communicate enterprise, solution, integration and data movement visually. | Architecture diagram set |
| 4.7 Architecture review | Review completeness, consistency, traceability, security and quality. | Architecture Review Report |

## **4\. Concepts to keep separate**

| Concept | Meaning | Common modelling error |
| :---- | :---- | :---- |
| Information concept (INF) | Named information subject in the baseline catalogue. | Treating the concept label as a complete payload schema. |
| Data element / field | Specific attribute within a concept, only if evidenced. | Inventing fields or mandatory attributes. |
| Information flow | Supported or explicitly proposed movement from origin to destination for a purpose. | Treating every dependency arrow as a data-flow arrow. |
| Logical producer / consumer | Responsibility that creates, supplies, receives or uses information. | Assuming an external capability is a verified deployed system. |
| Transformation | Change in representation/content, e.g. extraction, mapping or aggregation. | Inventing transformation rules. |
| Validation | Check against a stated rule, source, completeness condition or human review. | Claiming a check exists when only a gap is recorded. |
| Evidence record | Material retained to support a case, review, verification or decision. | Conflating evidence retention with audit retention. |
| Audit / decision record | Record of decision, action, control outcome or AI contribution where required. | Claiming universal audit coverage from a narrower obligation. |

## **5\. Source baseline and carry-forward constraints**

Inspect actual governed source artefacts rather than relying on this guide or memory. Relevant source groups:

* Task 1: BIZ-001 to BIZ-008 and HRD-001.  
* Task 2: ARC-001 to ARC-008 and HRD-011, especially ARC-005 and the complete INF-01 to INF-22 catalogue.  
* Task 3: OPS-001 to OPS-009 and HRD-013, HRD-014 and HRD-016, including process steps, inputs, outputs, controls and failure behaviour.  
* Task 4.1 and 4.2 architecture requirements and enterprise architecture analyses.  
* Task 4.3 Solution Architecture Blueprint and Working Reconciliation Version.  
* Task 4.4 Integration Architecture Reconciliation Version and accepted final correction/validation output.  
* CLAUDE.md, repository governance instructions and current authorisation state.

If a source is missing, inaccessible, ambiguous or inconsistent, record the exact source and limitation. Do not reconstruct it from memory, silently choose between versions or present a summary as source evidence.

## **6\. Evidence classifications and notation**

| Code | Meaning | Use |
| :---- | :---- | :---- |
| C | Confirmed | Recorded human decision or binding constraint supported by authoritative evidence. |
| W | Working baseline | Accepted for progression, but proposed content; not a confirmed deployed fact. |
| A | Assumption | Temporary proposition; state rationale, impact and validation action. |
| G | Information gap | Required information is unavailable or not established. |
| D | Decision requiring approval | Material choice awaits authorised human decision. |
| P | Local proposed interpretation | Proposal for this analysis only; not baseline evidence and never promoted to W/C. |

Classify material attributes separately. A relationship may be W while its information direction, payload, data owner, control, processing location or interface remains G. Solid arrows should represent only supported movement; dashed arrows must be labelled as P. Dependency-only relationships should be shown as dependencies, not data exchanges. Each diagram needs its own legend.

## **7\. Task 4.4 relationship evidence to preserve**

| REL | Relationship | Information evidence / purpose | Qualification |
| :---- | :---- | :---- | :---- |
| REL-011 | LBB-05 → XC-03 identity verification | INF-02 request input; INF-06 candidate input; INF-07 result. | INF-06 external transmission unconfirmed; XC-03 existence A / interface G; non-replacement C. |
| REL-014 | LBB-05 → XC-04 screening | INF-02 request input; INF-09 result. | Potential matches require human disposition; no sequencing with REL-011. |
| REL-017 | LBB-08 → XC-05 financial-crime investigation/reporting | INF-10 escalation handoff. | Return semantics, resolution evidence and release authority G; unresolved escalation blocks. |
| REL-037 | LBB-09 → XC-01 core banking | INF-14 establishment/activation request and outcome category. | Core banking not replaced C; interface/details G; no order relative to REL-038. |
| REL-038 | LBB-09 → XC-02 CRM/customer master | INF-02 associated with customer-master creation request/result. | CRM not replaced C; interface/details G; no order relative to REL-037. |
| REL-076 | LBB-14 → XC-06 MRM / AI governance | INF-21 associated with governance reporting. | Direction, content and semantics G; capability existence G. |
| REL-077 | LBB-01 → XC-07 data protection/privacy | INF-03 consent/disclosure concept. | Dependency only; direction, trigger, semantics, control, outcome and failure G. AIB-008 is not consent. |
| REL-078 | LBB-06 → XC-09 records retention | No named INF concept. | INF-04 / INF-08 are P candidates only; OQ-011 retention G; separate from LBB-12 audit retention. |
| REL-079 | LBB-08 → XC-08 IAM | INF-22 approval authority/access dependency. | ARC-005 one-way dependency; exchange semantics G; two-way validation is P. |
| REL-074 / 075 | Provider service-management dependencies associated with XC-03 / XC-04 | PRC-19.S01–S03 describes human service-management; no named data exchange established. | Not confirmed system interfaces. |

Provider fallback must use this evidence-qualified wording: “The process provides for maintaining and invoking provider fallback arrangements (PRC-19.S02, W). The specific fallback mechanism, provider coverage and operating conditions remain G.”

## **8\. Known information-direction findings**

* INF-02 is request input for identity verification and screening and is associated with CRM establishment.  
* INF-06 is a candidate request input for PRC-05.S01; transmission to XC-03 is not confirmed.  
* INF-07 is the identity-verification result; INF-09 is the screening result.  
* INF-10 is associated with the financial-crime escalation handoff.  
* INF-13 is a gate input; external transmission is G.  
* INF-14 is associated with establishment and activation.  
* INF-03, INF-21 and INF-22 directions remain G.  
* REL-078 has no named baseline INF; INF-04 and INF-08 are P candidates only.

These findings must be checked against the complete source definitions. Inspect all 22 INF entries and retain exact names, descriptions, sensitivity hypotheses and provenance.

## **9\. Recommended modelling method**

**Step 1 — Inventory —** Extract INF-01 to INF-22 exactly, including existing descriptions, sensitivity hypotheses, ownership/stewardship fields and source references. Missing attributes remain G.

**Step 2 — Producer and consumer —** Identify logical producers and consumers only where supported. Distinguish actors, processes, LBBs and external capabilities. Producer/consumer is not data ownership.

**Step 3 — Direction and purpose —** Record inbound, outbound, internal, bidirectional or unknown only with evidence. Keep ARC-005 dependency direction separate.

**Step 4 — Transformations and validation —** Extract stated operations from PRC/OPS evidence. Separate confirmed processing, required checks, P interpretation and unknown details.

**Step 5 — Internal and external flows —** Model internal LBB flows separately from REL relationships. Do not imply exchange for REL-074/075, REL-077 or REL-078 where not established.

**Step 6 — Security and governance —** Assess access, least privilege, untrusted-input handling, privacy/consent, provenance, integrity, audit, retention and residency with evidence status.

**Step 7 — Lifecycle and exceptions —** Use process evidence and IF-01 to IF-12. Unknown recovery, retries, deletion, retention and partial-completion semantics remain G/D.

**Step 8 — Traceability —** Cross-check INF, LBB, SOL, BC, PRC, VS, REL, CTL, AIB and decision/gap registers.

## **10\. Expected outputs**

* Executive summary, scope and governance statement.  
* Source/evidence register listing files actually inspected and limitations.  
* Complete INF-01 to INF-22 information concept inventory.  
* Logical information-flow inventory: origin, destination, purpose, direction and evidence status.  
* Producer/consumer matrix mapped to LBB-01 to LBB-16 and SOL-01 to SOL-19 where supported.  
* Transformation, extraction, mapping and validation register.  
* End-to-end logical data-flow models for major onboarding journeys and supported exception paths.  
* External information-flow view aligned with all eleven REL identifiers across ten groups.  
* Security, privacy, provenance, access, integrity, retention and residency assessment.  
* Lifecycle and failure analysis preserving IF-01 to IF-12 qualifications.  
* Traceability and decision/assumption/gap/dependency registers.  
* Mermaid source diagrams with diagram-specific legends and validation notes.  
* Quality review, human-review recommendations and handover to Task 4.6.

## **11\. Acceptance checklist**

* All 22 INF identifiers covered exactly once in the canonical inventory; missing/duplicate IDs reported.  
* Every flow has origin, destination, purpose and direction, or explicit G status.  
* Dependency direction is not confused with information-flow direction.  
* REL-011 / REL-014 remain independent; no unsupported order.  
* REL-017 remains blocking; no invented release event.  
* REL-037 / REL-038 remain unordered; no assumed concurrency, compensation or recovery.  
* REL-074 / REL-075 are not depicted as confirmed system exchanges.  
* REL-077 does not become a consent control; INF-03 direction remains G.  
* REL-078 has no named baseline INF; INF-04 / INF-08 remain P; evidence and audit retention stay separate.  
* REL-079 retains one-way dependency semantics; bidirectional exchange remains P.  
* INF-06 remains a candidate external request input.  
* AI decision/write boundaries, human decisions and deterministic release gate remain intact.  
* AIB-007 is not overstated as universal audit coverage; AIB-008 is not treated as consent.  
* Sensitivity labels remain unvalidated hypotheses; DEC-011 and OQ-011 remain open.  
* No unsupported schema, field, source system, data owner, database, protocol, encryption method, location or retention period is invented.  
* Diagram syntax/rendering limitations are disclosed; narrative, inventory and diagrams agree.  
* AUTH-029 read-only restriction is respected; no repository files are modified.

## **12\. Handover to Task 4.6**

Task 4.5 should provide reviewed logical data-flow models and an explicit register of unresolved information semantics. Task 4.6 can turn the reviewed enterprise, solution, integration and data-flow views into a consistent architecture diagram set. Task 4.5 must not resolve decisions simply to make the diagrams look complete.

# **PART II — COMPLETE CLAUDE CODE WORKING PROMPT**

Copy the complete prompt below into the repository-aware Claude Code session. It requires read-only inspection and analysis only.

**ROLE**  
Act as a Senior Data Architect and Enterprise Information Architect experienced in regulated financial-services onboarding, logical data-flow modelling, enterprise architecture, information governance and AI-native solution design.  
   
**PROJECT**  
AI-Native Customer Onboarding for a generic licensed financial institution.  
   
**TASK**  
Task 4.5 — Data Flows.  
   
**OFFICIAL ROADMAP DEFINITION**  
“Trace important information flows. Identify origin, destination, purpose, transformation or validation needs, dependencies and relevant security considerations.”  
   
**EXPECTED OUTPUT**  
Logical Data Flow Models.  
   
**AUTHORITY AND NON-NEGOTIABLE GOVERNANCE**  
1\. Operate only under AUTH-029 and current repository governance.  
2\. AUTH-029 authorises Task 4 learning activities only. It does not authorise repository deliverables or implementation.  
3\. READ-ONLY ONLY. Do not create, edit, delete, rename, move, stage, commit, push or otherwise modify repository files. Do not modify YAML, catalogues, ADRs, source code, tests, configuration, CI/CD files or documentation in the repository.  
4\. Do not execute implementation, migrations, builds, deployments, service calls, live database queries or state-changing actions.  
5\. Do not change configuration, permissions, branches, hooks, settings or operating modes.  
6\. Do not select a specific technology, vendor, product, platform, protocol, database, middleware, API style, gateway, hosting or deployment option.  
7\. Do not claim formal approval or treat AI output as human approval.  
8\. Follow CLAUDE.md and repository governance. Stop and report conflicts or unclear authority.  
9\. Keep outputs in the response or a user-designated location outside the repository if explicitly permitted. If only an in-repository output path is available, do not write it.  
10\. Do not claim repository state or source inspection unless actually checked.  
   
**EVIDENCE CLASSIFICATIONS**  
C \= Confirmed; W \= Working baseline; A \= Assumption; G \= Information gap; D \= Decision requiring approval; P \= local proposed interpretation only. Never promote A/G/D/P to W/C or W to C. Classify each material flow attribute separately. A W relationship does not make its payload, direction, interface, data owner, control or processing location W.  
   
**OBJECTIVE**  
Produce evidence-led Task 4.5 analysis and Logical Data Flow Models that trace important information concepts through the logical solution; identify origin, destination, purpose, transformations/validation, dependencies and security; separate internal solution flows from external relationships; distinguish dependency direction from information-flow direction; and expose missing semantics rather than inventing a complete-looking model.  
   
**REQUIRED SOURCE INSPECTION**  
Inspect actual available sources before modelling:  
A. CLAUDE.md, governance and current authorisation instructions.  
B. Task 1: BIZ-001 to BIZ-008 and HRD-001.  
C. Task 2: ARC-001 to ARC-008 and HRD-011, especially ARC-005 and full INF-01 to INF-22 catalogue.  
D. Task 3: OPS-001 to OPS-009 and HRD-013, HRD-014, HRD-016, including process inputs, outputs, controls and failure behaviour.  
E. Task 4.1 Architecture Requirements Assessment.  
F. Task 4.2 Enterprise Architecture View.  
G. Task 4.3 Solution Architecture Blueprint and Working Reconciliation Version where available.  
H. Task 4.4 Integration Architecture Reconciliation Version and accepted final correction/validation output.  
I. Current decision, assumption, issue, risk, dependency and control registers referenced by these sources.  
   
If a source is missing, inaccessible, ambiguous or inconsistent, record its exact name/path and limitation. Do not reconstruct it from memory, silently select between versions or treat a summary as source evidence. Continue only where safe.  
   
**BASELINE IDENTIFIERS**  
Preserve exact identifiers and meanings: BC; SOL-01..SOL-19; LBB-01..LBB-16; VS-01..VS-08; INF-01..INF-22; XC-01..XC-09; REL; CTL; AIB-001..AIB-010; PRC; IF-01..IF-12; DEC; OQ; DEP; TDEC; HRD. Do not renumber, redefine or create repository IDs. Any new local analysis reference must be labelled LOCAL.  
   
Do not assume:  
\- Every INF has a known producer, consumer, direction, payload or lifecycle.  
\- Every logical dependency is an information exchange.  
\- Every LBB is a separate application, service, agent, container or data store.  
\- Every external capability is a verified deployed system.  
\- An INF concept label defines a payload schema.  
\- An external request/result category establishes a technical interface.  
\- A data-flow arrow establishes ordering, concurrency, transactionality or operational guarantees.  
   
**TASK 4.4 RELATIONSHIP FINDINGS — MUST PRESERVE**  
There are eleven individual REL IDs across ten groups:  
1\. REL-011 — LBB-05 to XC-03 identity verification. INF-02 request input; INF-06 candidate request input; INF-07 result. INF-06 external transmission not confirmed. XC-03 existence A / interface G; non-replacement constraint C.  
2\. REL-014 — LBB-05 to XC-04 screening. INF-02 request input; INF-09 result. Potential matches require human disposition. No sequencing with REL-011.  
3\. REL-017 — LBB-08 to XC-05 financial-crime investigation/reporting. INF-10 escalation handoff. Return semantics, resolution evidence and release authority G. Unresolved escalation blocks; no invented release transition.  
4\. REL-037 — LBB-09 to XC-01 core banking. INF-14 establishment/activation request and outcome category. Core banking not replaced C; interface/details G.  
5\. REL-038 — LBB-09 to XC-02 CRM/customer master. INF-02 associated with customer-master creation request/result. CRM not replaced C; interface/details G.  
6\. REL-076 — LBB-14 to XC-06 MRM/AI governance. INF-21 associated with governance reporting; direction, content, semantics and capability existence G.  
7\. REL-077 — LBB-01 to XC-07 data protection/privacy. INF-03 consent/disclosure concept. Dependency only; direction, trigger, semantics, control, outcome and failure G. AIB-008 is not consent.  
8\. REL-078 — LBB-06 to XC-09 records retention. No named INF concept. INF-04 and INF-08 are P candidates only. OQ-011 retention periods G. Separate evidence retention from LBB-12 audit retention.  
9\. REL-079 — LBB-08 to XC-08 IAM. INF-22 approval authority/access dependency. ARC-005 one-way dependency; exchange semantics G. Two-way validation exchange P only.  
10\. REL-074 and 11\. REL-075 — provider service-management dependencies associated with XC-03 and XC-04. PRC-19.S01–S03 describes human service-management activity by STK-014. No named data exchange or confirmed system interface.  
Provider fallback wording must be exact:  
“The process provides for maintaining and invoking provider fallback arrangements (PRC-19.S02, W). The specific fallback mechanism, provider coverage and operating conditions remain G.”  
   
**KNOWN INFORMATION-DIRECTION FINDINGS**  
Verify against source and preserve:  
\- INF-02 is request input for identity verification and screening and is associated with CRM establishment.  
\- INF-06 is a candidate request input for PRC-05.S01; transmission to XC-03 is not confirmed.  
\- INF-07 is identity-verification result; INF-09 is screening result.  
\- INF-10 is associated with financial-crime escalation handoff.  
\- INF-13 is a gate input; external transmission G.  
\- INF-14 is associated with establishment and activation.  
\- INF-03, INF-21 and INF-22 directions G.  
\- REL-078 has no named baseline INF; INF-04 and INF-08 are P candidates only.  
Do not infer other directions from these examples. Inspect all 22 INF definitions.  
   
**AI / CONTROL INVARIANTS**  
Preserve AIB-001..AIB-010 exactly. AI does not make final decisions; account establishment follows deterministic authorised workflow; screening disposition is human-accountable; confidence routes work but does not prove correctness; AI has no direct write path to systems of record; policy/rules prevail; AI contributions are recorded under AIB-007 without implying universal audit coverage; customer content is untrusted; manual fallback does not skip controls; communications use approved templates/validated slots.  
Preserve human review for non-clear identity outcomes, human disposition of screening matches, unresolved escalation hold and deterministic establishment gate. AIB-008 is not consent. REL-078 evidence retention is not LBB-12 audit retention.  
   
**PHASE 1 — EVIDENCE EXTRACTION**  
1\. Create a source register listing inspected sources, exact paths/names, version/date if available, relevant sections/IDs and inspection status.  
2\. Extract complete INF-01..INF-22 catalogue exactly, including descriptions, sensitivity hypotheses, existing owner/steward fields and provenance. Missing attributes remain G.  
3\. Extract LBB-01..LBB-16 responsibilities and SOL-01..SOL-19 anchors.  
4\. Extract process evidence for information capture, creation, extraction, validation, matching, use, disclosure, handoff, decision, retention and disposal.  
5\. Extract controls, AIB constraints, decisions/gaps and failure scenarios.  
6\. Cite every material statement to its source.  
   
**PHASE 2 — INFORMATION FLOW INVENTORY**  
For each material or candidate flow include:  
\- Local flow reference (LOCAL only).  
\- INF IDs and exact concept names.  
\- Purpose.  
\- Origin: actor, process, logical producer or external capability (distinguish).  
\- Destination: actor, process, logical consumer or external capability (distinguish).  
\- Direction: inbound/outbound/internal/bidirectional/unknown, with evidence.  
\- Trigger / process step / event if supported.  
\- Content/data elements only if explicitly evidenced.  
\- Transformation/extraction/mapping/enrichment/aggregation if supported.  
\- Validation/matching/quality checks if supported.  
\- Provenance/source-linkage requirements if supported.  
\- Dependencies and BC/SOL/LBB/VS/PRC/REL references.  
\- Security/privacy/access/integrity/governance considerations.  
\- Retention/residency implications and DEC/OQ/DEP references.  
\- Failure/exception behaviour and status.  
\- Evidence status for each material attribute.  
\- Exact source provenance.  
\- Open question or human decision.  
Do not represent an unknown flow as established. Candidate/unresolved rows must be explicitly labelled and retain G.  
   
**PHASE 3 — PRODUCER / CONSUMER MATRIX**  
For each INF show exact definition, supported producer, supported consumer, internal LBBs, external REL if any, direction status, evidence references and gaps. Do not infer data ownership from producer/consumer.  
   
**PHASE 4 — TRANSFORMATION / VALIDATION REGISTER**  
Identify only source-supported operations. For each show INF, process/step, purpose, inputs/outputs, rule/policy/control, deterministic/AI/human nature if stated, provenance requirement, exception route, status and source. Missing logic, mapping, fields, criteria, thresholds or accepted formats remain G. Do not invent schemas.  
   
**PHASE 5 — LOGICAL DATA-FLOW MODELS**  
Select a small coherent set based on actual evidence; explain selection. Candidate views:  
A. End-to-end information lifecycle across VS-01..VS-08.  
B. Intake, document interpretation and validation.  
C. Identity verification and screening as separate, unordered interactions.  
D. Evidence assembly, human review, decision and escalation.  
E. Establishment branches to core banking and CRM, without relative order, concurrency or compensation.  
F. AI contribution, governance and audit-record information, with P mechanisms clearly marked.  
G. Consent/privacy and evidence-retention dependencies shown unresolved where movement is not established.  
H. Exception/failure paths supported by IF-01..IF-12.  
Use Mermaid source and diagram-specific legends. Label “direction G”, “candidate input only”, “dependency only”, “P proposal” and “system exchange not evidenced” where appropriate.  
Never imply REL-011/014 order; REL-017 return/release; REL-037/038 order or concurrency; REL-074/075 system exchange; REL-077 consent exchange/control; REL-078 INF-04/08 baseline mapping; REL-079 bidirectional IAM exchange. A flow arrow does not establish protocol, endpoint, timing, retry, idempotency, transaction, rollback or recovery.  
   
**PHASE 6 — SECURITY, PRIVACY AND GOVERNANCE**  
Assess only supported evidence: sensitivity (retain as unvalidated hypotheses), access/least privilege, untrusted content, privacy/consent, provenance, integrity, decision/AI recording within AIB-007 and REQ-036 scope, evidence versus audit retention, OQ-011 retention, DEC-011 residency, external disclosure, data quality and secure fallback.  
Do not invent encryption, key management, masking, tokenisation, DLP, retention periods, residency, privacy notices or legal conclusions. Assess DEC-011 applicability per flow; do not resolve it or infer a location.  
   
**PHASE 7 — LIFECYCLE AND FAILURE**  
Trace capture, use, update, disclosure, evidence, decision, retention and disposal only where evidenced. Preserve IF-01..IF-12 meanings and statuses. Unknown retries, timeout, compensation, rollback, deletion, recovery, RTO/RPO and SLA remain G. Preserve exact provider fallback wording.  
   
**PHASE 8 — TRACEABILITY / QUALITY**  
Cross-check INF-01..22, LBB-01..16, SOL-01..19, BC, VS, PRC, all 11 REL IDs / 10 groups, CTL, AIB, IF-01..12, DEC/OQ/DEP/TDEC and assumptions. Report omissions, duplicates, inconsistencies and unsupported statements. Do not silently repair source contradictions.  
Validate Mermaid syntax only to the extent tools are available. Distinguish source inspection from actual rendering; never claim rendering without evidence.  
   
**REQUIRED OUTPUT STRUCTURE**  
1\. Executive Summary.  
2\. Scope, Governance, Sources and Evidence Method.  
3\. Information Concept Catalogue — INF-01..INF-22.  
4\. Information Flow Inventory.  
5\. Producer / Consumer Matrix.  
6\. Transformation, Extraction and Validation Register.  
7\. Logical Data-Flow Models and Mermaid Source.  
8\. External Relationship and Data-Dependency Analysis — all 11 REL IDs / 10 groups.  
9\. Security, Privacy and Information Governance.  
10\. Information Lifecycle, Retention and Residency.  
11\. Failure and Exception Data-Flow Analysis — IF-01..IF-12.  
12\. Traceability Matrix.  
13\. Assumptions, Proposed Interpretations, Decisions, Dependencies and Gaps.  
14\. Quality and Consistency Review.  
15\. Recommendations for Human Review.  
16\. Handover to Task 4.6 — Architecture Diagrams.  
   
**ACCEPTANCE CRITERIA**  
\- All 22 INF IDs present exactly once in canonical catalogue.  
\- Every flow direction is evidenced or explicitly G.  
\- Dependency direction is not confused with information direction.  
\- Origins, destinations and purpose clear or explicitly unknown.  
\- Transformations and validations are source-backed or G/P.  
\- All Task 4.4 relationship qualifications preserved.  
\- Security/privacy considerations linked to controls or open gaps.  
\- No invented schema, field, source system, owner, data store, interface or technology.  
\- Retention/residency remain open where baseline says so.  
\- No human decision or AI boundary weakened.  
\- Narrative, inventory, diagrams and traceability agree.  
\- Source limitations disclosed.  
\- AUTH-029 read-only restriction satisfied.  
   
**FINAL GOVERNANCE STATEMENT**  
End with a table confirming:  
Status: Task 4.5 working data-flow analysis / learning activity.  
Authority: AUTH-029, subject to current repository governance.  
Formal human approval: not obtained.  
Repository modifications: none.  
Implementation/deployment: not performed.  
Technology/vendor/protocol/database/hosting selection: none.  
Physical data architecture/schema design: not defined.  
Open decisions and gaps: explicitly retained.  
Next activity: Task 4.6 — Architecture Diagrams, subject to human review.  
   
Do not make the models appear more complete than evidence permits. Preserve exact identifiers, provenance and C/W/A/G/D classifications. Human review is mandatory before any content is treated as approved or used to change governed baselines.

# **End of Task 4.5 guide and prompt**

Execution handover: run the prompt only after verifying the source set and read-only conditions. Return the complete Claude Code output for independent review before treating any data-flow model as an accepted working baseline.
# SAD-008 — Logical Data Flow Models

| Attribute | Value |
|---|---|
| Document ID | SAD-008 |
| Version | 0.1.0 |
| Status | DRAFT — for human review. Not VALIDATED or APPROVED (README §3). |
| Date | 2026-11-27 |
| Authority | AUTH-029 (Task 04 learning activities). File saved to the repository on the explicit written instruction of the project reviewer in the session on 2026-11-27 ("I authorize to save this as file in the current repository"). **This authorisation has not yet been recorded in GOV-001** (see the Governance Statement). |
| Source | Task 4.5 working analysis (session, 2026-11-27), produced read-only against `main` at `22b6f3d` |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Proposed reviewers | STK-002, STK-014, STK-012, STK-007, STK-008, STK-011, STK-010 (proposed only; not confirmed) |
| Knowledge classification | Working logical data-flow analysis. No technology, vendor, protocol, database or hosting is selected (AUTH-029). No physical data architecture or schema is defined. |
| Companions | SAD-003 (blueprint, §9), SAD-004 (LBB catalogue), SAD-005 and SAD-006 (integration) |

**Session label.** "Task 4.5 — Data Flows" is a session label for a Task 04 sub-step. It is not a repository task ID. Its definition comes from the reviewer's instruction, not from a governed source (GC-4).

**Course definition (reviewer's instruction).** "Trace important information flows. Identify origin, destination, purpose, transformation or validation needs, dependencies and relevant security considerations." Expected output: "Logical Data Flow Models."

**Identifiers.**
- **Document-local labels.** LOCAL-DF-nn (flows), LOCAL-TV-nn (transformations), LOCAL-M-n (models), LOCAL-Q-nn (quality findings) and GC-n (governance conflicts) are numbered inside this document only. They are **not** repository-wide identifiers (README §5, document-local labels). In tables the `LOCAL-` prefix is sometimes left out for brevity: DF-01 means LOCAL-DF-01.
- **Existing baseline IDs:** every other identifier.

**Evidence labels.** **C** = confirmed; **W** = working baseline; **A** = assumption; **G** = information gap; **D** = decision requiring approval; **P** = proposed interpretation (not a baseline class).

---

## 1. Executive Summary

**What was done.** The repository was inspected at `main` / `22b6f3d` with a clean working tree. All 22 information concepts (INF-01 to INF-22) were traced through the logical solution. The main evidence is the OPS-002 step inputs, outputs and handoffs, the ARC-005 relationships, and the Task 04 drafts SAD-003 to SAD-006. The analysis itself was read-only. This file is the only repository change (see the Governance Statement).

**What the evidence supports**

| Area | Result | Status |
|---|---|---|
| Information concepts | All 22 have exact definitions and sensitivity *hypotheses* (ARC-005). None has a data owner, steward, schema or system of record. | Definitions W. Ownership G (EG-11). |
| Internal flows | 23 flows (LOCAL-DF-01 to DF-23) are backed by OPS-002 handoffs or step inputs and outputs. | Flow W. Placing a flow in a specific LBB is P. |
| External relationships | 11 REL IDs in 10 groups (LOCAL-DF-X01 to X11). Information direction is evidenced only for INF-02 out (REL-011, REL-014, REL-038), INF-07 in, INF-09 in, and INF-10 out. | Dependency W. Most directions G. |
| Candidate or unresolved flows | 13 (LOCAL-DF-U01 to U13). Examples: extracted values reaching customer records, consent withdrawal, audit-record retention, the XC-05 return. | G, P or D |
| Transformations and validations | 40 operations backed by the source (LOCAL-TV-01 to TV-40). No rule content, tolerances, field lists or thresholds exist. | Operations W. Logic G. |
| Diagrams | 8 Mermaid models | Checked by reading the source only. Not rendered. |

**What the evidence does not support**

- Any payload, field, schema or data store.
- Any interface, protocol, timing or ordering. This includes the order of REL-011 and REL-014, and of REL-037 and REL-038.
- How long anything is kept or where it is processed (OQ-011, DEC-011).
- Who owns the data.
- Any consent control or audit path.
- When an escalation is released (TOQ-005).
- Recovery from partial establishment.

**New findings, not raised in SAD-005.** These are reported, not fixed:

- **LOCAL-Q-01.** The OPS-002 handoff from PRC-11.S02 to XC-01 names INF-14. But INF-14 is only produced later, at S03 and S04. So the content of the request to XC-01 is unknown (G).
- **LOCAL-Q-03.** OPS-002 lists INF-16 as a step output only at PRC-03.S01. The other 11 AI_ASSISTED steps list none, even though AIB-007 (C) and BR-028 require every AI contribution to be recorded.
- **LOCAL-Q-04 to Q-06 and Q-09.** The LBB information attributions in SAD-003 and SAD-004 differ from OPS-002 for INF-03, INF-07, INF-10, INF-11, INF-12 and INF-16.
- **LOCAL-Q-14.** PRC-07.S02 names STK-019 for XC-04, but ARC-002 gives XC-04's owner as STK-008.
- **LOCAL-Q-13.** Treat the OPS-002 step numbering in PRC-01 (consent at S02, pre-qualification at S03) as **not** setting an order. TOQ-012 is still open.

---

## 2. Scope, Governance, Sources and Evidence Method

### 2.1 Governance position

| Item | Position | Source |
|---|---|---|
| Authority for the analysis | AUTH-029 covers Task 04 learning activities. AUTH-030 lifted the hold on creating deliverables, but **only for the files it lists** (SAD-001 to SAD-007, the validation report, and PCR-034 edits). | GOV-001 AUTH-029, AUTH-030, HRD-017 |
| Authority for this file | Explicit written instruction from the project reviewer on 2026-11-27: "I authorize to save this as file in the current repository". Not yet recorded as an AUTH or HRD entry in GOV-001. | Session instruction |
| What was done | Read and analyse, then save this single file. No other file was changed. Nothing was staged or committed. | — |
| Repository state at analysis | `main` at `22b6f3d` ("Add Task 4 solution architecture deliverables"). `git status` was clean. | Inspected |

**Conflicts with the brief.** These are reported, not resolved.

| # | Brief says | What the repository says | How it was treated |
|---|---|---|---|
| GC-1 | "Operate only under AUTH-029." | AUTH-030 also exists. It authorises only the listed SAD files and gives no authority to write Task 4.5 output. | The analysis was read-only. This file was then written on the reviewer's separate instruction (§2.1). |
| GC-2 | "Task 4.3 … Working Reconciliation Version" | Not in the repository. SAD-005 records it as "Not available". | SAD-003, the original Task 4.3 blueprint, was used. Consistency with any reconciliation version is **not verified**. |
| GC-3 | "Task 4.4 … accepted final correction/validation output" | SAD-005 Part C (TC-01 to TC-07) holds the final correction. **SAD-005 is DRAFT.** HRD-017 says explicitly that it does not accept any Task 04 deliverable. | Used as a DRAFT input. Not called "accepted". |
| GC-4 | The Task 4.5 definition | The course roadmap is not in the repository. CLAUDE.md §3 names Task 4 only, and SAD-005 §16 has the title only. | The definition comes from the reviewer's instruction. "4.5" is a session label, not a repository ID. |

### 2.2 Source register

| Source | Path | Version / date | What was inspected | Status |
|---|---|---|---|---|
| CLAUDE.md | `CLAUDE.md` | DRAFT, task table updated 2026-11-25 | Read in full (session context) | Inspected |
| GOV-001 | `docs/governance/GOV-001-decision-and-baseline-log.yaml` | — | HRD-016, HRD-017, AUTH-029, AUTH-030 read in full. Decision lines only for HRD-001, HRD-011, HRD-013, HRD-014 and HRD-015. | Partial |
| BIZ-005 | `docs/business/BIZ-005-assumptions-constraints-and-risks.yaml` | — | Targeted: ASM-003 to 007, ASM-013, CON-002, 004, 005, 009, DEP-001 to 005 and 008, DEC-005 to 008, 010, 011, 012, OQ-002, 006, 007, 008, 011, 016, RSK-001, 003, 006, 011, 013, 016, 017 | Partial |
| BIZ-008 | `docs/business/BIZ-008-scope-and-boundaries.yaml` | 0.1.0 DRAFT | AIB-001 to AIB-010, full text | Inspected (AIB only) |
| BIZ-001 to 004, 006, 007 | `docs/business/` | — | **Not inspected** for this analysis. AI-001 to AI-009 are cited only as OPS-002 refers to them. | Limitation |
| ARC-002 | `docs/architecture/ARC-002-business-capability-map.yaml` | — | XC-01 to XC-09: names, owners, Task 01 references | Partial |
| ARC-003 | `docs/architecture/ARC-003-customer-onboarding-value-stream.yaml` | — | VS-01 to VS-08: names, exit criteria | Partial |
| ARC-005 | `docs/architecture/ARC-005-capability-relationships-and-dependencies.yaml` | 0.1.0 DRAFT, 2026-10-31 | Read in full: INF-01 to 22, REL-001 to 082, dependency risks | Inspected |
| ARC-007 | `docs/architecture/ARC-007-architecture-layer-separation.yaml` | — | SOL-01 to SOL-19 (name, supports, boundaries) | Partial |
| ARC-008 | `docs/architecture/ARC-008-task-02-assumptions-decisions-and-risks.yaml` | — | Targeted: ASM-105, DEC-102 to 104, OQ-102, OQ-104 | Partial |
| ARC-001, 004, 006 | `docs/architecture/` | — | **Not inspected.** DR meanings are taken from the OPS-002 and OPS-007 citations. | Limitation |
| OPS-002 | `docs/operations/OPS-002-operational-process-model.yaml` | 0.1.0 DRAFT, 2026-11-17 | All 19 processes, parsed in a structured way: trigger, preconditions, every step with type, performer, inputs, outputs, decision right and boundaries, plus handoffs and exceptions | Inspected (main evidence) |
| OPS-003 | `docs/operations/OPS-003-exception-and-review-pathways.yaml` | — | E01 to E20 initial handling. H01 to H10 and P1 to P4 names only. | Partial |
| OPS-004 | `docs/operations/OPS-004-business-requirements.yaml` | — | REQ-001 to REQ-045 statements and status. Basis checked for REQ-007 and REQ-036. | Partial |
| OPS-005 | `docs/operations/OPS-005-business-rules.yaml` | — | BR-002, BR-028, BR-029, BR-033, BR-034 | Partial |
| OPS-007 | `docs/operations/OPS-007-operational-controls.yaml` | 0.1.0 | CTL-001 to CTL-033: objective, status, recording, information, gaps. The audit_path_summary. | Inspected |
| OPS-009 | `docs/operations/OPS-009-task-03-register.yaml` | 0.2.0 (per HRD-016) | Targeted: TASM-007, TDEC-002, TDEC-008, TOQ-003 to 005, 007, 011, 012 | Partial |
| OPS-001, 006, 008 | `docs/operations/` | — | **Not inspected** | Limitation |
| SAD-001 (Task 4.1) | `docs/solution/SAD-001-architecture-requirements-assessment.md` | 0.1.0 DRAFT, 2026-11-25 | Searched for INF and REL rows | Partial |
| SAD-002 (Task 4.2) | `docs/solution/SAD-002-enterprise-architecture-view.md` | 0.1.0 DRAFT | Searched. Context diagram, lines ~100 to 136. | Partial |
| SAD-003 (Task 4.3) | `docs/solution/SAD-003-solution-architecture-blueprint.md` | DRAFT | §9, §10 and §11 read. Headings. | Partial |
| SAD-004 | `docs/solution/SAD-004-logical-building-block-catalogue.yaml` | 0.1.0 DRAFT | Read in full | Inspected |
| SAD-005 (Task 4.4) | `docs/solution/SAD-005-integration-architecture-view.md` | 0.1.0 DRAFT | §1 to §10, §13 to §16 and Parts B to D read. **§11 diagrams and §12 not read.** | Partial |
| SAD-006 | `docs/solution/SAD-006-integration-inventory.yaml` | 0.1.0 DRAFT | Read in full | Inspected |
| SAD-007 | `docs/solution/SAD-007-task-04-register.yaml` | DRAFT | Searched (AD, EG, VP and IRK items) | Partial |
| Validation reports | `validation/` | — | Not inspected | Limitation |

### 2.3 Evidence method

**How evidence was classified**

| Class | What it covers here |
|---|---|
| **C** | AIB-001 to AIB-010 (binding under HRD-001), CON-002, CON-004 and CON-005. |
| **W** | ARC-005 concepts and relationships (HRD-011), and OPS-002 to OPS-007 content (HRD-013, HRD-014). Statuses inside a source are kept as they are. For example, a control marked PROPOSED or BASELINE_MITIGATION stays so, and a rule marked OPEN_RULE_QUESTION is G. |
| **SAD content** | These are DRAFT, so they are not treated as baseline. **Placing a flow in a specific LBB is P**, because SAD-004 marks the LBB grouping itself as P. |
| **Sensitivity** | The ARC-005 value is recorded, but whether it is correct is **A** (an unvalidated hypothesis). |

**What counts as evidence of information direction.** Only an OPS-002 step input or output, or a handoff. ARC-005 `DEPENDS_ON_EXTERNAL` and `GOVERNED_BY` arrows show **dependency direction**, not information direction.

---

## 3. Information Concept Catalogue (INF-01 to INF-22)

All rows come from ARC-005 (W). For every row:
- Owner and steward are **G** (ARC-005 has no such field; SAD-007 EG-11; DEC-101).
- The system of record is **TO_BE_DETERMINED** (ARC-005 note; ASM-003, ASM-004).
- The sensitivity value is an unvalidated hypothesis (**A**). No bank classification scheme exists (EG-7, CON-009).

| INF | Name | Definition (exact) | Master capability | Sensitivity hypothesis |
|---|---|---|---|---|
| INF-01 | Application | "A prospective customer's request to open a product, with its current information and state." | BC-02.05 | PERSONAL |
| INF-02 | Customer Profile Information | "The personal, contact and due-diligence information about the applicant that policy requires." | BC-01.03 | PERSONAL |
| INF-03 | Consent and Disclosure Record | "Evidence of which disclosures were presented and which consents and acceptances were given, and when." | BC-01.04 | PERSONAL |
| INF-04 | Submitted Document | "An identity or supporting document image or file provided by the applicant." | BC-02.01 | SENSITIVE_PERSONAL |
| INF-05 | Extracted Document Data | "Values obtained from a submitted document, each linked to its source location and verification state." | BC-02.02 | PERSONAL |
| INF-06 | Validation Result | "The outcome of completeness, format and consistency checks, including discrepancies found." | BC-02.03 | INTERNAL |
| INF-07 | Identity Verification Result | "The outcome returned by approved identity verification methods or providers." | BC-03.01 | SENSITIVE_PERSONAL |
| INF-08 | Due Diligence File | "The applicable due-diligence requirements and the evidence that satisfies each." | BC-03.02 | CONFIDENTIAL_CONTROL |
| INF-09 | Screening Result and Alert | "Screening outcomes, including potential matches needing review." | BC-03.03 | CONFIDENTIAL_CONTROL |
| INF-10 | Alert Disposition Record | "The human disposition of a potential match, with rationale and reviewer." | BC-03.04 | CONFIDENTIAL_CONTROL |
| INF-11 | Customer Risk Rating | "The assigned risk rating, the factors that produced it, and any override." | BC-04.01 | CONFIDENTIAL_CONTROL |
| INF-12 | Exception Work Item | "A classified exception with priority, owner, service level and resolution." | BC-05.01 | INTERNAL |
| INF-13 | Onboarding Decision Record | "The approve, decline or refer decision with decision-maker, authority, rationale and time." | BC-06.03 | CONFIDENTIAL_CONTROL |
| INF-14 | Account Activation Record | "Confirmation that the customer and account were established and activated, and when." | BC-07.02 | INTERNAL |
| INF-15 | Customer Information Request | "A request to the applicant for more information or documents, and the response." | BC-08.03 | PERSONAL |
| INF-16 | AI Contribution Record | "What an AI component produced, from which inputs, which version, and what a human did with it (AIB-007)." | BC-10.02 | CONFIDENTIAL_CONTROL |
| INF-17 | Onboarding Policy Rule Set | "The approved, versioned policy rules used in onboarding." | BC-10.01 | INTERNAL |
| INF-18 | Operational Performance Measure | "KPI values, volumes and flow measures for onboarding." | BC-09.02 | INTERNAL |
| INF-19 | Application Status | "The current stage, holder, waiting reason and age of each application." | BC-09.01 | INTERNAL |
| INF-20 | Quality Assurance Finding | "A finding from sampling or testing onboarding outcomes against policy." | BC-10.04 | CONFIDENTIAL_CONTROL |
| INF-21 | AI Performance Assessment | "Measured accuracy, override, fairness and drift results for an AI contribution, with actions taken." | BC-10.03 | INTERNAL |
| INF-22 | Approval Matrix | "Who may approve which onboarding decisions, at what level of risk or exception, and its version." | BC-06.02 | INTERNAL |

**Reading these definitions correctly**

- A definition names business elements, such as "decision-maker, authority, rationale and time". It does **not** define a schema, field list or format. Those are G.
- `master_capability` is an ARC-005 capability. It is **not** a data owner, and it does not mean the concept is mastered in a particular system.

---

## 4. Information Flow Inventory

**What every row shares.** Unless a row says otherwise:
- Payload or fields, format, interface, timing, retry, ordering guarantee and transactionality are all **G**.
- The LBB attribution (from SAD-004) is **P**.
- An arrow does not establish concurrency or sequencing beyond the OPS-002 handoff it cites.

### 4.1 Internal flows

The "Status" column classifies each attribute separately.

| Ref | INF | Origin → Destination | Dir. | Trigger / step | Purpose (as stated in the source) | Basis | Status |
|---|---|---|---|---|---|---|---|
| DF-01 | INF-01 | Applicant STK-003 (PRC-01.S01, APPLICANT) → governed workflow (PRC-01.S02 to S05) → PRC-02 | Internal | PRC-01 trigger. Handoff PRC-01.S05 → PRC-02 | Start, pre-qualify and record the application as initiated | REL-001, REL-002 (TRIGGERS, INF-01). BC-01.01 → BC-01.02 → BC-01.03. SOL-01, 02, 15. LBB-01 → LBB-11. VS-01, VS-02 | Flow W. Updates at PRC-01.S03, S05, PRC-02.S07, PRC-13.S01 W. Order of S02 and S03 **G** (TOQ-012). Content G (DEC-002, DEC-003). |
| DF-02 | INF-03 | PRC-01.S02 (DETERMINISTIC) → BC-02.04 evidence management → PRC-06.S02 (input to INF-08) | Internal | PRC-01.S02. Handoff note: "Consent record passed to onboarding evidence management (BC-02.04)" | Record consents and make the consent evidence available | REL-004 (INFORMATION_FLOW). SOL-03 → SOL-10. LBB-01 → LBB-06. VS-01 | Flow W. Which consents apply G (ASM-105 A, OQ-002). Control **none** (BR-002 is W with no CTL; N-16). Scope D (DEC-102). |
| DF-03 | INF-02 | STK-003 (PRC-02.S01) → PRC-02.S02, S06 → PRC-04 (REL-008) and BC-02.05 (REL-003, handoff to PRC-13). Later inputs: PRC-05.S01, PRC-06.S01, PRC-07.S01, PRC-10.S01, PRC-11.S02 | Internal | PRC-02.S01, S07 | Capture applicant information for validation and later use | REL-003, REL-008, REL-032 (updates through INF-15). SOL-01, 02, 08. LBB-01 → LBB-03, 05, 09, 11. VS-02 | Flow W. Required fields G (OQ-002). |
| DF-04 | INF-04 | STK-003 (PRC-02.S04) → PRC-02.S05 (AI quality feedback) and S06 → PRC-03 (REL-006) → PRC-03.S01, S03. Also PRC-06.S02 | Internal | Upload. PRC-02.S07 | Provide documents for interpretation and as evidence | REL-006. SOL-05, 06, 10. LBB-01 → LBB-02, LBB-06, through LBB-16 (P). VS-02, VS-03 | Flow W. Document list G (OQ-002, OQ-004). Untrusted content **C** (AIB-008). |
| DF-05 | INF-05 | PRC-03.S01 (AI-001) → S02 (rules and routing) → S03 (DR-06, STK-005) → S04 → PRC-04 (REL-007) | Internal | PRC-03 trigger | Extract values with source linkage, then pass verified values to validation | REL-007. SOL-06. LBB-02 → LBB-03, 04. VS-03 | Flow W. Source linkage W (INF-05 definition. REQ-007 basis is ESTABLISHED_IN_WORKING_BASELINE). Critical-field list G. DR-06 audit path PROPOSED_PATH (D: TDEC-008). |
| DF-06 | INF-06 | PRC-02.S02, S06, PRC-04.S01, S03 → PRC-04.S04 → PRC-05 (REL-010) **or** PRC-09 (REL-009) | Internal | PRC-04.S04 | Carry the validation outcome that triggers identity verification or an exception | REL-009, REL-010 (TRIGGERS, INF-06). SOL-07, 08. LBB-03, 04 → LBB-05, 07 | Flow W. Tolerances G. DR-07 audit path PROPOSED_PATH (D). |
| DF-07 | INF-07 | PRC-05.S03 (recorded) → PRC-06 (REL-012). If not clear → PRC-05.S04 (human, STK-005). Also input to PRC-06.S01 and S02. | Internal | Result received at PRC-05.S02 | Pass the identity result to due diligence. Send non-clear results to human review. | REL-012. SOL-09 → SOL-07, 10. LBB-05 → LBB-04, 06. VS-04 | Flow W. Recording of the review outcome: **GAP** (CTL-005). Destination after review G (OQ-104, TOQ-006). |
| DF-08 | INF-08 | PRC-06.S01 (rules) and S02 (human assembly from INF-03, 04, 07) → S04 (DR-09) → S05 → PRC-08 (REL-019), BC-02.04 (REL-013) and BC-10.02 (REL-064). Then PRC-10.S03, S04, PRC-17.S01, PRC-18.S02 | Internal | PRC-06 trigger | Assemble due-diligence evidence, inform the rating, the decision and audit | REL-013, 019, 064. SOL-07, 10. LBB-04 and 06 → LBB-04, 08, 12, 15. VS-04 | Flow W. CDD policy G (ASM-007 A). The INF-08 ↔ INF-11 loop has no defined end, G (DEC-010). |
| DF-09 | INF-09 | PRC-07.S02 (from XC-04) → PRC-07.S03 (AI-004, **only if DEC-006 permits**) → PRC-07.S04 (DR-03) | Internal | Result received | Present potential matches for human disposition | REL-015 (TRIGGERS). LBB-05 → LBB-06 | Flow W. AI step D (DEC-006). |
| DF-10 | INF-10 | PRC-07.S04 (DR-03) and S05 (DR-04) → PRC-08 (REL-018 through S06), BC-03.05 (REL-016), BC-10.02 (REL-065, REL-066), PRC-10.S03, S04, PRC-18 | Internal | Disposition or escalation decision | Record the disposition, inform the risk rating, escalate, audit | REL-016, 018, 065, 066. SOL-10, 12. LBB-06 (DR-03) and LBB-08 (DR-04) | Flow W. |
| DF-11 | INF-11 | PRC-08.S01 (rules) → S02 (AI-005) → S03 → S04 (DR-05) → S05 → PRC-10 (REL-025), PRC-06.S01 (REL-020), BC-04.02 and BC-04.03 (REL-021, 023, 024), BC-10.02 (REL-067) | Internal | PRC-08 trigger | Supply the rating for due-diligence measures, eligibility and the decision | Listed REL. SOL-07, 10, 12. LBB-04 (compute) and LBB-08 (override) | Flow W. Methodology G (ASM-007, DEC-010). Recording of the methodology version G (N-16, EG-12). |
| DF-12 | INF-12 | PRC-09.S01 (rules) → S02 (AI-006) → S03 → S04 (AI-007) → S06 (DR-08) → BC-10.02 (REL-068) | Internal | Any exception, for example REL-009 or E14 | Manage an exception to resolution | REL-026, 027, 068. SOL-07, 11. LBB-04 → LBB-07 | Flow W. Categories G (OQ-009). Taxonomy D (TDEC-002). |
| DF-13 | INF-15 | PRC-09.S05 (human, approved template) → applicant → PRC-02 (REL-032) → PRC-09.S06 | Crosses the applicant boundary | Information needed | Get more information from the applicant and record the response | REL-031, 032. SOL-14. LBB-10 → LBB-01 | Flow W. Channel and templates G (OQ-014, DEP-008). |
| DF-14 | INF-13 | PRC-10.S04 (DR-01) → S05 → PRC-11 (REL-036, approve), PRC-12 (REL-041, decline), referral pathway (**destination G**, OQ-104), BC-10.02 (REL-070), PRC-11.S01 → S04 (REL-039), PRC-17.S01 | Internal | Decision recorded | Drive establishment, communication, audit and QA | Listed REL. SOL-12. LBB-08 → LBB-09, 10, 11, 12, 15 | Flow W. Referral destination G. |
| DF-15 | INF-14 | PRC-11.S03 (EXTERNAL, XC-01 and XC-02) and S04 (activation recorded) → S05 → PRC-12 (REL-040), BC-10.02 (REL-071) | Internal, produced from an external outcome | Activation | Confirm activation, trigger the outcome message, audit | REL-040, 071. SOL-13. LBB-09 → LBB-10, 12 | Flow W. Which external outcome makes up INF-14: G. Conditional activation D (DEC-012). |
| DF-16 | INF-19 | Produced at PRC-01.S05, PRC-02.S07, PRC-09.S07, PRC-10.S05, PRC-11.S05, PRC-12.S01, PRC-13.S01, S02 → PRC-12 (REL-043), PRC-14 (REL-044), BC-02.05 (REL-042), PRC-13.S03 (operations), PRC-12.S05 (applicant enquiries) | Internal, plus the applicant | Each stage transition | Keep status current for the applicant, operations and measurement | REL-042, 043, 044. SOL-15. LBB-11 → LBB-10, 13 | Flow W. Channel to the applicant G (REQ-032, DEP-008). |
| DF-17 | INF-18 | PRC-14.S01 (computed from INF-19) → S02 to S05 (REL-045, REL-046) | Internal | Reporting cycle | Report performance, give insight, measure benefits | SOL-17. LBB-13 | Flow W. Baselines G (DEC-009, DEP-002). |
| DF-18 | INF-17 | PRC-15.S04 releases → capabilities governed by rules (GOVERNED_BY REL-047 to 052, 080 to 082) | Internal | Approved rule change | Make approved, versioned rules available | SOL-07. Rule governance → LBB-04 | Release W (PRC-15.S04). **Use at rule-evaluation steps is P.** The OPS-002 rule steps do not list INF-17 as an input. GOVERNED_BY gives dependency direction only. Content G (DEP-001). DR-10 audit path PROPOSED_PATH. Ownership D (DEC-103). |
| DF-19 | INF-20 | PRC-17.S02, S03 → PRC-15.S01 (REL-073) and PRC-17.S04 | Internal | QA cycle | Feed findings to rule change and remediation | SOL-19. LBB-15 → LBB-04 | Flow W. No path to BC-10.02 (CTL-027 GAP). Sampling G. Scope D (DEC-102). |
| DF-20 | INF-16 | Every AI_ASSISTED step → record (mastered in BC-10.02) → PRC-16.S01, S02 and PRC-18.S02 | Internal | Each AI contribution | Make every AI contribution reconstructable | REL-053 to 063 (GOVERNED_BY BC-10.03, INF-16). SOL-16. LBB-16 (P) → LBB-12 | The obligation is **C** (AIB-007). Step-level output is evidenced only at PRC-03.S01 (W). Other steps **G** at step level (LOCAL-Q-03). Retention G. |
| DF-21 | INF-21 | PRC-16.S02 (STK-010, from INF-16) → S03 (DR-12) → S05 → BC-10.02 (REL-072). The fallback instruction → PRC-13.S05 | Internal | Periodic review or a degradation signal | Assess AI performance, suspend, fall back | REL-072. The handoff PRC-16.S03 → PRC-13.S05 has **no ARC-005 REL** (CTL-025 GAP, D-03). LBB-14 → LBB-11 | Flow W. Thresholds D (DEC-007). Reinstatement G (TOQ-008). |
| DF-22 | INF-22 | DR-13 governance approval (PRC-10 precondition, STK-002) → PRC-10.S02, S04 (REL-035) → BC-10.02 (REL-069) | Internal | Matrix approved | Decide which authority is required | SOL-12. LBB-04 and 08 consume it | Use W. **No producing step in OPS-002 (G).** Content D (DEC-005). |
| DF-23 | INF-08, 10, 11, 12, 13, 14, 16, 21, 22 | BC-10.02 records → PRC-18.S02 (retrieval) → PRC-18.S03 (STK-006) → the person who requested the audit, for example STK-013 | Internal | Assurance or audit request | Retrieve and review decision records | SOL-16. LBB-12 | Retrieval W. CTL-028 is **PROPOSED**. DR-06, 07, 10 and 11 are not covered. |

### 4.2 External relationships

These cover all 11 REL IDs in 10 groups. Each one's dependency is W in ARC-005. A dependency is not an interface. Full detail is in §8.

| Ref | REL | Information and direction | Status |
|---|---|---|---|
| DF-X01 | REL-011 | (a) INF-02 is a request input, LBB-05 → XC-03 (PRC-05.S01). (b) INF-06 is a candidate request input only. Its external transmission is not confirmed. (c) INF-07 comes back from XC-03 (PRC-05.S02). | (a) W. (b) **G**. (c) W. |
| DF-X02 | REL-014 | INF-02 goes out as the request input (PRC-07.S01). INF-09 comes back in (PRC-07.S02). | W, W |
| DF-X03 | REL-017 | INF-10 goes out, LBB-08 → XC-05 (handoff from PRC-07.S05). It is one-way. Nothing about a return is established. | Out W. Return **G** |
| DF-X04 | REL-037 | Establishment request, LBB-09 → XC-01 (PRC-11.S02). The content of the request is **G** (LOCAL-Q-01). INF-14 is "associated", and is produced at S03 and S04. INF-13 is a gate input; whether it is sent externally is G. | Request W. Content G. |
| DF-X05 | REL-038 | INF-02 goes out to XC-02 (handoff from PRC-11.S02). The result is "customer established" (PRC-11.S03). What the result contains is G. | W. Result G. |
| DF-X06 | REL-076 | INF-21 is the associated concept. **Direction G.** | Dependency W |
| DF-X07 | REL-077 | INF-03 is the associated concept. **Direction G. Dependency only.** | Dependency W |
| DF-X08 | REL-078 | **No INF named (G).** INF-04 and INF-08 are **P candidates only.** | Dependency W |
| DF-X09 | REL-079 | INF-22 is the associated concept. **Direction G.** A validation exchange is P. | Dependency W |
| DF-X10 | REL-074 | No named data exchange. Human service management (PRC-19) only. | W dependency. Exchange G. |
| DF-X11 | REL-075 | As REL-074, for XC-04 | W dependency. Exchange G. |

### 4.3 Candidate and unresolved flows

These are not established. Each is labelled as a candidate.

| Ref | Candidate | Why it matters | Evidence | Status |
|---|---|---|---|---|
| DF-U01 | Verified INF-05 values updating INF-02 or customer records | RSK-001: "AI extraction errors propagate into customer records" | No OPS-002 step evidences it. REL-038 carries INF-02 only. | **G** |
| DF-U02 | Content of AI outputs: guidance, quality feedback, explanations, summaries, routing recommendations, alert evidence preparation, message slot content, forecasts | These outputs exist, but no INF concept names them. Only the INF-16 record does. | The 11 AI_ASSISTED steps list no output | **G** (concept) |
| DF-U03 | Outcome and progress messages to the applicant (PRC-12.S04) | There is no INF for the message, and no channel | DEP-008, OQ-014. E19 records a delivery failure. | **G** |
| DF-U04 | Fraud signals not raised by screening, sent to STK-008 | Route unknown | TOQ-005. E08 (AI-002 signals route to a human, never clear a case) | **G** |
| DF-U05 | Outcome returned from XC-05 | Release of the hold | TOQ-005, TOQ-010 | **G** |
| DF-U06 | Consent withdrawal after the application has started reaching the privacy function | IRK-02 | TOQ-011. E18 covers only the VS-01 gate. | **G** |
| DF-U07 | Audit-record retention (LBB-12 → XC-09) | Kept distinct from REL-078 | No relationship is modelled | **G** |
| DF-U08 | Recording paths for DR-06 and DR-07 (INF-05, INF-06), DR-10 (INF-17) and DR-11 (template) to BC-10.02 | Audit completeness | CTL-002, 003, 016, 017 are PROPOSED_PATH | **D** (TDEC-008) |
| DF-U09 | Identity-review outcome → BC-10.02 | Audit | CTL-005 recording GAP (IQ-05) | **G** |
| DF-U10 | Recording the version of the risk methodology | Reproducing a rating | N-16, EG-12 | **G** |
| DF-U11 | Disposal of data for withdrawn or lapsed applications | Lifecycle end | TOQ-007, BR-029, REQ-034 | **G** |
| DF-U12 | Authority validation exchange with XC-08 | The REL-079 interpretation | IQ-03 | **P** |
| DF-U13 | Telling the applicant about an escalation | Disclosure | SAD-005 §5.3 | **G** |

### 4.4 Other attributes of the main flows

| Ref | Transformation or validation (§6) | Security and privacy (§9) | Retention / residency (§10) | Failure (§11) | Open items |
|---|---|---|---|---|---|
| DF-02 | TV-01 | No consent control. AIB-008 is **not** a consent control. | OQ-011 G. DEC-011 D (PERSONAL) | E18 (W). Withdrawal G | ASM-105, TOQ-011, TOQ-012, DEC-102 |
| DF-03 | TV-03, 05, 09 | CTL-021 (untrusted input), RSK-006 | OQ-011. DEC-011 D | E01 | OQ-002 |
| DF-04 | TV-04 to 08 | AIB-008 C, CTL-021, CTL-004 (override flag, recording GAP), RSK-016 | REL-078 P candidate. DEC-011 D (SENSITIVE_PERSONAL) | E02, E03, E11 | OQ-004, EG-15 |
| DF-05 | TV-06 to 11 | AIB-004, 006 C. CTL-001 (GAP), CTL-002. RSK-001 | DEC-011 D | E03, E04, E11 | DR-06 path D |
| DF-07 | TV-12, 13 | Sensitive. CTL-005 recording GAP | DEC-011 D | IF-02 | OQ-104, TOQ-006 |
| DF-08 | TV-14 to 17 | CTL-007, CTL-022 (summaries are not evidence), REQ-045 | BR-033 OPEN. REL-078 P candidate | E09 | DEC-010, ASM-007 |
| DF-10 | TV-19, 20 | AIB-003 C. CTL-008, 009 | Conditional/G | IF-03, IF-04 | DEC-006, TOQ-005 |
| DF-11 | TV-21 to 23 | CTL-010. Methodology version G | Conditional/G | E10 | N-16, DEC-010 |
| DF-14 | TV-31 | AIB-001 C. CTL-013, 014 | BR-033 OPEN | E12 | OQ-104, DEC-005 |
| DF-15 | TV-32, 33 | AIB-002, 005 C. CTL-015, 032 | — | IF-05, IF-06, E14 | DEC-012 |
| DF-20 | (record) | AIB-007 C. CTL-019, 032 (GAP) | BR-033 OPEN | IF-11 | LOCAL-Q-03 |
| DF-21 | TV-38 | AIB-009 C. CTL-024 to 026 | — | IF-10, E11 | DEC-007, DEC-104 |

---

## 5. Producer / Consumer Matrix

**How to read this matrix**

- "Producer" and "Consumer" come only from OPS-002 step inputs, outputs and handoffs (W).
- The LBB column is the SAD-004 attribution (P).
- None of this implies who **owns** the data. Ownership is G (EG-11).

| INF | Producer, from source | Consumer, from source | LBBs (SAD-004, P) | External REL | Direction status | Gaps and differences |
|---|---|---|---|---|---|---|
| INF-01 | PRC-01.S01 (STK-003). Updated PRC-01.S03, S05, PRC-02.S07, PRC-13.S01 | PRC-01.S02, S03, S04 | creates LBB-01. consumes LBB-11 | — | Internal W | Content G |
| INF-02 | PRC-02.S01 (STK-003). Response through INF-15 (REL-032) | PRC-02.S02, S06. PRC-04.S01. PRC-05.S01. PRC-06.S01. PRC-07.S01. PRC-10.S01. PRC-11.S02 | captures LBB-01. consumes LBB-03, 05, 09 | REL-011 and REL-014 (request input, W). REL-038 (out, W). | Internal W. Out W. | Field list G. SAD-004 lists no LBB-04 consumption, although rule steps PRC-06.S01 and PRC-10.S01 use it. Update from INF-05 G (DF-U01). |
| INF-03 | PRC-01.S02 | BC-02.04 (REL-004). PRC-06.S02 | creates LBB-01. **No consumer listed in SAD-004** | REL-077 (direction G) | Internal W. External G | LOCAL-Q-06 |
| INF-04 | PRC-02.S04 (STK-003) | PRC-02.S05, S06. PRC-03.S01, S03. PRC-06.S02 | creates LBB-01. consumes LBB-02, 06 | REL-078 (P candidate only) | Internal W | List G |
| INF-05 | PRC-03.S01 (AI), S03 (human), S04 | PRC-03.S02, S03. PRC-04.S01 | creates LBB-02. consumes LBB-03, 06 | — | Internal W | DR-06 path D |
| INF-06 | PRC-02.S02, S06. PRC-04.S01, S03, S04 | PRC-04.S02, S03. PRC-05.S01. Triggers REL-009 and REL-010 | creates LBB-03, 04. consumes LBB-05, 06 | REL-011 (candidate, G) | Internal W. External G | Two producing LBBs (P) |
| INF-07 | XC-03 (PRC-05.S02). Recorded at PRC-05.S03 | PRC-05.S03, S04. PRC-06.S01, S02 | creates LBB-05. consumes LBB-03, 06 | REL-011 (in, W) | In W | **LBB-03 consumption is not evidenced** (LOCAL-Q-04). Audit GAP. |
| INF-08 | PRC-06.S01, S02, S04, S05 | PRC-06.S03, S04. PRC-08.S01. PRC-10.S03, S04. PRC-17.S01. PRC-18.S02. BC-02.04 (REL-013). BC-10.02 (REL-064) | creates LBB-04, 06. consumes LBB-08 | REL-078 (P candidate) | Internal W | SAD-004 lists no LBB-15 consumption, though PRC-17.S01 uses it |
| INF-09 | XC-04 (PRC-07.S02) | PRC-07.S03 (D), S04 | creates LBB-05. consumes LBB-06 | REL-014 (in, W) | In W | LOCAL-Q-14 (STK-019 vs STK-008) |
| INF-10 | PRC-07.S04, S05, S06 | PRC-07.S05. PRC-08.S01. PRC-10.S03, S04. PRC-18.S02. REL-016, 065, 066 | creates LBB-06. consumes LBB-08, 12 | REL-017 (out, W) | Out W. Return G | **LBB-08 is not listed as creating it, though DR-04 at PRC-07.S05 outputs INF-10** (LOCAL-Q-05) |
| INF-11 | PRC-08.S01, S04, S05 | PRC-06.S01. PRC-08.S02 to S04. PRC-10.S01, S03, S04. PRC-17.S01. PRC-18.S02 | creates LBB-04. consumes LBB-06, 08, 12 | — | Internal W | **The DR-05 override output (PRC-08.S04) is not listed for LBB-08** (LOCAL-Q-05) |
| INF-12 | PRC-09.S01, S03, S06. E14 | PRC-09.S02, S03, S04, S06. PRC-18.S02. REL-068 | creates LBB-04. consumes LBB-07, 13 | — | Internal W | LBB-13 consumption not in OPS-002 (LOCAL-Q-09) |
| INF-13 | PRC-10.S04, S05 | PRC-11.S01, S02. PRC-12.S02. PRC-17.S01. PRC-18.S02. REL-036, 039, 041, 070 | creates LBB-08. consumes LBB-09, 12, 15 | REL-037 (gate input. Sent externally: G) | Internal W | Referral destination G |
| INF-14 | PRC-11.S03 (XC-01 and XC-02), S04, S05 | PRC-12.S02. PRC-18.S02. REL-040, 071 | creates LBB-09. consumes LBB-12 | REL-037 (associated) | Associated W. Request content G | LOCAL-Q-01 |
| INF-15 | PRC-09.S05 | Applicant (channel G). PRC-02 (REL-032). PRC-09.S06 | creates LBB-10. no consumer listed | — | Internal W | Channel G |
| INF-16 | PRC-03.S01. **All AI steps (AIB-007, C)** | PRC-16.S01, S02. PRC-18.S02 | creates LBB-12, 16. consumes LBB-13, 14, 15 | — | Internal C/W | LOCAL-Q-03. LBB-15 consumption not in OPS-002 |
| INF-17 | PRC-15.S04 | PRC-15.S01, S02. Rule steps through GOVERNED_BY (P) | consumes LBB-04. **no producing LBB** | — | Internal W/P | LOCAL-Q-10, Q-11 |
| INF-18 | PRC-14.S01 | PRC-14.S02 to S05 | creates LBB-13 | — | Internal W | Baselines G |
| INF-19 | 8 steps (see DF-16) | PRC-12.S01, S02, S05. PRC-13.S03. PRC-14.S01. REL-042, 043, 044 | creates LBB-11. consumes LBB-10, 13 | — | Internal W | Applicant channel G |
| INF-20 | PRC-17.S02, S03 | PRC-15.S01 (REL-073). PRC-17.S04 | creates LBB-15 | — | Internal W | Remediation owner G (TOQ-009) |
| INF-21 | PRC-16.S02, S03 | PRC-16.S03, S05. PRC-13.S05 (no REL). PRC-18.S02. REL-072 | creates LBB-14 | REL-076 (direction G) | Internal W. External G | CTL-025 GAP |
| INF-22 | DR-13 (no OPS-002 step: **G**) | PRC-10.S02, S04. PRC-18.S02. REL-035, 069 | consumes LBB-04, 08. **no producing LBB** | REL-079 (direction G) | Internal W. External G | Content D (DEC-005) |

---

## 6. Transformation, Extraction and Validation Register

**How to read this register**

- Each step's nature (DET = deterministic, AI = AI-assisted, HUMAN, HUMAN_DECISION) comes from the OPS-002 `activity_type`.
- Every operation is W at step level.
- The underlying logic (criteria, tolerances, field lists, formats, thresholds) is **G** unless shown otherwise.
- No mapping or schema is defined anywhere.

| Ref | Step | Nature | Inputs → Outputs | Operation | Rule / control | Provenance | Exception | Gaps |
|---|---|---|---|---|---|---|---|---|
| TV-01 | PRC-01.S02 | DET | INF-01 → INF-03 | Present disclosures. Record consents. | BR-002 (W, no CTL). REQ-003 | "and when" (INF-03 definition) | E18 | Which consents G. Order vs S03 G. |
| TV-02 | PRC-01.S03 | DET | INF-01 → INF-01 | Eligibility pre-qualification | AIB-006. SOL-02 | — | E13 | Criteria G (DEC-002, 003) |
| TV-03 | PRC-02.S02 | DET | INF-02 → INF-06 | Completeness and format checks as data is entered | — | — | E01 | Required information G |
| TV-04 | PRC-02.S05 | AI (AI-002) | INF-04 → feedback (no INF) | Capture-quality check. **Never declines.** An override is flagged. | AIB-004, 008. CTL-004. REQ-005, 006 | INF-16 required (C) | E02 | CTL-004 recording GAP |
| TV-05 | PRC-02.S06 | DET | INF-02, INF-04 → INF-06 | Submission completeness | — | — | E01 | Items G |
| TV-06 | PRC-03.S01 | AI (AI-001) | INF-04 → INF-05, INF-16 | Classification and **extraction** | AIB-004, 007, 008. CTL-021 | Each value linked to its source location (REQ-007) | E03 | Document types and fields G. CTL-001 GAP |
| TV-07 | PRC-03.S02 | DET | INF-05 → routing | Rule checks. Low-confidence values routed. | AIB-004, 006. CTL-001 | — | E03 | Rules and confidence levels G |
| TV-08 | PRC-03.S03 | HUMAN_DECISION DR-06 | INF-04, INF-05 → INF-05 | Critical-field verification against the source | CTL-002. REQ-008 | "verification state" (INF-05 definition) | E03 | Field list G. Path D |
| TV-09 | PRC-04.S01 | DET | INF-02, INF-05 → INF-06 | Completeness, format, cross-source **matching** | AIB-006. Policy tolerances | — | E04 | Tolerances G |
| TV-10 | PRC-04.S02 | AI (AI-003) | INF-06 → explanation | Explains discrepancies. Cannot accept them. | AIB-004, 006 | INF-16 required | E04 | — |
| TV-11 | PRC-04.S03 | HUMAN_DECISION DR-07 | INF-06 → INF-06 | Accept or reject material discrepancies, with rationale | CTL-003. REQ-010 | Rationale | E04 | Path D |
| TV-12 | PRC-05.S03 | DET | INF-07 → INF-07 | Record the result. Route by outcome. | AIB-006. REQ-011 | — | E05 | Result categories G |
| TV-13 | PRC-05.S04 | HUMAN | INF-07 → — | Review non-clear results | CTL-005. BR-009. REQ-012 | — | E05, H09 | Conclusions G. Audit GAP |
| TV-14 | PRC-06.S01 | DET | INF-02, 07, 11 → INF-08 | Determine due-diligence requirements | AIB-006. REQ-013 | — | E09 | CDD policy G |
| TV-15 | PRC-06.S02 | HUMAN | INF-03, 04, 07 → INF-08 | **Aggregate** evidence per requirement | CTL-007 | "evidence that satisfies each" | E09 | Retention G |
| TV-16 | PRC-06.S03 | AI (AI-007) | INF-08 → summary | Case summary for context | AIB-001, 007, 008. CTL-022 | Statements cite sources (REQ-045) | E11 | — |
| TV-17 | PRC-06.S04 | HUMAN_DECISION DR-09 | INF-08 → INF-08 | Decide whether due diligence is satisfied | CTL-007. REL-064 | REQ-036 | E09 | Enhanced-case authority G |
| TV-18 | PRC-07.S03 | AI (AI-004), conditional | INF-09 → evidence preparation | Only if DEC-006 permits | AIB-001, 003, 004 | INF-16 | E07 | DEC-006 D |
| TV-19 | PRC-07.S04 | HUMAN_DECISION DR-03 | INF-09 → INF-10 | Disposition | AIB-003. CTL-008. REQ-015 | Rationale and reviewer (INF-10 definition) | E07 | Categories G |
| TV-20 | PRC-07.S05 | HUMAN_DECISION DR-04 | INF-10 → INF-10 | Escalation decision | AIB-003. CTL-009. BR-013 | — | E08 | Release G |
| TV-21 | PRC-08.S01 | DET | INF-08, 10 → INF-11 | Compute the risk rating | AIB-006. REQ-017 | Factors (INF-11 definition). Methodology version **G** | E10 | Methodology G |
| TV-22 | PRC-08.S02 | AI (AI-005) | INF-11 → explanation | Factor explanation shown with the rule trace | AIB-001, 006, 007. REQ-018 | Rule trace | E10 | — |
| TV-23 | PRC-08.S04 | HUMAN_DECISION DR-05 | INF-11 → INF-11 | Override with rationale | CTL-010. REQ-019 | "any override" | E10 | Override rules G |
| TV-24 | PRC-09.S01 | DET | event → INF-12 | Detect and classify | AIB-006. REQ-020 | — | — | Categories G |
| TV-25 | PRC-09.S02 | AI (AI-006) | INF-12 → recommendation | Routing advice only | AIB-004, 006 | INF-16 | — | — |
| TV-26 | PRC-09.S04 | AI (AI-007) | INF-12 → summary | Context | AIB-001, 007, 008 | REQ-045 | — | — |
| TV-27 | PRC-09.S05 | HUMAN | → INF-15 | Request using an approved template | AIB-010. REQ-023 | Response recorded against the request | E01 | Templates and channel G |
| TV-28 | PRC-09.S06 | HUMAN_DECISION DR-08 | INF-12, 15 → INF-12 | Resolve | CTL-011. REQ-021 | Outcome and rationale | — | Delegation G |
| TV-29 | PRC-10.S01 | DET | INF-11, 02 → — | Eligibility determination | AIB-006 | — | — | Criteria G |
| TV-30 | PRC-10.S02 | DET | INF-22 → — | Resolve the required authority | CTL-014 | Matrix version | — | Matrix D |
| TV-31 | PRC-10.S04 | HUMAN_DECISION DR-01 | INF-08, 10, 11, 22 → INF-13 | Approve, decline or refer | AIB-001. CTL-013 | Decision-maker, authority, rationale, time | E12 | OQ-104 |
| TV-32 | PRC-11.S01 | DET | INF-13 → release | Gate | AIB-002. CTL-015 | REL-071 | E14 | Full list of release conditions G |
| TV-33 | PRC-11.S04 | DET | → INF-14 | Controlled activation and recording | AIB-002, 005 | "and when" | E14 | DEC-012 D |
| TV-34 | PRC-12.S02 to S04 | DET, AI-008 | INF-13, 14, 19 → message | Select template, fill approved slots, validate, send, record that it was sent | AIB-010. CTL-017, 018. REQ-031 | Sending recorded | E19 | No INF for templates. Checks G |
| TV-35 | PRC-14.S01 | DET | INF-19 → INF-18 | **Aggregate** measures | — | — | — | Baselines G |
| TV-36 | PRC-14.S03 | AI (AI-009) | INF-18 → insight | Forecasts | AIB-001 | INF-16 | — | — |
| TV-37 | PRC-15.S04 | DET | → INF-17 | Release a versioned rule set | AIB-006. CTL-016. REQ-041 | Versioned | — | DR-10 path D |
| TV-38 | PRC-16.S02 | HUMAN | INF-16 → INF-21 | Performance assessment | CTL-024. REQ-040 | — | E11 | Thresholds D |
| TV-39 | PRC-17.S02 | HUMAN | sampled INF-13, 08, 11 → INF-20 | Test against policy | CTL-027. REQ-042 | — | — | Sampling G |
| TV-40 | PRC-18.S02 | DET | 9 concepts → retrieved set | Retrieval | CTL-028 (PROPOSED) | — | — | DR-06, 07, 10, 11 not covered |

**No enrichment from outside sources is evidenced.** The only external results that enter are INF-07 and INF-09.

---

## 7. Logical Data-Flow Models and Mermaid Source

**Which models were chosen, and why**

| Model | Candidate view(s) | Why it was chosen |
|---|---|---|
| LOCAL-M1 | A | The value-stream lifecycle backed by OPS-002 handoffs |
| LOCAL-M2 | B | The densest evidence, with the most transformations |
| LOCAL-M3 | C | The ordering gap (TOQ-012) has to be shown explicitly |
| LOCAL-M4a | D | Human decisions and the escalation hold |
| LOCAL-M4b | E | Unordered establishment branches |
| LOCAL-M5 | F | AI and audit recording, where most of the P items and gaps sit |
| LOCAL-M6 | G | Dependency-only relationships, which must not be drawn as flows |
| LOCAL-M7 | H | The IF scenarios that SAD-005 supports |

**Validation.** No Mermaid CLI was available (`mmdc` is not on PATH), and nothing was installed. These diagrams were **checked by reading the source only. They have not been machine-parsed or rendered.**

### LOCAL-M1: End-to-end internal information lifecycle (VS-01 to VS-08)

**Legend.** A solid arrow is an information handoff or step input/output evidenced in OPS-002 or ARC-005 (W). A dashed arrow is a candidate or a stub for an external step (see M3 and M4b). Arrows show neither timing nor ordering guarantees. Audit flows are shown in M5.

```mermaid
flowchart LR
  APP(["Applicant STK-003<br/>content untrusted - AIB-008"])
  subgraph V12["VS-01 and VS-02 capture"]
    I01["INF-01 Application"]
    I03["INF-03 Consent and Disclosure Record"]
    I02["INF-02 Customer Profile Information"]
    I04["INF-04 Submitted Document"]
  end
  subgraph V3["VS-03 interpret and validate"]
    I05["INF-05 Extracted Document Data"]
    I06["INF-06 Validation Result"]
  end
  subgraph V4["VS-04 verify and assess - order of IDV and screening G"]
    XIDV["External IDV step - see M3"]
    XSCR["External screening step - see M3"]
    I07["INF-07 Identity Verification Result"]
    I09["INF-09 Screening Result and Alert"]
    I08["INF-08 Due Diligence File"]
    I10["INF-10 Alert Disposition Record"]
    I11["INF-11 Customer Risk Rating"]
  end
  subgraph V5["VS-05 exceptions"]
    I12["INF-12 Exception Work Item"]
    I15["INF-15 Customer Information Request"]
  end
  subgraph V6["VS-06 decide"]
    I22["INF-22 Approval Matrix - content D"]
    I13["INF-13 Onboarding Decision Record"]
  end
  subgraph V78["VS-07 and VS-08"]
    XEST["External establishment - see M4b"]
    I14["INF-14 Account Activation Record"]
    COM["PRC-12 Customer Communication"]
    I19["INF-19 Application Status"]
  end
  APP -->|"PRC-01.S01"| I01
  I01 -->|"PRC-01.S02"| I03
  APP -->|"PRC-02.S01"| I02
  APP -->|"PRC-02.S04"| I04
  I04 -->|"REL-006"| I05
  I05 -->|"REL-007"| I06
  I02 -->|"REL-008"| I06
  I06 -->|"REL-010 triggers PRC-05"| XIDV
  I06 -->|"REL-009 on exception"| I12
  I02 -.->|"PRC-07.S01 input"| XSCR
  XIDV -.-> I07
  XSCR -.-> I09
  I07 -->|"REL-012"| I08
  I03 -->|"REL-004 and PRC-06.S02 input"| I08
  I04 -->|"PRC-06.S02 input"| I08
  I09 -->|"REL-015"| I10
  I08 -->|"REL-019"| I11
  I10 -->|"REL-018"| I11
  I11 -->|"REL-020 loop - end condition G"| I08
  I12 -->|"PRC-09.S05"| I15
  I15 -->|"REL-032 via applicant"| I02
  I08 -->|"PRC-10.S04 input"| I13
  I10 -->|"PRC-10.S04 input"| I13
  I11 -->|"REL-025"| I13
  I22 -->|"REL-035 and PRC-10.S02"| I13
  I13 -->|"REL-036 approve"| XEST
  XEST -.-> I14
  I13 -->|"REL-041 decline"| COM
  I14 -->|"REL-040"| COM
  I19 -->|"REL-043"| COM
```

### LOCAL-M2: Intake, document interpretation and validation

**Legend.** Each node is an OPS-002 step labelled with its `activity_type`. A solid arrow is an evidenced input or output (W). A dashed arrow is a required recording whose step-level output is not listed, or an advisory output that has no INF (G). Consent (S02) and pre-qualification (S03) are deliberately left unordered (TOQ-012).

```mermaid
flowchart LR
  APP(["Applicant STK-003<br/>untrusted - AIB-008"])
  I01["INF-01 Application"]
  C1["PRC-01.S02 DETERMINISTIC<br/>record consents"]
  C2["PRC-01.S03 DETERMINISTIC<br/>pre-qualification - criteria G"]
  NOTE1["Order of S02 and S03 is G - TOQ-012"]
  I03["INF-03 Consent and Disclosure Record"]
  EV["BC-02.04 evidence management - LBB-06 P"]
  I02["INF-02 Customer Profile Information"]
  K1["PRC-02.S02 and S06 DETERMINISTIC<br/>completeness and format - items G"]
  I04["INF-04 Submitted Document"]
  Q1["PRC-02.S05 AI_ASSISTED AI-002<br/>quality feedback - never declines"]
  X1["PRC-03.S01 AI_ASSISTED AI-001<br/>classify and extract"]
  I05["INF-05 Extracted Document Data<br/>source location linked - REQ-007"]
  R1["PRC-03.S02 DETERMINISTIC<br/>rule checks - confidence routes only - AIB-004"]
  H1["PRC-03.S03 HUMAN_DECISION DR-06<br/>critical fields - list G"]
  V1["PRC-04.S01 DETERMINISTIC<br/>cross-source matching - tolerances G"]
  E1["PRC-04.S02 AI_ASSISTED AI-003<br/>explanation only"]
  H2["PRC-04.S03 HUMAN_DECISION DR-07"]
  I06["INF-06 Validation Result"]
  T1["PRC-05 trigger - REL-010"]
  T2["PRC-09 exception - REL-009"]
  I16["INF-16 AI Contribution Record - AIB-007 C"]
  APP -->|"PRC-01.S01"| I01
  I01 --> C1
  I01 --> C2
  C1 --> I03
  I03 -->|"REL-004"| EV
  APP -->|"PRC-02.S01"| I02
  I02 --> K1
  K1 --> I06
  APP -->|"PRC-02.S04"| I04
  I04 --> Q1
  Q1 -.->|"feedback - no INF named G"| APP
  Q1 -.->|"recording required - step output not listed"| I16
  I04 -->|"REL-006"| X1
  X1 --> I05
  X1 -->|"output listed"| I16
  I05 --> R1
  R1 -->|"routing"| H1
  I04 -->|"source check"| H1
  H1 -->|"verified values - REL-007"| V1
  I02 -->|"REL-008"| V1
  V1 --> I06
  I06 --> E1
  E1 -.->|"advisory - no INF named G"| H2
  I06 -->|"material discrepancy"| H2
  H2 --> I06
  I06 -->|"validated"| T1
  I06 -->|"exception"| T2
```

### LOCAL-M3: Identity verification and screening, drawn as separate interactions with no order between them

**Legend.** A solid arrow is information direction evidenced by an OPS-002 step (W). A dashed arrow is a candidate input only (G), or a conditional step (D). The two subgraphs are **not ordered** relative to each other (TOQ-012, IRK-06). The VS-04 exit note is an exit condition, not an ordering.

```mermaid
flowchart LR
  subgraph IDV["REL-011 identity verification - order vs REL-014 G"]
    direction LR
    A5["PRC-05.S01 DETERMINISTIC request<br/>LBB-05 P"]
    X3["XC-03 Identity verification<br/>provider not replaced C - CON-005<br/>system and interface A/G"]
    R5["PRC-05.S03 DETERMINISTIC<br/>INF-07 recorded"]
    H5["PRC-05.S04 HUMAN STK-005<br/>non-clear results<br/>conclusions G - destination G OQ-104<br/>audit path GAP CTL-005"]
    D6["PRC-06 due diligence - REL-012"]
    A5 -->|"INF-02 request input W"| X3
    A5 -.->|"INF-06 candidate input only - transmission G"| X3
    X3 -->|"INF-07 result W"| R5
    R5 -->|"verified"| D6
    R5 -->|"failed, inconclusive or referred"| H5
  end
  subgraph SCR["REL-014 screening - order vs REL-011 G"]
    direction LR
    A7["PRC-07.S01 DETERMINISTIC request<br/>LBB-05 P"]
    X4["XC-04 Screening<br/>no confirmed non-replacement constraint<br/>system and interface A/G"]
    P7["PRC-07.S03 AI_ASSISTED AI-004<br/>only if DEC-006 permits - D"]
    H7["PRC-07.S04 HUMAN_DECISION DR-03 STK-008<br/>every potential match - AIB-003 C"]
    I10["INF-10 Alert Disposition Record"]
    A7 -->|"INF-02 request input W"| X4
    X4 -->|"INF-09 result W"| H7
    X4 -.->|"INF-09 - conditional"| P7
    P7 -.->|"evidence preparation - advisory"| H7
    H7 --> I10
  end
  EXIT["VS-04 exit condition - identity verified, DD met,<br/>all alerts dispositioned, no unresolved escalation<br/>an exit condition, not an ordering"]
```

### LOCAL-M4a: Evidence assembly, human review, decision and escalation

**Legend.** A solid arrow is evidenced W. A dashed arrow is advisory AI context, or a destination that is G. The escalation hold has **no outgoing transition**, because the release condition is G (TOQ-005). XC-05 sends no return.

```mermaid
flowchart LR
  I03["INF-03"]
  I04["INF-04"]
  I07["INF-07"]
  S1["PRC-06.S01 DETERMINISTIC<br/>DD requirements - CDD policy G"]
  S2["PRC-06.S02 HUMAN STK-005<br/>assemble evidence"]
  I08["INF-08 Due Diligence File"]
  D9["PRC-06.S04 HUMAN_DECISION DR-09"]
  RR["PRC-08.S01 DETERMINISTIC rating<br/>methodology G"]
  I10["INF-10 Alert Disposition Record"]
  I11["INF-11 Customer Risk Rating"]
  O5["PRC-08.S04 HUMAN_DECISION DR-05 override"]
  ESC["PRC-07.S05 HUMAN_DECISION DR-04 STK-008"]
  X5["XC-05 Financial-crime investigation<br/>outside scope C - SCP-OUT-011<br/>system and interface A/G"]
  HOLD["Application held at VS-04<br/>BR-013, CTL-009 W<br/>release condition G - TOQ-005"]
  I22["INF-22 Approval Matrix - content D DEC-005"]
  AUTH["PRC-10.S02 DETERMINISTIC authority"]
  SUM["PRC-10.S03 AI_ASSISTED AI-007<br/>context only"]
  DEC["PRC-10.S04 HUMAN_DECISION DR-01 STK-006<br/>AIB-001 C"]
  I13["INF-13 Onboarding Decision Record"]
  REF["Referral pathway - destination G OQ-104"]
  I03 --> S2
  I04 --> S2
  I07 --> S2
  I07 --> S1
  S1 --> I08
  S2 --> I08
  I08 --> D9
  D9 --> I08
  I08 -->|"REL-019"| RR
  I10 -->|"REL-018"| RR
  RR --> I11
  I11 -->|"REL-020 - loop end condition G DEC-010"| S1
  I11 --> O5
  O5 --> I11
  I10 --> ESC
  ESC -->|"INF-10 - REL-017 one-way W"| X5
  ESC --> HOLD
  I22 --> AUTH
  AUTH --> DEC
  I08 --> DEC
  I10 --> DEC
  I11 -->|"REL-025"| DEC
  SUM -.->|"advisory"| DEC
  DEC --> I13
  I13 -.->|"refer"| REF
```

### LOCAL-M4b: Establishment branches to core banking and CRM

**Legend.** The two branches have **no relative order, concurrency or compensation** (G). An arrow is not a transaction. "Completion condition G" means the source does not say which external results must be present before PRC-11.S04 (SAD-005 TC-04).

```mermaid
flowchart LR
  I13["INF-13 Onboarding Decision Record"]
  GATE["PRC-11.S01 DETERMINISTIC execution gate<br/>AIB-002 C - CTL-015 W - DR-02<br/>no human release step modelled"]
  REQ["PRC-11.S02 DETERMINISTIC request<br/>inputs INF-02 and INF-13 - LBB-09 P<br/>no AI write path - AIB-005 C"]
  X1["XC-01 Core banking<br/>not replaced C - CON-002<br/>system and interface A/G"]
  X2["XC-02 CRM / customer master<br/>not replaced C - CON-002<br/>system and interface A/G"]
  R1["XC-01 result semantics G"]
  R2["XC-02 result semantics G"]
  ACT["PRC-11.S03 and S04<br/>INF-14 produced - activation recorded<br/>conditional activation D - DEC-012"]
  E14["E14 W - held at VS-07, INF-12 raised,<br/>human resolves DR-08 - N-07 authority mismatch"]
  COM["PRC-12 via REL-040"]
  I13 -->|"REL-036 approve"| GATE
  GATE --> REQ
  REQ -->|"REL-037 request - content G"| X1
  REQ -->|"REL-038 INF-02 W"| X2
  X1 -.-> R1
  X2 -.-> R2
  R1 -.->|"completion condition G"| ACT
  R2 -.->|"completion condition G"| ACT
  ACT -->|"INF-14"| COM
  E14
```

### LOCAL-M5: AI contributions, governance and audit-record information

**Legend.** A solid arrow is W or C evidence. A dashed arrow is P, G or D. LBB-16 is a **P proposal** (VP-14). The audit node covers only the paths modelled in ARC-005. It does not mean every event is audited.

```mermaid
flowchart LR
  AI1["PRC-03.S01 AI-001<br/>INF-16 output listed"]
  AI2["11 other AI_ASSISTED steps<br/>INF-16 output not listed at step level"]
  B16["LBB-16 AI Execution Boundary - P proposal"]
  I16["INF-16 AI Contribution Record<br/>master BC-10.02"]
  REV["PRC-16.S02 HUMAN STK-010<br/>thresholds D - DEC-007"]
  I21["INF-21 AI Performance Assessment"]
  SUS["PRC-16.S03 HUMAN_DECISION DR-12"]
  FB["PRC-13.S05 manual fallback<br/>controls never skipped - AIB-009 C"]
  AUD["BC-10.02 decision audit - LBB-12 P<br/>scope - AIB-007 C, REQ-036 W, specific process records"]
  DRS["Decision records INF-08, INF-10, INF-11,<br/>INF-12, INF-13, INF-14, INF-22"]
  GAPS["Not established - DR-06, DR-07, DR-10, DR-11 paths D TDEC-008<br/>CTL-005 identity review GAP - consent no CTL"]
  X6["XC-06 MRM / AI governance<br/>existence G - OQ-006"]
  P18["PRC-18 decision audit review STK-006<br/>CTL-028 PROPOSED"]
  RET["Audit-record retention G<br/>no XC-09 relationship - distinct from REL-078"]
  AI1 -->|"AIB-007"| I16
  AI2 -->|"recording required - AIB-007 C, BR-028"| I16
  B16 -.->|"P - records each invocation"| I16
  I16 -->|"PRC-16.S01 and S02"| REV
  REV --> I21
  I21 --> SUS
  SUS -->|"fallback instruction - no ARC-005 REL - CTL-025 GAP"| FB
  I21 -->|"REL-072"| AUD
  DRS -->|"REL-064 to REL-071"| AUD
  I16 -->|"mastered in BC-10.02"| AUD
  GAPS -.->|"not modelled"| AUD
  I21 -.->|"REL-076 dependency only - direction G"| X6
  AUD -->|"PRC-18.S02 retrieval"| P18
  AUD -.-> RET
```

### LOCAL-M6: Consent, privacy, retention, IAM and provider dependencies

**Legend.** An **undirected line** is an ARC-005 `DEPENDS_ON_EXTERNAL` dependency (W). The label says which way the dependency runs. **The line is not an information flow. Information direction is G.** A solid arrow is an evidenced internal flow (W). LBB-12 is deliberately not connected to XC-09.

```mermaid
flowchart LR
  C1["PRC-01.S02 records INF-03 - W"]
  L01["LBB-01 / BC-01.04 consent"]
  L06["LBB-06 / BC-02.04 evidence"]
  L08["LBB-08 / BC-06.02 approval authority"]
  L05["LBB-05 / BC-10.05 provider management"]
  X7["XC-07 Data protection and privacy<br/>existence and interface G"]
  X9["XC-09 Records retention<br/>existence and interface G"]
  X8["XC-08 Identity and access management<br/>existence and interface G"]
  X34["XC-03 and XC-04 providers"]
  STK["STK-014 - PRC-19.S01 to S03 - human activity W"]
  FBK["Provider fallback - PRC-19.S02 W<br/>mechanism, coverage and operating conditions G"]
  N12["LBB-12 audit-record retention<br/>no XC-09 relationship - G"]
  N18["E18 W - cannot pass VS-01 without consent<br/>withdrawal after start G - TOQ-011"]
  C1 -->|"REL-004"| L06
  L01 ---|"REL-077 BC-01.04 depends on XC-07 W<br/>INF-03 direction G - no CTL - no audit path<br/>AIB-008 is not consent"| X7
  L06 ---|"REL-078 BC-02.04 depends on XC-09 W<br/>no INF named G - INF-04 and INF-08 P candidates<br/>periods G OQ-011"| X9
  L08 ---|"REL-079 BC-06.02 depends on XC-08 W<br/>INF-22 direction G - validation exchange P"| X8
  L05 ---|"REL-074 and REL-075 W<br/>modelled dependency - system exchange not evidenced"| X34
  STK --> FBK
```

### LOCAL-M7: Exception and failure paths (IF-01 to IF-12)

**Legend.** Each IF node points to the behaviour the baseline establishes (W or C), or to the item that is still open. "Held" nodes have no exit unless the source gives one.

```mermaid
flowchart TB
  F01["IF-01 IDV or screening provider unavailable"] --> B01["Affected applications held - no check skipped - W E06, BR-034<br/>CTL-006 is a BASELINE_MITIGATION from open RSK-010<br/>in-flight handling G - TOQ-003"]
  F02["IF-02 failed, inconclusive or referred verification"] --> B02["Human review STK-005 - W<br/>conclusions G - destination G - audit GAP"]
  F03["IF-03 screening potential match"] --> B03["Human disposition DR-03 - C/W - held at VS-04"]
  F04["IF-04 unresolved financial-crime escalation"] --> B04["Held at verification stage - W - no exit shown<br/>release condition G - TOQ-005"]
  F05["IF-05 core banking or CRM unavailable"] --> B05["E14 W - held at VS-07 - INF-12 raised - DR-08"]
  F06["IF-06 partial establishment"] --> B06["Ordering, reconciliation and recovery G - IRK-01"]
  F07["IF-07 privacy or consent integration failure"] --> B07["None established<br/>P - do not proceed past consent if it cannot be recorded"]
  F08["IF-08 retention service unavailable"] --> B08["None established - OQ-011"]
  F09["IF-09 IAM or authority validation unavailable"] --> B09["No AI substitute - C AIB-001<br/>P - decision waits - delegation G EG-16"]
  F10["IF-10 AI governance reporting unavailable"] --> B10["AI fallback independent - C AIB-009<br/>P - reporting deferred"]
  F11["IF-11 audit recording failure"] --> B11["AIB-007 C and REQ-036 W must be recorded<br/>P - step not complete without its record - not a baseline rule"]
  F12["IF-12 provider service degradation"] --> B12["CTL-030 monitoring - BASELINE_MITIGATION<br/>STK-014 review W - fallback per PRC-19.S02"]
```

---

## 8. External Relationships and Data Dependencies (all 11 REL IDs, 10 groups)

The ARC-005 direction is always the **dependency** direction. Information direction is taken only from OPS-002 steps.

| Group | REL | Dependency (ARC-005, W) | Information direction | XC existence / interface | Constraint | DEC-011 | Must preserve |
|---|---|---|---|---|---|---|---|
| G01 | REL-011 | BC-03.01 → XC-03, INF-07, HIGH | INF-02 request input (W, PRC-05.S01). INF-06 is identified as a candidate request input in PRC-05.S01; external transmission is not confirmed by the available baseline (G). INF-07 result in (W, PRC-05.S02). | A / G (ASM-005, DEP-004, OQ-007) | Provider not replaced C (CON-005) | D, applicable | Non-clear result → human review (W). No ordering with REL-014. |
| G02 | REL-014 | BC-03.03 → XC-04, INF-09, HIGH | INF-02 request input (W, PRC-07.S01). INF-09 result in (W, PRC-07.S02) | A / G (ASM-006) | No equivalent confirmed constraint | D, applicable | Every potential match → human disposition (C/W). No ordering with REL-011. |
| G03 | REL-017 | BC-03.05 → XC-05, INF-10, HIGH | INF-10 out (W, handoff from PRC-07.S05, which cites REL-016: IQ-01) | A / G | Outside scope C (SCP-OUT-011) | Conditional/G | Return semantics, resolution evidence and release authority **G**. The unresolved escalation blocks progress. **No release transition is invented.** |
| G04 | REL-037 | BC-07.01 → XC-01, INF-14, HIGH | Request W. Content **G**. INF-14 is associated with establishment and activation. INF-13 is a gate input; whether it is sent externally is G. | A / G (ASM-003, DEP-003) | Not replaced C (CON-002) | Conditional/G | Deterministic gate (C/W). Order and concurrency relative to REL-038: G. |
| G05 | REL-038 | BC-07.01 → XC-02, INF-02, HIGH | INF-02 out (W) for the customer-master creation request. The result content is G. | A / G (ASM-004) | Not replaced C (CON-002) | D, applicable | Matching or duplicate handling G |
| G06 | REL-076 | BC-10.03 → XC-06, INF-21, HIGH | **G** | Existence **G** (OQ-006, DEP-005) | — | Not established | Content and semantics G |
| G07 | REL-077 | BC-01.04 → XC-07, INF-03, HIGH | **G**. Dependency only. | G | — | D, applicable to INF-03. Whether any exchange happens is G. | Trigger, semantics, control, outcome and failure G. **AIB-008 is not consent.** |
| G08 | REL-078 | BC-02.04 → XC-09, no INF, MEDIUM | **G**. No named INF. INF-04 and INF-08 are P candidates only. | G | — | Conditional/G | OQ-011 G. **Evidence retention ≠ LBB-12 audit retention.** |
| G09 | REL-079 | BC-06.02 → XC-08, INF-22, MEDIUM | **G**. ARC-005 is a one-way dependency. A two-way validation exchange is **P only**. | G | — | Not established | DEC-005 D |
| G10 | REL-074 | BC-10.05 → XC-03, no INF, MEDIUM | No named data exchange. Confirmed system interface: none. | A / G | CON-005 C | Not established | PRC-19.S01 to S03 is human service-management activity by STK-014 |
| G10 | REL-075 | BC-10.05 → XC-04, no INF, MEDIUM | As REL-074 | A / G | — | Not established | As REL-074 |

**Provider fallback.** This is the exact baseline wording: "The process provides for maintaining and invoking provider fallback arrangements (PRC-19.S02, W). The specific fallback mechanism, provider coverage and operating conditions remain G."

---

## 9. Security, Privacy and Information Governance

| Topic | What the evidence supports | Status | Open items |
|---|---|---|---|
| Sensitivity | ARC-005 hypotheses only (see §3). No bank classification scheme exists. | A | EG-7, CON-009 |
| Untrusted content | INF-02 and INF-04 are untrusted. AI must never treat them as instructions (AIB-008, REQ-038, CTL-021). The CTL-021 recording is a **GAP**. What evidence of isolation to keep is G (EG-15). Main risk: RSK-016. | C / W / G | EG-15 |
| Least privilege and no AI write path | AIB-005 and CON-004 (C). REQ-030. CTL-032 is a BASELINE_MITIGATION with a recording GAP. Establishment requests come only from deterministic steps (PRC-11.S02). | C / W | Enforcement design: a later task |
| Access and identity | Decision records carry the decision-maker (INF-10, INF-13 definitions; REQ-036). XC-08 dependency only (REL-079). Role mapping and delegation G. | W / G | DEC-005, EG-16 |
| Privacy and consent | Internal consent recording W (PRC-01.S02, REL-004, BR-002 gate, E18). **No consent control and no audit path** (N-16, QR-11). External exchange G (REL-077). Withdrawal G (TOQ-011). Consent content A (ASM-105, ASM-013). | W / G / A | OQ-002, DEC-102, IRK-02 |
| Integrity and data quality | Source linkage (REQ-007). Human verification of critical fields (DR-06, CTL-002). Confidence used only for routing (AIB-004). Rules take precedence (AIB-006, CTL-020). Discrepancies decided by a human (DR-07). Whether extraction errors can reach customer records is **G** (RSK-001, DF-U01). | C / W / G | Tolerances, field list |
| Provenance | INF-05 (source location and verification state). INF-16 (inputs reference, version, human action: AIB-007). AI summaries cite sources (REQ-045) and are never evidence (CTL-022). The methodology version is **G** (N-16). | C / W / G | EG-12 |
| Decision and AI recording | The scope is **only**: AIB-007 (C), REQ-036 (basis ESTABLISHED_IN_WORKING_BASELINE, so W), and specific process records (PRC-05.S03, PRC-11.S04, REL-071). **Not** every exchange or event. DR-06, 07, 10 and 11 paths D (TDEC-008). CTL-005, 006 and 030 GAPs. | C / W / D / G | IF-11 proposal P |
| Disclosure outside the bank | External flows carrying data hypothesised as personal: INF-02 to XC-03, XC-04 and XC-02 (W), and INF-07 from XC-03. Telling the applicant about an escalation is G. | W / G | DEC-011 |
| AI training use | The RSK-006 mitigation text says "no use of customer data to train external models without explicit approval". It is a **risk mitigation**, not an adopted control. | A / P | DEC-007 |
| Secure fallback | AI fallback never skips controls (AIB-009, CTL-025, REQ-039). Provider unavailability means a hold, never an approval without the check (BR-034 W, with the CTL-006 caveat). | C / W | TOQ-003 |
| Not defined, and not invented here | Encryption, key management, masking, tokenisation, DLP, privacy notices, legal basis | — | **No compliance is claimed** (OQ-002, OQ-017) |

---

## 10. Information Lifecycle, Retention and Residency

### 10.1 Lifecycle, by stage

| Stage | Evidenced for | Not evidenced (G) |
|---|---|---|
| Capture | INF-01, 02, 03, 04 (applicant steps). INF-15 responses (REL-032). External results INF-07 and INF-09. | Channels (DEC-004, DEP-008) |
| Use and update | §5 and §6. INF-01, 05, 06, 08, 10, 11, 12, 13, 14, 19 and 21 are updated at named steps. | Re-verification after a change (TOQ-004) |
| Disclosure | §8 (external), INF-15 and INF-19 to the applicant | Message content concept (DF-U03) |
| Evidence | INF-08 aggregates INF-03, 04 and 07 (PRC-06.S02). REL-004, REL-013 to BC-02.04. | — |
| Decision | DR-01, DR-03 to 09, DR-12, DR-13 outputs (§6) | — |
| Retention | BR-033 is an **OPEN_RULE_QUESTION** (BANK_SPECIFIC_POLICY) for INF-08, INF-13 and INF-16. OQ-011 asks about onboarding evidence, decision records and AI interaction logs. REL-078 is evidence-related only. LBB-12 has no retention relationship. | **All periods and regimes** (OQ-011, CON-009, IRK-04) |
| Disposal and deletion | **Nothing.** REQ-034 closes open work for withdrawn or lapsed applications. Retention and disposal are G (TOQ-007, BR-029). | Everything |

### 10.2 DEC-011 applicability, by concept

DEC-011 is **OPEN** (owner STK-012). This table neither resolves it nor implies any location. The method extends SAD-005 TC-06 to internal processing.

| Applicability | INF |
|---|---|
| **D, applicable** (personal hypothesis) | INF-01, 02, 03, 04, 05, 07, 15. This includes AI processing of INF-04 and INF-05 (AI-001), where RSK-017 applies. |
| **Conditional/G** (confidential control; personal content not established) | INF-08, 09, 10, 11, 13, 16, 20. **LOCAL P observation:** INF-08 is defined as including evidence, and INF-16 includes "inputs". Both may carry personal data. This needs STK-012 confirmation. |
| **Not established** (internal hypothesis) | INF-06, 12, 14, 17, 18, 19, 21, 22. **LOCAL P observation:** INF-06, 12, 14 and 19 are records about a specific application. Whether that makes them personal depends on EG-7. |

---

## 11. Failure and Exception Data-Flow Analysis (IF-01 to IF-12)

The scenario meanings and statuses below are as SAD-005 §10 and SAD-006 record them. For every scenario, retry, timeout, compensation, rollback, deletion, recovery, RTO, RPO and SLA are **G** (OQ-008, OQ-009, TDEC-002).

| IF | Scenario | Flows affected | What the baseline establishes for data | P | G |
|---|---|---|---|---|---|
| IF-01 | IDV or screening provider unavailable | DF-X01, X02 | INF-07 and INF-09 are not produced. Affected applications held. No check skipped. Never approved without the check (W: E06, BR-034. CTL-006 is a BASELINE_MITIGATION from open RSK-010). The process provides for maintaining and invoking provider fallback arrangements (PRC-19.S02, W). The specific fallback mechanism, provider coverage and operating conditions remain G. | Held work visible in the LBB-07 queue | In-flight handling (TOQ-003), resumption |
| IF-02 | Failed, inconclusive or referred verification | DF-07 | INF-07 goes to human review (W) | — | Conclusions, destination, **audit path** |
| IF-03 | Screening potential match | DF-09, DF-10 | INF-09 → INF-10 by human disposition (C/W) | — | Categories. DEC-006 |
| IF-04 | Unresolved financial-crime escalation | DF-X03 | INF-10 out. Application held (W) | — | **Release**, return (TOQ-005) |
| IF-05 | Core banking or CRM unavailable | DF-X04, X05 | INF-14 not produced. E14: INF-12 raised, held at VS-07, DR-08 (W). N-07. | — | DEP-003 |
| IF-06 | Partial establishment | DF-X04, X05, DF-15 | No active account outside the workflow (CTL-015) | — | **Whether XC-01 and XC-02 end up consistent** (IRK-01) |
| IF-07 | Privacy or consent integration failure | DF-X07 | None | Do not proceed past consent if consent cannot be recorded (needs a decision) | All |
| IF-08 | Retention service unavailable | DF-X08 | None | — | All (OQ-011) |
| IF-09 | IAM or authority validation unavailable | DF-X09, DF-22 | No AI substitute (C). Authority from the matrix (W). | Decision waits | Delegation (EG-16) |
| IF-10 | AI governance reporting unavailable | DF-X06 | AI fallback independent of reporting (C) | Reporting deferred | XC-06 existence |
| IF-11 | Audit recording failure | All | AIB-007 (C) and REQ-036 (W) records must exist. CTL-033 is a BASELINE_MITIGATION with a GAP. | The step should not complete without its record (**P, not a baseline rule**) | Behaviour for other records |
| IF-12 | Provider service degradation | DF-X10, X11 | Monitoring (CTL-030 BASELINE_MITIGATION). STK-014 review (W). Same fallback sentence as IF-01. | — | DEP-004 |

**Internal exceptions that affect data flows (OPS-003, W)**

| Exception | What happens |
|---|---|
| E02 | Override flag set |
| E03, E04 | Routed to a human |
| E11 | The rule prevails, with manual fallback |
| E18 | Consent gate |
| E19 | Delivery failure recorded against the application |
| E20 | State restored through the governed workflow. No check skipped. |

---

## 12. Traceability Matrix

All LBB entries are P. The SOL is the ARC-007 anchor for the master capability.

| INF | Master BC → SOL | Internal REL (ARC-005) | PRC | LBB (P) | VS | CTL (OPS-007) | External REL | LOCAL |
|---|---|---|---|---|---|---|---|---|
| INF-01 | BC-02.05 → SOL-15 | 001, 002 | 01, 02, 13 | 01, 11 | 01, 02 | — | — | DF-01, TV-02 |
| INF-02 | BC-01.03 → SOL-01, 02 | 003, 008 | 02, 04 to 07, 10, 11 | 01, 03, 05, 09 | 02 | 021 | 011, 014, 038 | DF-03, X01, X02, X05 |
| INF-03 | BC-01.04 → SOL-03 | 004 | 01, 06 | 01 | 01 | none | 077 | DF-02, X07, U06 |
| INF-04 | BC-02.01 → SOL-05 | 006 | 02, 03, 06 | 01, 02, 06 | 02, 03 | 002, 004, 021 | (078 P) | DF-04, TV-04 to 08 |
| INF-05 | BC-02.02 → SOL-06 | 007 | 03, 04 | 02, 03, 06 | 03 | 001, 002 | — | DF-05, U01 |
| INF-06 | BC-02.03 → SOL-07, 08 | 009, 010 | 02, 04, 05 | 03, 04, 05, 06 | 02, 03 | 003, 023 | (011 candidate) | DF-06 |
| INF-07 | BC-03.01 → SOL-09 | 012 | 05, 06 | 03, 05, 06 | 04 | 005 | 011 | DF-07, X01, U09 |
| INF-08 | BC-03.02 → SOL-07 | 013, 019, 064 | 06, 08, 10, 17, 18 | 04, 06, 08 | 04 | 007, 023, 028 | (078 P) | DF-08 |
| INF-09 | BC-03.03 → SOL-09 | 015 | 07 | 05, 06 | 04 | 008 | 014 | DF-09, X02 |
| INF-10 | BC-03.04 → SOL-10 | 016, 018, 065, 066 | 07, 08, 10, 18 | 06, 08, 12 | 04 | 008, 009, 023, 028 | 017 | DF-10, X03 |
| INF-11 | BC-04.01 → SOL-07 | 020, 021, 023, 024, 025, 067 | 06, 08, 10, 17, 18 | 04, 06, 08, 12 | 04 | 010, 023, 028 | — | DF-11, U10 |
| INF-12 | BC-05.01 → SOL-07, 11 | 026, 027, 068 | 09, 18 | 04, 07, 13 | 05 | 011, 012, 023, 028, 029 | — | DF-12 |
| INF-13 | BC-06.03 → SOL-12 | 036, 039, 041, 070 | 10, 11, 12, 17, 18 | 08, 09, 12, 15 | 06 | 013, 015, 023, 028 | (037 gate) | DF-14 |
| INF-14 | BC-07.02 → SOL-13 | 040, 071 | 11, 12, 18 | 09, 12 | 07 | 015, 028 | 037 | DF-15, X04 |
| INF-15 | BC-08.03 → SOL-14 | 031, 032 | 09, 02 | 10 | 05 | 011 | — | DF-13 |
| INF-16 | BC-10.02 → SOL-16 | 053 to 063 | 03, 16, 18 (and all AI steps) | 12, 13, 14, 15, 16 | cross | 001, 018, 019, 020, 022, 024, 026, 028, 032 | — | DF-20, U02 |
| INF-17 | BC-10.01 → SOL-07 | 047 to 052, 080 to 082 | 15 | 04 | cross | 016 | — | DF-18 |
| INF-18 | BC-09.02 → SOL-17 | 045, 046 | 14 | 13 | cross | 026, 033 | — | DF-17 |
| INF-19 | BC-09.01 → SOL-15 | 042, 043, 044 | 01, 02, 09 to 14 | 10, 11, 13 | cross, 08 | 006, 012, 018, 025, 029 | — | DF-16 |
| INF-20 | BC-10.04 → SOL-19 | 073 | 15, 17 | 15 | cross | 027 | — | DF-19 |
| INF-21 | BC-10.03 → SOL-18 | 072 | 13, 16, 18 | 14 | cross | 024, 025, 026, 028, 031 | 076 | DF-21, X06 |
| INF-22 | BC-06.02 → SOL-12 | 035, 069 | 10, 18 | 04, 08 | 06 | 013, 014, 028 | 079 | DF-22, X09 |

**Coverage checks**

| Item | Result |
|---|---|
| INF-01 to INF-22 | All 22 present, once each |
| SOL-01 to SOL-19 | All 19. SOL-04 is not a master; it appears through PRC-02.S03 and DF-U02. |
| LBB-01 to LBB-16 | All 16 |
| VS-01 to VS-08 | All 8 |
| CTL-001 to CTL-033 | All 33. CTL-017 and CTL-030 have no INF. |
| REL IDs | All 11 external. Internal REL-001 to REL-082 with a named INF are covered. REL-005, 022, 028, 029, 030, 033 and 034 name no INF and are dependencies only. |
| IF-01 to IF-12 | All 12 |
| AIB-001 to AIB-010 | All 10 (§9 and §6) |

---

## 13. Assumptions, Proposed Interpretations, Decisions, Dependencies and Gaps

| Type | Items |
|---|---|
| **A** | ASM-003, 004, 005, 006 (external systems and providers); ASM-007 (CDD policy and methodology as rules); ASM-013 (e-consent); ASM-105 (consent recording); TASM-007 (mitigations treated as working-baseline rules); all ARC-005 sensitivity hypotheses; RSK-006 mitigation wording |
| **P** (LOCAL or SAD) | Every LBB attribution; LBB-16 (VP-14); use of INF-17 at rule steps (DF-18); REL-079 validation exchange (DF-U12); REL-078 candidates INF-04 and INF-08; IF-01, 07, 09, 10 and 11 proposals; DEC-011 observations in §10.2 |
| **D** | DEC-005 (matrix), DEC-006 (AI in alert review), DEC-007 (AI thresholds), DEC-008 (build, buy or reuse; integration placement VP-13), DEC-010 (methodology governance), DEC-011 (residency; AD-2, VP-10), DEC-012 (conditional activation), DEC-101 (owners: EG-11), DEC-102 (scope of five capabilities), DEC-103, DEC-104, TDEC-002, TDEC-008 (AD-11, VP-11) |
| **Dependencies** | DEP-001 (policy, matrix), DEP-002 (operational data), DEP-003 (core banking and CRM interfaces), DEP-004 (providers), DEP-005 (AI governance), DEP-008 (channels, templates) |
| **G** | OQ-002, OQ-006, OQ-007, OQ-008, OQ-009, OQ-011, OQ-014, OQ-016, OQ-017, OQ-102, OQ-104; TOQ-003, 004, 005, 006, 007, 008, 009, 010, 011, 012; Q-02, Q-03; EG-6, 7, 11, 12, 13, 14, 15, 16; N-16; QR-11; DF-U01 to U11 and U13 |
| **Risks** | RSK-001, 006, 008, 010, 011, 016, 017; IRK-01 to IRK-06 |

---

## 14. Quality and Consistency Review

### 14.1 Findings

Each finding is reported. **No source has been corrected.** Q-01 to Q-15 are findings; Q-16 to Q-18 are notes for the reviewer.

| LOCAL-Q | Finding | Where | Treatment |
|---|---|---|---|
| Q-01 | The OPS-002 handoff PRC-11.S02 → XC-01 names INF-14, but INF-14 is produced at S03 and S04 | OPS-002 PRC-11 | Content of the request to XC-01 is G. INF-14 kept as "associated". |
| Q-02 | The handoff PRC-07.S05 → XC-05 cites REL-016. ARC-005 has REL-017. (Same as SAD-005 IQ-01.) | OPS-002 | ARC-005 used |
| Q-03 | INF-16 is a listed step output only at PRC-03.S01. The 11 other AI_ASSISTED steps list none. | OPS-002 vs AIB-007, BR-028 | Obligation C. Step-level evidence G. |
| Q-04 | SAD-004 says LBB-03 consumes INF-07. The PRC-04 inputs are INF-02 and INF-05 only. | SAD-004 vs OPS-002 | Not evidenced |
| Q-05 | SAD-004 LBB-08 does not list INF-10 (DR-04 output) or INF-11 (DR-05 output) as created. SAD-003 §9 says "override via LBB-08". | SAD-004, SAD-003 | Reported |
| Q-06 | INF-03 consumers: SAD-003 §9 gives LBB-11 and "→ XC-07". SAD-004 lists none. OPS-002 shows BC-02.04 (REL-004) and PRC-06.S02. | SAD-003, SAD-004 | OPS-002 used. External direction G (as SAD-005 F-07). |
| Q-07 | SAD-003 §9 links INF-04 to XC-09. SAD-003 §11 lists LBB-12 for retention. | SAD-003 | SAD-005 TC-05 and IQ-06 apply (P and G) |
| Q-08 | The SAD-003 §9 heading says producer and consumer are P, but the Status column shows W | SAD-003 | Readers could take the attribution as W |
| Q-09 | SAD-004: LBB-13 consumes INF-12 and INF-16; LBB-15 consumes INF-16. PRC-14.S01 uses only INF-19, and PRC-17.S01 uses INF-13, 08 and 11. | SAD-004 | Partly supported by CTL-026 only |
| Q-10 | INF-17 and INF-22 have no producing LBB, and INF-22 has no producing OPS-002 step | SAD-004, OPS-002 | Producer side G |
| Q-11 | The GOVERNED_BY relationships carrying INF-16 and INF-17 give dependency direction. Information use is evidenced only partly. | ARC-005 | Use is P where not evidenced |
| Q-12 | The SAD-002 context diagram labels dependency arrows with INF IDs (for example "INF-03 · REL-077"). In the lines inspected, no note says these arrows are not information direction. | SAD-002 ~lines 100 to 136 | Could be read as data flow. Needs a check. |
| Q-13 | PRC-01 numbers consent S02 and pre-qualification S03, but TOQ-012 leaves their order open | OPS-002 | Shown unordered |
| Q-14 | PRC-07.S02 is "XC-04 (STK-019)", but the ARC-002 XC-04 owner is STK-008 | OPS-002 vs ARC-002 | Reported |
| Q-15 | OPS-004 REQ statuses are PROPOSED, with basis ESTABLISHED_IN_WORKING_BASELINE for REQ-007 and REQ-036 | OPS-004 | Treated as W, as SAD-005 does |
| Q-16 | The brief calls the Task 4.4 output "accepted". SAD-005 is DRAFT. | GC-3 | Not called accepted |
| Q-17 | The Task 4.3 reconciliation version is unavailable | GC-2 | Disclosed |
| Q-18 | Sources not inspected (§2.2) may hold evidence relevant to these flows | §2.2 | Disclosed limitation |

### 14.2 Acceptance criteria

| Criterion | Result |
|---|---|
| All 22 INF present once in the canonical catalogue | Met (§3) |
| Every direction is evidenced or marked G | Met (§4, §5, §8) |
| Dependency direction kept separate from information direction | Met (§2.3, §8, M6) |
| Origins, destinations and purposes clear or marked unknown | Met (§4) |
| Transformations backed by the source, or marked G or P | Met (§6) |
| Task 4.4 qualifications preserved | Met (§8). The fallback sentence is verbatim. |
| Security linked to controls or gaps | Met (§9) |
| No invented schema, field, system, owner, store, interface or technology | Met |
| Retention and residency left open | Met (§10) |
| No AI boundary weakened | Met. All AIB items are kept as C. |
| Narrative, inventory, diagrams and traceability agree | Checked by cross-reading. Diagrams checked as source only; not parsed or rendered. |
| Source limitations disclosed | Met (§2.2, Q-18) |
| AUTH-029 read-only restriction | Met for the analysis. This file was then saved on the reviewer's separate written instruction of 2026-11-27, which is not yet recorded in GOV-001. |

---

## 15. Recommendations for Human Review

1. **Decide whether to raise a PCR or Task 03 correction** for Q-01 (INF-14 on the XC-01 request), Q-03 (INF-16 step outputs) and Q-14 (STK-019 vs STK-008). Follow CLAUDE.md §8.
2. **Reconcile the information attributions in SAD-003 and SAD-004** with OPS-002 (Q-04 to Q-09). This should happen before Task 4.6 diagrams use them.
3. **Ask STK-014 and STK-002 about DF-U01.** Do verified extracted values (INF-05) ever update customer profile data (INF-02) sent to XC-02? This is RSK-001.
4. **Ask STK-012** to confirm which concepts are personal (§10.2), and to progress DEC-011 and EG-7.
5. **Ask STK-007 and STK-012** to answer OQ-011 and TOQ-007, covering retention **and** disposal, separately for evidence (REL-078) and audit records (LBB-12).
6. **Decide on consent.** Should consent have a control, an audit path and withdrawal propagation? This covers QR-11, TOQ-011 and IRK-02.
7. **Decide TDEC-008, and whether CTL-005 needs an audit path** (DF-U08, DF-U09).
8. **Resolve the ordering and completion questions** before any sequence design: TOQ-012, TOQ-005 and the PRC-11.S04 completion condition.
9. **Name an information concept** for AI outputs and for templates and messages, if one is needed (DF-U02, DF-U03, CTL-017).
10. **Record the course roadmap's Task 4 sub-step definitions** in a governed source.
11. **Record this file's authorisation in GOV-001**, and decide whether README §2 and CLAUDE.md §11 should list SAD-008. Each needs its own approved change (CLAUDE.md §8).

---

## 16. Handover to Task 4.6: Architecture Diagrams

| Item | Content |
|---|---|
| Roadmap wording | Only the title "Task 4.6: Architecture Diagrams" is known. Its definition must come from the roadmap. |
| Reusable inputs | LOCAL-M1 to M7 (source only, not rendered). The diagram-specific legends. The §12 traceability. |
| Conventions to keep | (1) An undirected line means a dependency only. (2) A dashed line means P, G or D. (3) No converging node that implies a combined completion rule. (4) The escalation hold has no exit. (5) IDV and screening are drawn unordered. (6) Consent and pre-qualification are drawn unordered. (7) LBB-12 is not connected to XC-09. (8) LBB-16 is labelled P. |
| Fix before reuse | Q-04 to Q-09 and Q-12 |
| Not established | Physical data architecture, stores, schemas, interfaces, protocols, timing, ordering, ownership, retention, residency |
| Carry forward | DF-U01 to U13. IF-06 to IF-11. IRK-01 to IRK-06. LOCAL-Q-01 to Q-18. §13. |

---

## Governance Statement

| Item | Position |
|---|---|
| Status | Task 4.5 working data-flow analysis / learning activity. DRAFT. |
| Authority | AUTH-029 for the analysis, subject to current repository governance. AUTH-030 does not cover this file. |
| Authority to save this file | Explicit written instruction of the project reviewer, 2026-11-27: "I authorize to save this as file in the current repository". **Not yet recorded in GOV-001** as an HRD or AUTH entry. |
| Formal human approval | Not obtained. Saving this file does not accept, validate or approve its content (README §3). |
| Repository modifications | This file only (`docs/solution/SAD-008-logical-data-flow-models.md`, new). README, CLAUDE.md, GOV-001, GOV-002 and every other artifact are unchanged. Nothing was staged or committed. |
| Implementation / deployment | Not performed |
| Technology, vendor, protocol, database or hosting selection | None |
| Physical data architecture / schema design | Not defined |
| Open decisions and gaps | Explicitly kept (§13) |
| Next activity | Task 4.6: Architecture Diagrams, subject to human review |

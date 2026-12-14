# SAD-001 — Architecture Requirements Assessment

| Attribute | Value |
|---|---|
| Document ID | SAD-001 |
| Version | 0.1.0 |
| Status | DRAFT — for human review. Not VALIDATED or APPROVED (README §3). |
| Date | 2026-11-25 |
| Authorisation | AUTH-030 (Task 04 deliverables), within AUTH-029; decision HRD-017 |
| Source | Task 4.1 working analysis prepared in session on 2026-11-24 |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Required reviewers | STK-002, STK-014, STK-007, STK-010 |
| Knowledge classification | Working architecture analysis. Not formal approval. No technology, vendor or protocol selected (AUTH-029). |

**Identifier conventions.** AD-n and EG-n are registered Task 04 prefixes (README §5, PCR-034):
- **AD-n** is a Task 04 architecture decision reference. Each one maps to an existing DEC, OQ or TDEC item.
- **EG-n** is a Task 04 information-gap reference.

Identifier values are kept exactly as in the working analysis (for example AD-1). All other identifiers are existing baseline IDs.

**Session label mapping.** The session labels Task 4.1, 4.2, 4.3 and 4.4 correspond to SAD-001, SAD-002, SAD-003 and SAD-005.

**Inputs.** The accepted Task 1 to Task 3 working baseline:
- **Task 1:** BIZ-001 to BIZ-008 (HRD-001).
- **Task 2:** ARC-001 to ARC-008 (HRD-011).
- **Task 3:** OPS-001 to OPS-009 (HRD-013, HRD-014, HRD-016).

**Status legend**

| Code | Meaning |
|---|---|
| **C** | Confirmed: a recorded human decision or a binding constraint (HRD-002; AIB and CON items in the accepted baseline) |
| **W** | Working baseline: accepted for progression, but proposed content. Not validated as bank fact. |
| **A** | Assumption: not validated, or pending external confirmation |
| **G** | Information gap: the baseline has no information |
| **D** | Decision requiring approval: open, and needs an accountable human |

> **Headline.** The baseline confirms *what must not happen* much more firmly than *what exists*. What is confirmed: the AI and automation boundaries, and the systems that are not replaced. What is not identified: any bank, product, channel, existing system, volume or regulatory instrument. Most enterprise-architecture inputs are therefore assumptions or gaps, and the solution must be shaped by constraints, not by known systems.

---

## 1. Business capabilities the solution must support

The capability map is ARC-002: 10 L1 and 40 L2 capabilities, all **W**.

| L1 | Capability | L2 capabilities and automation posture (ARC-002) |
|---|---|---|
| BC-01 | Customer Engagement and Application | Initiation (rules), pre-qualification (rules), information capture (rules), **consent and disclosure (BC-01.04, pending scope)**, guidance (AI-assisted) |
| BC-02 | Information and Evidence Management | Document capture quality (AI), interpretation and extraction (AI), validation and reconciliation (rules), evidence management (rules), application information (rules) |
| BC-03 | Identity Verification and Due Diligence | IDV coordination, CDD (human), screening coordination, alert review (human), financial-crime escalation (human) |
| BC-04 | Customer Risk Assessment | Rating (rules), explanation (AI), override (human) |
| BC-05 | Case and Exception Management | Detection (rules), triage and routing (AI), resolution (human), case preparation (AI), service-level management |
| BC-06 | Decisioning and Approval | Eligibility (rules), approval authority (human), decision management (human) |
| BC-07 | Account Establishment | Set-up coordination, activation control (rules) |
| BC-08 | Communication and Status | Status tracking, notifications, information requests (all rules) |
| BC-09 | Orchestration and Performance | Orchestration (rules), reporting, capacity planning, benefits measurement |
| BC-10 | Governance, Risk and Control | **Rule management (10.01)**, decision audit (10.02), **AI oversight (10.03)**, **QA (10.04)**, **provider management (10.05)** |

- **Scope is not settled for five capabilities.** BC-01.04, BC-10.01, BC-10.03, BC-10.04 and BC-10.05 are pending scope confirmation (**D**: DEC-102).
- **Owners are proposed, not confirmed.** Capability ownership in ARC-004 is proposed (**D**: DEC-101, DEC-103, DEC-104).
- **ARC-007 bridges to the solution.** It defines 19 solution capabilities, SOL-01 to SOL-19, that realise these capabilities. It defines **0 technical components**; that layer is Task 4 territory and is not yet defined.

## 2. Existing enterprise systems and applications

**G: no actual system is identified.** No bank is selected (CON-001), and the existing landscape is unknown:
- OQ-016: overlapping programmes.
- OQ-101 and OQ-102: enterprise capability model and current maturity.
- DEP-003: core banking and CRM interface capabilities.

The baseline models only *business-level external capabilities*. None has a named product, vendor or interface.

| Ref | External capability | Owner (ARC-002, proposed) | Basis | Status |
|---|---|---|---|---|
| XC-01 | Core banking account management (system of record for accounts) | STK-014 | ASM-003; not replaced (CON-002, SCP-OUT-001) | **A** for existence (ASM-003) and **G** for the interface; **C** for not replaced |
| XC-02 | CRM / customer master | STK-014 | ASM-004; not replaced (CON-002, SCP-OUT-002) | **A** for existence (ASM-004) and **G** for the interface; **C** for not replaced |
| XC-03 | Identity verification services (existing providers) | STK-019 | ASM-005; not replaced (CON-005, SCP-OUT-005) | **A** for existence (ASM-005) and **G** for the interface; **C** for provider not replaced |
| XC-04 | Screening services | STK-008 | ASM-006 | **A** for existence (ASM-006) and **G** for the interface |
| XC-05 | Financial crime investigation and reporting | STK-008 | SCP-OUT-011 (outside scope) | **A/G** |
| XC-06 | Enterprise model risk management / AI governance | STK-010 | DEP-005, OQ-006 | **G**: existence not confirmed (OQ-006 asks whether it exists) |
| XC-07 | Enterprise data protection and privacy | STK-012 | DEC-011, RSK-006 | **G** for existence and interface |
| XC-08 | Enterprise identity and access management | STK-011 | CON-004 | **G** for existence and interface |
| XC-09 | Enterprise records retention | STK-007 | OQ-011 | **G** for existence and interface |

## 3. Key users, stakeholders and external actors (BIZ-003, W)

| Group | Stakeholders |
|---|---|
| **Customer (external actor)** | STK-003 Applicant |
| **Operational users** | STK-004 front-line and assisted-channel staff; STK-005 operations analyst; STK-006 supervisor; STK-008 screening and financial-crime reviewers; STK-016 contact centre |
| **Decision holders and approvers** | STK-001 sponsor; STK-002 business owner; STK-007 Compliance; STK-008 Financial Crime / AML; STK-009 Risk; STK-010 MRM / AI governance; STK-012 Privacy; STK-015 Product |
| **Architecture and technology** | STK-014 Enterprise / Solution Architecture and platform owners; STK-011 Information Security; STK-018 Data and Analytics |
| **Assurance** | STK-013 Internal Audit; STK-017 Legal |
| **External** | STK-019 third-party providers (IDV, screening data); STK-020 CBSL (regulator) |

**Gaps and assumptions:**
- **G:** the sponsor and owner are unconfirmed (OQ-001), and the governance RACI is unconfirmed (OQ-005).
- **A:** stakeholder availability is assumed (ASM-014).
- **G:** some decision points have no authority, and these are human roles the architecture must route to:
  - referral destinations (OQ-104);
  - accountability for H09 and H10 (TDEC-007).

## 4. Systems that must be integrated

These dependencies are **W**: ARC-005 relationships with `DEPENDS_ON_EXTERNAL`.

| Integration need | Relationship | Information exchanged | Criticality | Status and caveats |
|---|---|---|---|---|
| Identity verification request and result | BC-03.01 → XC-03 (REL-011) | INF-07 IDV result | HIGH | **G:** providers and capabilities unknown (OQ-007, DEP-004) |
| Screening request and result | BC-03.03 → XC-04 (REL-014) | INF-09 screening result / alert | HIGH | **G:** what triggers screening (Part 4 Q-03) |
| Financial-crime escalation handoff | BC-03.05 → XC-05 (REL-017) | INF-10 alert disposition | HIGH | Investigation is outside scope (SCP-OUT-011) |
| Account creation and activation | BC-07.01 → XC-01 (REL-037) | INF-14 activation record | HIGH | **A:** a controlled interface exists (ASM-003); **risk:** RSK-008 |
| Customer master creation | BC-07.01 → XC-02 (REL-038) | INF-02 customer profile | HIGH | **A:** ASM-004 |
| Provider service management | BC-10.05 → XC-03 / XC-04 (REL-074, REL-075) | — | MEDIUM | Scope pending (DEC-102) |
| AI governance reporting | BC-10.03 → XC-06 (REL-076) | INF-21 AI performance assessment | HIGH | **D:** DEC-104; **G:** OQ-006 |
| Consent and privacy | BC-01.04 → XC-07 (REL-077) | INF-03 consent record | HIGH | **A:** ASM-105 |
| Evidence retention | BC-02.04 → XC-09 (REL-078) | — | MEDIUM | **G:** retention periods (OQ-011) |
| Approval authority / access | BC-06.02 → XC-08 (REL-079) | INF-22 approval matrix | MEDIUM | **D:** DEC-005 |

**Gaps that affect integration:**
- No customer-notification channel is modelled as an external capability. Channels and templates are open (DEP-008, OQ-014, DEC-004).
- Fraud-signal routing outside screening is unresolved (TOQ-005).
- Exception routes into PRC-09 are not modelled in ARC-005 (Part 4 Q-02, D-03, TDEC-008).

## 5. Major data sources and data dependencies

**Information concepts.** ARC-005 defines 22, all **W**. The sensitivity classes are *hypotheses*:

| Sensitivity (hypothesis) | Concepts |
|---|---|
| Sensitive personal | INF-04 submitted document; INF-07 IDV result |
| Personal | INF-01 application; INF-02 profile; INF-03 consent; INF-05 extracted data; INF-15 information request |
| Confidential control | INF-08 DD file; INF-09 screening alert; INF-10 disposition; INF-11 risk rating; INF-13 decision record; INF-16 AI contribution record; INF-20 QA finding |
| Internal | INF-06, INF-12, INF-14, INF-17, INF-18, INF-19, INF-21, INF-22 |

**Data dependencies and constraints:**
- **Policy-sourced data the bank must supply (G):**
  - CDD policy, risk methodology and approval matrix (DEP-001, ASM-007, DEC-010)
  - accepted documents (OQ-004)
- **External sources (A):** provider results via XC-03 and XC-04.
- **Data to establish KPI baselines (G):** DEP-002, ASM-008, DEC-009. Volumes and seasonality are unknown (OQ-008), which blocks capacity sizing.
- **Hosting and residency (D):** DEC-011, with RSK-017. AI services may not process applicant data outside permitted locations.
- **Retention (G):** OQ-011 and CON-009. Policy content is still to be supplied.
- **Audit paths (W, with gaps):**
  - modelled in ARC-005 for DR-01 to DR-05, DR-08, DR-09, DR-12 and DR-13 (REL-064 to REL-072);
  - **G:** none for DR-06, DR-07, DR-10 and DR-11. Four are proposed in OPS-007 (TDEC-008, not adopted).
- **Data hotspots relevant to architecture (ARC-005 dependency risks):**
  - BC-02.03 validation is a hub, so defects there spread widely;
  - the BC-04.01 ↔ BC-03.02 loop needs a policy-defined termination point.

## 6. Functional and non-functional requirements

### 6.1 Confirmed requirements (C)

These are binding project constraints (AIB-001 to AIB-010, binding under HRD-001) and their faithful restatements in OPS-004.

| Requirement | Source | OPS-004 |
|---|---|---|
| AI may recommend, summarise, extract, classify and draft; it never approves, declines or makes a final decision | AIB-001, CON-003 | (see the REQ-027 caveat below) |
| Account creation and activation only through a deterministic, authorised workflow after all checks and approvals | AIB-002 | REQ-029 |
| Screening alert disposition and escalation by authorised humans | AIB-003 | REQ-015; REQ-016 (part) |
| Model confidence routes work only; it never proves correctness | AIB-004, CON-008 | REQ-009 |
| AI has least-privilege, scoped, audited access, with no direct writes to systems of record | AIB-005, CON-004 | REQ-030 |
| Rules and policy prevail over AI output | AIB-006 | REQ-037 |
| Every AI contribution is recorded (model or version, input reference, output, timestamp, human action) | AIB-007 | REQ-035 |
| Customer-supplied content is untrusted data | AIB-008 | REQ-038 |
| Manual fallback when AI is degraded; controls never skipped | AIB-009 | REQ-039 |
| Customer communications use approved templates, with generated text only in validated slots | AIB-010 | REQ-031 |
| Core banking, CRM and IDV providers are not replaced; coordinate only | CON-002, CON-005, SCP-OUT-001, SCP-OUT-002, SCP-OUT-005 | (part of REQ-011) |

**Excluded on purpose.** Three REQ items labelled "binding" are not treated as confirmed here, because the Part 7 review found their binding basis misapplied:
- **REQ-027** goes beyond AIB-001 and pre-empts DEC-005 (N-01).
- **REQ-011** and **REQ-017** cite non-binding sources (N-08).

### 6.2 Functional requirements: working baseline (W)

OPS-004 holds 45 requirements, all proposed:
- 41 PROPOSED_BUSINESS_RULE;
- 4 BANK_SPECIFIC_POLICY placeholders: REQ-013, REQ-017, REQ-025 and REQ-028.

Grouped by solution capability (ARC-007):

| SOL area | Requirements |
|---|---|
| Capture, pre-qualification, consent (SOL-01 to SOL-03) | REQ-001 to REQ-004 |
| Documents and extraction (SOL-05, SOL-06) | REQ-005 to REQ-008 |
| Validation (SOL-07, SOL-08) | REQ-010 |
| IDV, CDD, screening coordination (SOL-09) | REQ-011 to REQ-016 |
| Risk rating (SOL-07, SOL-10) | REQ-017 to REQ-019 |
| Exceptions and work queues (SOL-11) | REQ-020 to REQ-025 |
| Decision and approval workflow (SOL-12) | REQ-026 to REQ-028 |
| Activation (SOL-13) | REQ-029, REQ-030 |
| Communications and status (SOL-14, SOL-15) | REQ-023, REQ-031 to REQ-034 |
| Audit (SOL-16) | REQ-035, REQ-036 |
| Analytics (SOL-17) | REQ-044 |
| AI oversight and fallback (SOL-18) | REQ-037, REQ-039, REQ-040 |
| QA (SOL-19) | REQ-042 |
| Rule governance | REQ-041 |
| Provider management | REQ-043 |
| Reviewer evidence access | REQ-045 |

They are supported by 36 business rules (OPS-005), 17 decision models (OPS-006) and 33 controls (OPS-007).

**Known baseline caveats** (carried forward under HRD-015 and HRD-016):
- Some statuses are stronger than their sources (N-08 to N-10).
- AI-dependent requirements hinge on DEC-007, because every AI opportunity is pending confirmation (N-09).
- REQ-017 has no recording path for methodology versions (N-16).
- Disputes and complaints are not covered (D-04).

### 6.3 Non-functional requirements

**G: the baseline contains no explicit NFR.** There are no targets for availability, performance, throughput, latency, recovery, scalability or capacity, and no volumes (OQ-008). Service levels are undefined (OQ-009, TDEC-002), and KPI targets are open (DEC-009).

The baseline does imply the following quality-attribute *drivers*, without values:

| Quality attribute | Driver in baseline | Status |
|---|---|---|
| Auditability and traceability | AIB-007; REQ-035, REQ-036; KPI-021; RSK-011 | C (AI records); W (human-decision records) |
| Security, least privilege | AIB-005, CON-004, XC-08; RSK-007 | C |
| Input safety (prompt injection) | AIB-008; RSK-016 | C |
| Resilience and degradation | AIB-009; REQ-039, REQ-043; RSK-010 (provider outage pauses processing) | C (AI fallback); W (provider pause) |
| Privacy and data protection | CON-009; RSK-006, RSK-017; DEC-011 | C (follow policy); **G** (policy content); **D** (residency) |
| Explainability | REQ-018, REQ-045; RSK-002, RSK-003 | W |
| AI monitoring and drift | REQ-040; RSK-013; BC-10.03 | W; **D** (DEC-007, DEC-104) |
| Fairness | RSK-004; OPS-004 `not_stated` | **G** |
| Records retention | CON-009, XC-09, OQ-011 | **G** |
| Measurability | KPI-001 to KPI-025 (BIZ-004); SOL-17 | W definitions; **G** baselines and targets |

## 7. Architecture constraints and assumptions

**Confirmed constraints (C):**
- **CON-001:** a generic licensed institution in Sri Lanka, regulated by CBSL (HRD-002). No bank is selected, and the licence category (LCB or LSB) is unresolved (OQ-017).
- **CON-002 to CON-005 and CON-008:** listed in §6.1.
- **CON-006:** no real bank data. Benefits are expressed as a calculation method, not as figures.
- **CON-009:** follow bank data protection, security and retention policy. The policy content is still to be supplied.
- **Scope exclusions SCP-OUT-001 to SCP-OUT-013,** including credit decisioning, non-individual customers, ongoing CDD and transaction monitoring, fraud investigation, and unrestricted AI-agent access.
- **CLAUDE.md §4 and §5:** every technical element traces to a business element, and layer separation follows ARC-007.
- **AUTH-029:** no platforms, vendors, frameworks, databases, LLMs or components are selected yet.
- **No regulatory obligation has been identified** (OQ-002, DEP-006). The architecture must not claim compliance and must allow obligations to be added later.

**Assumptions (A):**

| Area | Assumptions |
|---|---|
| Segment, products and channels | ASM-001 individual retail customers (pending confirmation); ASM-002 deposit products; ASM-010 digital and possibly assisted channel; ASM-012 no minors, joint accounts or representation |
| Existing systems and providers | ASM-003 core banking interface; ASM-004 CRM; ASM-005 IDV providers; ASM-006 screening |
| Policy, AI use and legal acceptance | ASM-007 CDD policy expressible as rules; ASM-009 AI use permitted; ASM-011 some human approval needed; ASM-013 e-documents, e-consent and e-signature legally acceptable |
| Consent and modelling | ASM-105 consent recording needed; ASM-101 to ASM-104 and ASM-106 (capability and value-stream modelling assumptions) |
| Task 3 | TASM-001 to TASM-008 (OPS-009) |

## 8. Architecture decisions requiring approval

Each AD reference maps to an existing open item.

| Ref | Decision | Existing item | Why it matters for Task 4 | Suggested owner (per baseline) |
|---|---|---|---|---|
| AD-1 | AI risk appetite and classification per AI opportunity. AI-004 (screening alert evidence preparation) also depends on DEC-006. | DEC-007; DEC-006 (AI-004) | Determines which AI-assisted SOLs (SOL-04, SOL-05, SOL-06, SOL-08, SOL-10, SOL-11, SOL-14, SOL-17) are designed at all. SOL-18 is AI oversight, not AI-assisted. | STK-010 |
| AD-2 | Data residency and hosting, including AI services | DEC-011 | Constrains every deployment and model-access option | STK-012 / STK-011 |
| AD-3 | Build, buy or reuse for document interpretation and workflow | DEC-008 | The main solution-architecture choice. Stays vendor-neutral until approved (AUTH-029). | STK-014 |
| AD-4 | Approval matrix, including any rules-only path for low-risk cases | DEC-005 | Shapes SOL-12 and straight-through processing (KPI-006). Contested in Task 3 (N-01). | STK-002 |
| AD-5 | Referral destinations and accountable roles | OQ-104 (HRD-008 required resolution in Task 3) | Needed for routing design (RT-1, RT-2) | STK-002 / STK-007 / STK-008 |
| AD-6 | Conditional or restricted activation | DEC-012 | Activation workflow design (SOL-13, AIB-002) | STK-002 / STK-007 |
| AD-7 | Channels in scope | DEC-004 | Channel architecture and notification integration | STK-002 / STK-015 |
| AD-8 | Products and segment | DEC-003, DEC-002 | Rule sets, eligibility and data model | STK-015 / STK-002 |
| AD-9 | Ownership of rule management and AI oversight | DEC-103, DEC-104, DEC-010 | Whether the rules capability and AI monitoring are onboarding-owned or enterprise-shared | Per ARC-008 |
| AD-10 | Scope of the five pending capabilities | DEC-102 | Whether consent, rule management, AI oversight, QA and provider management are inside the solution boundary | STK-002 |
| AD-11 | Audit paths for DR-06, DR-07, DR-10 and DR-11 | TDEC-008 | Completeness of the decision-audit design (KPI-021) | STK-002 / STK-013 |
| AD-12 | Alignment with an enterprise capability model and current systems | OQ-101, OQ-102, OQ-016 | Whether Task 4 can do current-state or gap analysis at all | STK-014 |

## 9. Key information gaps (summary)

1. **Regulatory:** applicable CBSL and other obligations (OQ-002) and licence category (OQ-017).
2. **Existing landscape:** systems, interfaces and providers (OQ-007, OQ-016, DEP-003, DEP-004).
3. **Bank policy content:** CDD, risk methodology, approval matrix, accepted documents, retention (DEP-001, OQ-004, OQ-011).
4. **Operating data:** volumes, channel mix, exception categories, service levels (OQ-008, OQ-009, DEP-002). As a result, no NFR values can be set.
5. **AI governance:** the framework and risk appetite (OQ-006, DEP-005, DEC-007).
6. **Unmodelled routes and functions:** fraud signals (TOQ-005), screening trigger (Q-03), complaints and disputes (D-04), communication channels and templates (DEP-008, OQ-014).

## 10. Reviewer notes for Task 4

- **Constraint-led design.** The architecture has to be constraint-led and *option-preserving*. Integration goes through governed coordination points to XC-01 to XC-04, and no vendor or product is named until AD-2 and AD-3 are decided.
- **Carry Task 3 limitations forward explicitly** (HRD-016), in particular N-01 (DEC-005) and N-02 (OQ-104). Otherwise Task 4 builds on assumptions that look confirmed but are not.

## Corrections applied when committing

These were found later in the session and applied when this document was committed. No other content, classification or identifier was changed.

| Correction | Source | Change |
|---|---|---|
| AI-assisted SOL list for AD-1 | Task 4.3 QR-01 | The session analysis listed SOL-04, 06, 08, 10, 11, 17, 18. Corrected to SOL-04, SOL-05, SOL-06, SOL-08, SOL-10, SOL-11, SOL-14, SOL-17: SOL-05 (AI-002) and SOL-14 (AI-008) added; SOL-18 removed, because it is AI oversight, not AI-assisted. |
| XC-08 owner | Task 4.3 QR-02 | Corrected from STK-014 to STK-011, as recorded in ARC-002 |
| AI-004 dependency on DEC-006 | Task 4.3 QR-04 | DEC-006 added to AD-1 |
| XC existence labels | Task 4.4 IQ-11 | The session analysis gave XC-05 and XC-07 to XC-09 as A, and XC-06 as A/G. Corrected: XC-01 to XC-04 existence A (ASM-003 to ASM-006); XC-05 A/G; XC-06 G; XC-07 to XC-09 existence and interface G. This is more conservative, never an upgrade. |

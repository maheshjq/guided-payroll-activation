# SAD-002 — Enterprise Architecture View

| Attribute | Value |
|---|---|
| Document ID | SAD-002 |
| Version | 0.1.0 |
| Status | DRAFT — for human review. Not VALIDATED or APPROVED (README §3). |
| Date | 2026-11-25 |
| Authorisation | AUTH-030 (Task 04 deliverables), within AUTH-029; decision HRD-017 |
| Source | Task 4.2 working analysis prepared in session on 2026-11-24 |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Required reviewers | STK-002, STK-014, STK-007, STK-010, STK-011, STK-012 |
| Knowledge classification | Working architecture analysis. Not formal approval. No technology, vendor or protocol selected (AUTH-029). |

**Identifier conventions.** AD-n and EG-n are registered Task 04 prefixes (README §5, PCR-034):
- **AD-n** is a Task 04 architecture decision reference. Each one maps to an existing DEC, OQ or TDEC item.
- **EG-n** is a Task 04 information-gap reference.

All other identifiers are existing baseline IDs (BC, PRC, SOL, INF, REL, XC, DR, CTL, AIB, CON, DEC, OQ, DEP, ASM, TDEC, TOQ, RSK, KPI, VS, STK, AI). Identifier values are kept exactly as in the working analysis (for example AD-1, EG-12).

**Session label mapping.** The session labels Task 4.1, 4.2, 4.3 and 4.4 correspond to SAD-001, SAD-002, SAD-003 and SAD-005.

**Inputs:**
- the accepted Task 1 to Task 3 working baseline: BIZ-001 to BIZ-008, ARC-001 to ARC-008, OPS-001 to OPS-009 (HRD-001, HRD-011, HRD-013, HRD-014, HRD-016);
- SAD-001, the Architecture Requirements Assessment, which is itself a working analysis and is not approved.

**Status codes**

| Code | Meaning |
|---|---|
| **C** | Confirmed: a recorded human decision or a binding constraint |
| **W** | Working baseline: accepted for progression, but proposed content |
| **A** | Assumption |
| **G** | Information gap |
| **D** | Decision requiring approval |

No technology, product, vendor, interface or protocol is selected or implied.

---

## 1. Executive Architecture Overview

The solution is a **coordinating onboarding capability**. It sits between the applicant and channel staff on one side, and the bank's existing systems of record, verification providers and governance functions on the other. It does not replace them:
- core banking, CRM and identity verification providers are not replaced (**C**: CON-002, CON-005, SCP-OUT-001, SCP-OUT-002, SCP-OUT-005);
- screening is coordinated, not replaced (**A**: ASM-006).

Its role is to:
- capture and interpret applicant information;
- coordinate verification, screening and due diligence;
- route work and exceptions to accountable people;
- enforce rule precedence and approval authority;
- request account establishment only through a deterministic workflow;
- record every human decision and every AI contribution for audit.

**What shapes the architecture.** Four forces, and only the first is firm:

| Force | Status | Basis |
|---|---|---|
| Binding AI and automation boundaries | **C** | AIB-001 to AIB-010 |
| Scope exclusions | **C** | SCP-OUT-001 to SCP-OUT-013 |
| Capability and process baseline | **W** | ARC-002, ARC-003, ARC-007, OPS-002 |
| Enterprise landscape | **A / G** | No bank, system, vendor, volume or regulatory obligation is identified: CON-001, OQ-002, OQ-016, OQ-101, OQ-102 |

**Consequence:** the enterprise architecture has to be **constraint-led and option-preserving**:
- domain boundaries and responsibilities can be stated;
- enterprise placement of shared functions cannot yet be decided (rules, AI oversight, notifications, analytics, retention);
- hosting cannot yet be decided;
- interfaces cannot yet be specified.

### High-level enterprise context

This diagram is consistent with sections 3 and 6. Solid edges are ARC-005 `DEPENDS_ON_EXTERNAL` relationships, shown in dependency direction.

```mermaid
flowchart LR
  subgraph ACT["Actors (BIZ-003, W)"]
    A1["STK-003 Applicant"]
    A2["Operations users<br/>STK-004 / STK-005 / STK-006"]
    A3["Financial-crime reviewers<br/>STK-008"]
    A4["Governance roles<br/>STK-007 / STK-010 / STK-012 / STK-013"]
  end

  subgraph SOL["Proposed onboarding solution boundary (SOL-01..SOL-19, W; technical components not defined)"]
    S1["Engagement and capture<br/>SOL-01..SOL-05"]
    S2["Interpretation and validation<br/>SOL-06, SOL-08"]
    S3["Rule evaluation<br/>SOL-07"]
    S4["Verification and screening coordination<br/>SOL-09"]
    S5["Evidence and reviewer case view<br/>SOL-10"]
    S6["Work queues and service levels<br/>SOL-11"]
    S7["Approval workflow and authority enforcement<br/>SOL-12"]
    S8["Account establishment requests<br/>SOL-13"]
    S9["Notifications and information requests<br/>SOL-14"]
    S10["State and status tracking<br/>SOL-15"]
    S11["Decision and AI contribution audit<br/>SOL-16"]
    S12["Analytics and forecasting<br/>SOL-17"]
    S13["AI monitoring and fallback<br/>SOL-18"]
    S14["QA sampling<br/>SOL-19"]
  end

  subgraph EXT["Modelled external capabilities (ARC-002) - existence A or G per section 3, interfaces G"]
    X1["XC-01 Core banking"]
    X2["XC-02 CRM / customer master"]
    X3["XC-03 Identity verification"]
    X4["XC-04 Screening"]
    X5["XC-05 Financial-crime investigation"]
    X6["XC-06 MRM / AI governance"]
    X7["XC-07 Data protection and privacy"]
    X8["XC-08 Identity and access management"]
    X9["XC-09 Records retention"]
  end

  REG["STK-020 CBSL<br/>obligations not identified (OQ-002)"]

  A1 --> S1
  A2 --> S5
  A2 --> S6
  A3 --> S5
  A4 --> S13
  A4 --> S14
  S4 -->|"INF-07 · REL-011 · HIGH"| X3
  S4 -->|"INF-09 · REL-014 · HIGH"| X4
  S4 -->|"REL-074/075 · W modelled dependency, system exchange not evidenced"| X3
  S7 -->|"INF-10 escalation · REL-017 · HIGH"| X5
  S8 -->|"INF-14 · REL-037 · HIGH"| X1
  S8 -->|"INF-02 · REL-038 · HIGH"| X2
  S1 -->|"INF-03 · REL-077 · HIGH"| X7
  S5 -->|"evidence retention · REL-078"| X9
  S7 -->|"INF-22 · REL-079"| X8
  S13 -->|"INF-21 · REL-076 · HIGH"| X6
  REG -.-> SOL
```

**Notes on the diagram:**
- Internal solution flows are left out for readability. ARC-005 holds 30 information flows, 22 governed-by, 13 trigger, 5 supports and 1 escalates-to relationship.
- The SOL groupings are presentational only. They are **not** proposed application components.
- REL-074/075 are drawn solid, like the other ARC-005 dependencies: both are W `DEPENDS_ON_EXTERNAL` relationships whose system exchange is not evidenced; PRC-19 describes human provider service management by STK-014 (SAD-005 TC-02).

---

## 2. Business Architecture View

**Purpose:** to state what the business must be able to do, how work flows, and who is accountable. This is the anchor for every other domain.

| Element | Content | Status |
|---|---|---|
| Capabilities | 10 L1 and 40 L2 (ARC-002); see SAD-001 §1 | **W** (TASK01_PROVISIONAL). Five pending scope: BC-01.04, BC-10.01, BC-10.03, BC-10.04, BC-10.05 (**D**: DEC-102). |
| Value stream | VS-01 Initiate → VS-02 Capture → VS-03 Interpret and validate → VS-04 Verify and assess → VS-05 Resolve exceptions → VS-06 Decide → VS-07 Establish and activate → VS-08 Confirm and inform (ARC-003). Alternative ends: declined; withdrawn or lapsed before decision. | **W** |
| Processes | PRC-01 to PRC-19 (ARC-007), elaborated in OPS-002 and OPS-003 | **W** |
| Decision rights | DR-01 to DR-13 (ARC-004). Proposed authorities: DR-01 STK-006; DR-03, DR-04, DR-05 STK-008; DR-06 to DR-09 STK-005; DR-10 STK-007; DR-02, DR-11, DR-13 STK-002; DR-12 STK-010. | **W**. Authorities proposed (**D**: DEC-101). |
| Ownership | L1 accountable: STK-002 for most; STK-007 for BC-03 and BC-04 (ARC-004) | **W**, PROPOSED (**D**: DEC-101, DEC-103, DEC-104) |
| Actors | 20 stakeholders, including applicant, operations, Compliance, Financial Crime, MRM, Privacy, InfoSec, Audit, providers and CBSL (BIZ-003) | **W**. Sponsor and owner **G** (OQ-001). |

**Boundaries between automation, AI assistance and human control**

| Boundary | Capabilities and rules | Status |
|---|---|---|
| **Deterministic (rules-driven)** | Initiation, pre-qualification, capture, validation, risk rating, exception detection, eligibility, activation control, status and notifications, orchestration, audit | **W** (ARC-002 posture) |
| **AI-assisted, advisory only** | Guidance (BC-01.05), capture quality (BC-02.01), extraction (BC-02.02), rating explanation (BC-04.02), triage (BC-05.02), case preparation (BC-05.04) | **W**. All AI opportunities are pending confirmation (BIZ-007); **D**: DEC-007. AI-004 (screening alert evidence preparation) also depends on DEC-006. |
| **Human-accountable** | CDD (BC-03.02), alert review (BC-03.04), escalation (BC-03.05), override (BC-04.03), exception resolution (BC-05.03), approval authority (BC-06.02), decision (BC-06.03) | **C** for the AI prohibition (AIB-001, AIB-003); **W** for the allocation |
| **Never permitted to AI** | Final decisions, alert disposition, activation, writes to systems of record | **C**: AIB-001, AIB-002, AIB-003, AIB-005 |

**How the solution supports onboarding.** It supplies the coordination, evidence, routing, enforcement and recording that let the human-accountable capabilities be exercised consistently. It addresses BP-003 to BP-008 and the objectives BO-001 to BO-008 (**W**). Benefit values are not established (DEC-009, CON-006).

**Business dependencies to carry into design** (ARC-005, **W**):
- BC-02.03 is a hub capability, so its defects propagate widely (RSK-001).
- The BC-04.01 ↔ BC-03.02 loop needs a policy-defined termination point.
- BC-07.01 depends on XC-01 and XC-02 (RSK-008).
- BC-10.01 and BC-10.03 govern many capabilities, but their ownership is unresolved.

**Proposed additions requiring review.** None are created here. The baseline records one candidate as a gap: **disputes, complaints and enquiry handling** (OPS-004 `not_stated`; Part 4 D-04; TOQ-002). Its treatment is **D**: a recorded gap, out of scope, or a new capability through a PCR.

**Open matters affecting decision routing:**
- **DEC-005:** the approval matrix, including any rules-only approval path. Task 3 pre-empted this (N-01).
- **OQ-104:** referral destinations (N-02).

---

## 3. Application Architecture View

**Purpose:** to assign application responsibilities to the solution or to existing enterprise capabilities, without defining components.

**Solution-level responsibilities (W):** the 19 ARC-007 solution capabilities, each realising named L2 capabilities.

| SOL | Responsibility | Realises | May be met by an existing enterprise capability? |
|---|---|---|---|
| SOL-01 | Application capture with save and resume | BC-01.01, BC-01.03 | **G**: depends on the existing channel estate (DEC-004, OQ-016) |
| SOL-02 | Rule-based eligibility and completeness checking | BC-01.02, BC-01.03, BC-06.01 | Uses SOL-07 |
| SOL-03 | Consent and disclosure presentation and recording | BC-01.04 | **D**: scope (DEC-102); privacy function XC-07 involved |
| SOL-04 | Contextual applicant guidance | BC-01.05 | **D**: DEC-007 |
| SOL-05 | Document intake with quality feedback | BC-02.01 | **D**: DEC-008 (build, buy or reuse) |
| SOL-06 | Document classification and extraction with source linkage | BC-02.02 | **D**: DEC-008, DEC-007 |
| SOL-07 | Deterministic business rule evaluation | BC-02.03, BC-03.02, BC-04.01, BC-05.01, BC-06.01, BC-10.01 | **D**: an enterprise rules function or onboarding-owned (DEC-103, DEC-010) |
| SOL-08 | Data matching and discrepancy explanation | BC-02.03 | — |
| SOL-09 | External verification and screening request coordination | BC-03.01, BC-03.03, BC-10.05 | Coordinates XC-03 and XC-04. Identity verification providers are not replaced (**C**: CON-005). Screening is coordinated, not replaced (**A**: ASM-006). |
| SOL-10 | Evidence assembly and reviewer case view | BC-02.04, BC-03.04, BC-04.02, BC-05.04 | Retention via XC-09 (**G**: OQ-011) |
| SOL-11 | Work queues with routing and service-level tracking | BC-05.01, BC-05.02, BC-05.03, BC-05.05 | **D**: DEC-008 (workflow) |
| SOL-12 | Approval workflow with authority enforcement | BC-03.05, BC-04.03, BC-06.02, BC-06.03 | Authority via XC-08 (REL-079); **D**: DEC-005 |
| SOL-13 | Controlled system-of-record establishment and activation requests | BC-07.01, BC-07.02 | Requests only, to XC-01 and XC-02 (**C**: AIB-002, AIB-005) |
| SOL-14 | Template-governed notifications and information requests | BC-08.02, BC-08.03 | **G**: existing channels and templates (DEP-008, OQ-014) |
| SOL-15 | Application state and status tracking | BC-02.05, BC-08.01, BC-09.01 | — |
| SOL-16 | Decision and AI contribution audit recording | BC-10.02 | **G**: retention (OQ-011); gaps for DR-06, DR-07, DR-10, DR-11 (TDEC-008) |
| SOL-17 | Operational analytics and demand forecasting | BC-09.02, BC-09.03, BC-09.04 | **G**: enterprise MI estate (STK-018); data (DEP-002) |
| SOL-18 | AI performance monitoring and fallback control | BC-10.03 | **D**: split with enterprise MRM (XC-06; DEC-104) |
| SOL-19 | QA sampling and findings management | BC-10.04 | **D**: scope (DEC-102) |

**Existing enterprise application capabilities.** None has an identified product (**G**).

| Capability | Existence | Constraint |
|---|---|---|
| XC-01 core banking | **A** (ASM-003) | System of record; not replaced (**C**: CON-002) |
| XC-02 CRM | **A** (ASM-004) | System of record; not replaced (**C**: CON-002) |
| XC-03 identity verification | **A** (ASM-005) | Not replaced (**C**: CON-005) |
| XC-04 screening | **A** (ASM-006) | — |
| XC-05 financial-crime investigation | **A/G** | Outside scope (SCP-OUT-011) |
| XC-06 MRM / AI governance | **G** (OQ-006) | — |
| XC-07, XC-08, XC-09 (privacy, IAM, retention) | **G** for existence and interface | — |

**Boundaries:**
- **Systems of record.** The solution is not a system of record for accounts or the customer master; it *requests* their creation (SOL-13; **C**: AIB-002). It is the provisional master of onboarding-specific information: ARC-005 `master_capability` places INF-01 and INF-12 to INF-22 inside the onboarding domain (**W**).
- **Excluded responsibilities.** Credit decisioning, ongoing CDD and monitoring, fraud investigation, marketing, and non-individual customers (**C**: SCP-OUT).

**Not assumed:** that every SOL needs a new component. Several may be met by shared enterprise capabilities: SOL-07, SOL-11, SOL-14, SOL-16, SOL-17 and SOL-18. Their placement is **D** (AD-3, AD-9, AD-12).

---

## 4. Data Architecture View

**Purpose:** to define the business information the solution handles, where it is mastered, how it moves, and what governs it.

| INF | Concept | Master capability (W) | Sensitivity hypothesis (not validated) | External exchange |
|---|---|---|---|---|
| INF-01 | Application | BC-02.05 | Personal | — |
| INF-02 | Customer Profile Information | BC-01.03 | Personal | → XC-02 (REL-038) |
| INF-03 | Consent and Disclosure Record | BC-01.04 | Personal | → XC-07 (REL-077) |
| INF-04 | Submitted Document | BC-02.01 | Sensitive personal | Retention via XC-09 (REL-078, BC-02.04) |
| INF-05 | Extracted Document Data | BC-02.02 | Personal | — |
| INF-06 | Validation Result | BC-02.03 | Internal | — |
| INF-07 | Identity Verification Result | BC-03.01 | Sensitive personal | ↔ XC-03 (REL-011) |
| INF-08 | Due Diligence File | BC-03.02 | Confidential control | — |
| INF-09 | Screening Result and Alert | BC-03.03 | Confidential control | ↔ XC-04 (REL-014) |
| INF-10 | Alert Disposition Record | BC-03.04 | Confidential control | → XC-05 on escalation (REL-017) |
| INF-11 | Customer Risk Rating | BC-04.01 | Confidential control | — |
| INF-12 | Exception Work Item | BC-05.01 | Internal | — |
| INF-13 | Onboarding Decision Record | BC-06.03 | Confidential control | — |
| INF-14 | Account Activation Record | BC-07.02 | Internal | ↔ XC-01 (REL-037) |
| INF-15 | Customer Information Request | BC-08.03 | Personal | Channel **G** (DEP-008) |
| INF-16 | AI Contribution Record | BC-10.02 | Confidential control | — |
| INF-17 | Onboarding Policy Rule Set | BC-10.01 | Internal | — |
| INF-18 | Operational Performance Measure | BC-09.02 | Internal | — |
| INF-19 | Application Status | BC-09.01 | Internal | — |
| INF-20 | Quality Assurance Finding | BC-10.04 | Confidential control | — |
| INF-21 | AI Performance Assessment | BC-10.03 | Internal | → XC-06 (REL-076) |
| INF-22 | Approval Matrix | BC-06.02 | Internal | ↔ XC-08 (REL-079) |

The "External exchange" column follows the session analysis. SAD-005 later refined information directions. For example, the directions of INF-03, INF-21 and INF-22 are **G** there, and the ARC-005 arrows are dependency directions. Where they differ, SAD-005 §8 prevails.

**Ownership and stewardship.** Master capabilities are **W**. Data owners and stewards are **not defined** (**G**); they follow capability ownership, which is itself proposed (**D**: DEC-101).

**Policy-sourced data** the bank must supply: CDD policy, risk methodology, approval matrix and accepted-document list (**G**: DEP-001, OQ-004, ASM-007, DEC-010).

**Lineage and auditability:**
- extracted values must trace to source (REQ-007, **W**);
- every AI contribution is recorded with model or version, inputs reference, output, timestamp and human action (**C**: AIB-007; INF-16);
- human decisions are recorded (REQ-036, **W**);
- audit paths exist for DR-01 to DR-05, DR-08, DR-09, DR-12 and DR-13 (REL-064 to REL-072);
- **G:** none for DR-06, DR-07, DR-10 and DR-11 (TDEC-008 proposes paths; not adopted);
- **G:** REQ-017 reproducibility depends on recording the methodology version, and no path for that exists (N-16).

**Classification.** ARC-005 sensitivity values are **hypotheses only**. **G:** the bank's own classification scheme is unknown. It sits with STK-012 and STK-011; CON-009 requires policy content still to be supplied.

**Retention. G:** retention periods for evidence, decision records and AI logs are unknown (OQ-011). No period may be invented (CLAUDE.md §7).

**Residency. D:** where applicant data may be processed, including by AI services, is open (DEC-011; RSK-017).

**Data quality and baselines. G:** historical data for KPI baselines (DEP-002, ASM-008, DEC-009).

---

## 5. Technology and Infrastructure Architecture View

**Purpose:** to state technology *considerations and constraints*. Selection is **not authorised** (AUTH-029).

**Confirmed constraints (C)**

| Constraint | Technology implication (no technology selected) |
|---|---|
| AIB-005, CON-004 | AI execution must use scoped, least-privilege, audited identities, with no direct write path to systems of record. Writes go only through the deterministic workflow (SOL-13). |
| AIB-008, RSK-016 | AI execution must treat document and text inputs as untrusted data. An isolation boundary between content and instructions is required. |
| AIB-009 | Each AI-assisted function needs a manual path that works when the AI is unavailable. Controls must not depend on AI availability (CTL-025). |
| AIB-007 | Logging capacity for every AI contribution, linked to decision records |
| AIB-004, CON-008 | Confidence outputs may feed routing only, never acceptance logic |
| CON-002, CON-005 | No platform choice may assume replacing core banking, CRM or IDV providers |
| CON-009 | Hosting and operations follow bank security and retention policy. The content is **G**. |

**Requirements still needing definition:**
- **Hosting, deployment model, AI service location and data residency (D):** DEC-011 (AD-2); RSK-017.
- **Build, buy or reuse (D):** DEC-008 (AD-3).
- **Volumes, peaks and seasonality (G):** OQ-008. With no data, there is no basis for capacity or scalability sizing.
- **Availability, recovery and continuity targets (G):** there are no NFR values, and service levels are open (OQ-009, TDEC-002).
- **Behaviour when providers are unavailable:**
  - **W:** the application is paused and never approved without the check (BR-034, CTL-006, REQ-043);
  - **G:** in-flight handling (TOQ-003).
- **Operational monitoring (W):**
  - service-level tracking (SOL-11);
  - provider service monitoring (SOL-09 via BC-10.05, CTL-030);
  - AI performance and fallback (SOL-18, CTL-024, CTL-026);
  - audit-gap detection (CTL-033);
  - **G:** monitoring thresholds are undefined (DEC-007, DR-12).
- **Infrastructure dependencies (G):** enterprise IAM (XC-08), enterprise retention (XC-09), and channel and notification infrastructure (DEP-008).

---

## 6. Integration Architecture View

**Purpose:** to identify integration relationships, triggers, information, criticality and gaps. No API, endpoint, protocol or product is specified. SAD-005 gives the full integration architecture and inventory.

| Integration | Relationship | Business trigger (W) | Information | Criticality | Operational implication | Unresolved |
|---|---|---|---|---|---|---|
| IDV request and result | BC-03.01 → XC-03 (REL-011); via SOL-09 | VS-04 verification (PRC-05) | INF-07 | HIGH | A failed, inconclusive or referred result goes to human review (CTL-005, W). Unavailable means pause (CTL-006). | **G**: providers and capabilities (OQ-007, DEP-004); retry and alternative-method rules (TOQ-006); referral destination (OQ-104) |
| Screening request and result | BC-03.03 → XC-04 (REL-014); via SOL-09 | VS-04 (PRC-07) | INF-09 | HIGH | Every match is dispositioned by a human (**C**: AIB-003) | **G**: what triggers screening and with what data (Q-03); re-screening on change (TOQ-004) |
| Financial-crime escalation | BC-03.05 → XC-05 (REL-017); via SOL-12 | Human escalation decision DR-04 | INF-10 | HIGH | Application held while an escalation is unresolved (BR-013, W) | **G**: non-screening fraud signals (TOQ-005); XC-05 role at VS-06 (TOQ-010). OPS-002 C-01 cites REL-016 for this route. |
| Customer master creation | BC-07.01 → XC-02 (REL-038); via SOL-13 | After DR-01 approval and the DR-02 release | INF-02 | HIGH | Deterministic workflow only (**C**: AIB-002, AIB-005) | **A**: ASM-004; **G**: interface capability (DEP-003); **risk**: RSK-008 |
| Account creation and activation | BC-07.01 → XC-01 (REL-037); via SOL-13 | Same (PRC-11) | INF-14 | HIGH | No activation outside the workflow (CTL-015) | **A**: ASM-003; **G**: DEP-003; **D**: conditional activation (DEC-012) |
| Consent and privacy | BC-01.04 → XC-07 (REL-077); via SOL-03 | VS-01 / VS-02 consent capture | INF-03 | HIGH | — | **A**: ASM-105; **G**: consent content and withdrawal (OQ-002, TOQ-011); **D**: scope (DEC-102) |
| Approval authority and access | BC-06.02 → XC-08 (REL-079); via SOL-12 | Decision routing at VS-06 | INF-22 | MEDIUM | Authority enforcement depends on enterprise identities | **D**: matrix (DEC-005, DR-13) |
| AI governance reporting | BC-10.03 → XC-06 (REL-076); via SOL-18 | PRC-16 review and fallback | INF-21 | HIGH | Suspension authority DR-12 | **G**: framework existence (OQ-006, DEP-005); **D**: DEC-104 |
| Evidence retention | BC-02.04 → XC-09 (REL-078); via SOL-10 and SOL-16 | Evidence and decision records created | (none named in ARC-005) | MEDIUM | — | **G**: retention rules (OQ-011) |
| Provider service management | BC-10.05 → XC-03, XC-04 (REL-074, REL-075) | PRC-19 review | (none named) | MEDIUM | Detects provider problems (CTL-030) | **D**: scope (DEC-102); **G**: contracts (DEP-004) |

**Dependencies between integrations:**
- Activation (REL-037, REL-038) depends on decision recording, which depends on the IDV, screening and due-diligence outcomes.
- Escalation (REL-017) blocks the decision and activation.
- A provider outage at XC-03 or XC-04 therefore propagates to time-to-decision (KPI-011) and turnaround (KPI-010).

**Integration gaps not modelled in ARC-005 (G):**
- customer notification channels (DEP-008, OQ-014);
- fraud-signal routes;
- exception routes into PRC-09 (Q-02, D-03);
- applicant disputes (D-04).

---

## 7. Security and Governance Architecture View

| Principle | Basis | Status | Architectural expression (no technology) |
|---|---|---|---|
| Identity and access management | XC-08; REL-079; CON-004 | **C** for least privilege; **G** for the existence of XC-08 | All human and AI actors are authenticated and authorised through the enterprise identity capability. Approval authority is enforced from the governed matrix (SOL-12). |
| Least privilege for AI | AIB-005, CON-004, SCP-OUT-007 | **C** | AI components get scoped, audited access and no system-of-record write path (CTL-032) |
| Human approval and accountability | AIB-001, AIB-003; DR-01 to DR-13 | **C** (AI prohibition) / **W** (authorities) / **D** (DEC-005, OQ-104) | Final decisions, dispositions, escalations and overrides go through human decision points with recorded rationale (CTL-013, CTL-008, CTL-009, CTL-010) |
| Deterministic activation | AIB-002 | **C** | Activation only after all checks and approvals, via the workflow (CTL-015) |
| Rule and policy precedence | AIB-006 | **C** | When an AI output conflicts with a rule, the rule prevails and the case is routed (CTL-020). Only approved, versioned rules are used (CTL-016, W). |
| AI governance and oversight | XC-06; BC-10.03; DR-12; RSK-002, RSK-013 | **W** / **D** (DEC-007, DEC-104) / **G** (OQ-006) | Performance monitoring, suspension and fallback (SOL-18; CTL-024, CTL-026). Oversight must be real, not nominal (CTL-023). |
| AI contribution records | AIB-007 | **C** | Every contribution is reconstructable (CTL-019; INF-16) |
| Untrusted customer content | AIB-008, RSK-016 | **C** | Document text cannot steer AI outputs (CTL-021). Summaries are not a substitute for evidence (CTL-022). |
| Manual fallback | AIB-009 | **C** | Controls are never skipped when AI is unavailable (CTL-025) |
| Customer communications | AIB-010 | **C** | Approved templates; generated text only in validated slots (CTL-017, CTL-018) |
| Data protection and privacy | CON-009; XC-07; RSK-006, RSK-017 | **C** (follow policy) / **G** (policy content) / **D** (DEC-011) | Consent recorded (INF-03); processing location governed |
| Auditability and traceability | KPI-021; RSK-011; SOL-16 | **W**. DR-06, DR-07, DR-10 and DR-11 **G** (TDEC-008). | Decision and AI records retrievable (CTL-028); gaps detected (CTL-033) |
| Records retention | XC-09; OQ-011 | **G** | No retention period assumed |
| External provider governance | BC-10.05; XC-03, XC-04; RSK-010 | **W** / **D** (DEC-102) | Service monitoring (CTL-030); pause on unavailability (CTL-006) |
| Fairness | RSK-004; CTL-031 | **W** (mitigation) / **G** (protected characteristics) | Outcome monitoring proposed; criteria undefined |

**No regulatory compliance is claimed.** Applicable obligations are not identified (OQ-002, OQ-017, DEP-006). The architecture must allow obligations to be added later without restructuring. This is a design intent, not a requirement.

---

## 8. Cross-Domain Architecture Relationship Matrix

All links are **W** unless marked otherwise.

| L1 | Processes | Application (SOL) | Data (INF mastered) | Integration (REL → XC) | Technology considerations | Governance (CTL / AIB / DR) |
|---|---|---|---|---|---|---|
| BC-01 Engagement and application | PRC-01, PRC-02 | SOL-01 to SOL-04 | INF-02, INF-03 | REL-077 → XC-07 | Channel exposure (**D**: DEC-004); untrusted input | CTL-004, CTL-021; AIB-008, AIB-010 |
| BC-02 Information and evidence | PRC-02 to PRC-04, PRC-06, PRC-13 | SOL-05 to SOL-08, SOL-10, SOL-15 | INF-01, INF-04 to INF-06 | REL-078 → XC-09 | AI document processing (**D**: DEC-007, DEC-008); residency (**D**: DEC-011) | CTL-001 to CTL-004, CTL-019 to CTL-021; DR-06, DR-07; AIB-004 |
| BC-03 Identity and due diligence | PRC-05 to PRC-07 | SOL-07, SOL-09, SOL-10, SOL-12 | INF-07 to INF-10 | REL-011 → XC-03; REL-014 → XC-04; REL-017 → XC-05 | Provider availability and pause | CTL-005 to CTL-009; DR-03, DR-04, DR-09; AIB-003 (**C**) |
| BC-04 Risk assessment | PRC-08 | SOL-07, SOL-10, SOL-12 | INF-11 | — | Rule and methodology versioning (**G**: N-16) | CTL-010, CTL-020; DR-05 |
| BC-05 Case and exception | PRC-09, PRC-13 | SOL-07, SOL-10, SOL-11 | INF-12 | — (routes into PRC-09 **G**: Q-02) | Work-queue capacity (**G**: OQ-008, OQ-009) | CTL-011, CTL-029; DR-08 |
| BC-06 Decisioning and approval | PRC-10 | SOL-02, SOL-07, SOL-12 | INF-13, INF-22 | REL-079 → XC-08 | Authority enforcement | CTL-012 to CTL-014; DR-01, DR-13; AIB-001 (**C**); **D**: DEC-005 |
| BC-07 Account establishment | PRC-11 | SOL-13 | INF-14 | REL-037 → XC-01; REL-038 → XC-02 | No AI write path (**C**) | CTL-015, CTL-032; DR-02; AIB-002, AIB-005 (**C**) |
| BC-08 Communication and status | PRC-12, PRC-09 (BC-08.03) | SOL-14, SOL-15 | INF-15 | Channels **G** (DEP-008) | Template control | CTL-017, CTL-018; DR-11; AIB-010 (**C**) |
| BC-09 Orchestration and performance | PRC-13, PRC-14 | SOL-11, SOL-15, SOL-17 | INF-18, INF-19 | — | Monitoring; MI estate (**G**) | CTL-012, CTL-025, CTL-029 |
| BC-10 Governance, risk and control | PRC-15 to PRC-19 | SOL-07, SOL-09, SOL-16, SOL-18, SOL-19 | INF-16, INF-17, INF-20, INF-21 | REL-076 → XC-06; REL-074, REL-075 → XC-03, XC-04 | AI execution logging and suspension | CTL-016, CTL-019, CTL-024, CTL-026 to CTL-028, CTL-030, CTL-031, CTL-033; DR-10, DR-12; AIB-005 to AIB-009 (**C**) |

### Domain relationship summary

| Domain | Purpose | Depends on | Key constraints | Open decisions | Gaps | Risks |
|---|---|---|---|---|---|---|
| Business | What, how and who | Task 1 to Task 3 baseline | AIB, SCP-OUT | DEC-002 to DEC-005, DEC-101 to DEC-104, OQ-104 | OQ-001, OQ-005, OQ-101 to OQ-103 | RSK-014, RSK-015 |
| Application | Responsibilities and boundaries | Business | CON-002, CON-005, AIB-002 | DEC-008, DEC-102, DEC-103 | OQ-016, OQ-102 | RSK-008 |
| Data | Information, lineage, retention | Business, application | AIB-007, CON-009 | DEC-011, DEC-010 | OQ-011, DEP-001, DEP-002 | RSK-006, RSK-011, RSK-017 |
| Technology | Execution and hosting considerations | Data, security | AIB-005, AIB-008, AIB-009, AUTH-029 | DEC-011, DEC-008 | OQ-008, NFR values | RSK-010, RSK-013, RSK-017 |
| Integration | Exchange with XC-01 to XC-09 | Application, data | CON-002, CON-005, AIB-002 | DEC-012, DEC-004 | DEP-003, DEP-004, DEP-008, OQ-007 | RSK-008, RSK-010 |
| Security and governance | Controls and accountability | All domains | AIB-001 to AIB-010, CON-003, CON-004, CON-008 | DEC-007, DEC-104, DEC-005, DEC-006 | OQ-002, OQ-006, OQ-017 | RSK-002 to RSK-005, RSK-007, RSK-016 |

---

## 9. Architecture Dependencies and Constraints Register

| Item | Type | Statement (abridged) | Status | Domains |
|---|---|---|---|---|
| AIB-001 to AIB-010 | Constraint | AI and automation boundaries | **C** | All |
| CON-001 | Constraint | Generic Sri Lankan licensed institution, CBSL; no bank selected | **C** | All |
| CON-002 | Constraint | Core banking and CRM not replaced | **C** | Application, integration |
| CON-005 | Constraint | Identity verification providers not replaced. Does not cover screening, which is ASM-006. | **C** | Application, integration |
| CON-003, CON-004, CON-008 | Constraint | Rules not bypassed; least-privilege AI; confidence used only for routing | **C** | Security, technology |
| CON-006 | Constraint | No real bank data; benefits as a method only | **C** | Business, data |
| CON-009 | Constraint | Follow bank data protection, security and retention policy (content to be supplied) | **C** / **G** | Data, security |
| SCP-OUT-001 to SCP-OUT-013 | Constraint | Scope exclusions | **C** | Business, application |
| AUTH-029 | Constraint | No technology or vendor selection | **C** | Technology |
| ASM-003, ASM-004 | Assumption | Core banking and CRM remain systems of record with controlled interfaces | **A** | Integration |
| ASM-005, ASM-006 | Assumption | Existing IDV providers and screening capability | **A** | Integration |
| ASM-007, ASM-009, ASM-013 | Assumption | CDD policy expressible as rules; AI use permitted; e-documents and e-consent legally acceptable | **A** (pending confirmation) | Business, security |
| ASM-010, ASM-002, ASM-001 | Assumption | Channels, products, segment | **A** | Business, technology |
| ASM-105 | Assumption | Consent recording needed | **A** | Data, integration |
| DEP-001 | Dependency | Bank CDD policy, methodology, approval matrix | Open | Business, data |
| DEP-002 | Dependency | Historical operational data | Open | Data, technology |
| DEP-003 | Dependency | Core banking and CRM interface capabilities | Open | Integration |
| DEP-004 | Dependency | IDV and screening provider contracts and capabilities | Open | Integration |
| DEP-005 | Dependency | MRM and AI governance framework | Open | Security |
| DEP-006 | Dependency | Regulatory interpretation | Open | All |
| DEP-008 | Dependency | Approved channels and templates | Open | Integration, application |
| ARC-005 dependency risks | Dependency | BC-02.03 hub; BC-04.01 ↔ BC-03.02 loop; BC-07.01 on XC-01 and XC-02; BC-10.01 and BC-10.03 ownership | **W** | Business, application |

## 10. Architecture Decisions and Information Gaps Register

**Decisions** (AD references continue from SAD-001)

| Ref | Decision | Existing item | Domains affected | Proposed owner (baseline) |
|---|---|---|---|---|
| AD-1 | AI risk appetite and classification. AI-004 also depends on DEC-006. | DEC-007; DEC-006 | Application, technology, security | STK-010 |
| AD-2 | Data residency and hosting | DEC-011 | Technology, data | STK-012, STK-011 |
| AD-3 | Build, buy or reuse | DEC-008 | Application, technology | STK-014 |
| AD-4 | Approval matrix and any rules-only path | DEC-005 (N-01) | Business, application, security | STK-002 |
| AD-5 | Referral destinations | OQ-104 (N-02) | Business, integration | STK-002, STK-007, STK-008 |
| AD-6 | Conditional activation | DEC-012 | Integration, security | STK-002, STK-007 |
| AD-7 | Channels | DEC-004 | Application, integration, technology | STK-002, STK-015 |
| AD-8 | Products and segment | DEC-003, DEC-002 | Business, data | STK-015, STK-002 |
| AD-9 | Ownership of rule management and AI oversight; risk-methodology change governance | DEC-103, DEC-104, DEC-010 | Application, governance | Per ARC-008 / BIZ-005 |
| AD-10 | Scope of the five pending capabilities | DEC-102 | Business, application | STK-002 |
| AD-11 | Audit paths for DR-06, DR-07, DR-10, DR-11 | TDEC-008 | Data, governance | STK-002, STK-013 |
| AD-12 | Alignment with the enterprise capability model and current estate | OQ-101, OQ-102, OQ-016 | All | STK-014 |
| AD-13 | Treatment of disputes and complaints handling (candidate capability) | D-04, TOQ-002 | Business, integration | STK-002 |

**Information gaps**

| Ref | Gap | Existing item | Domains blocked |
|---|---|---|---|
| EG-1 | Applicable regulatory obligations; licence category | OQ-002, OQ-017, DEP-006 | All |
| EG-2 | Actual systems, products and interfaces for XC-01 to XC-09 | OQ-007, OQ-016, DEP-003, DEP-004 | Application, integration, technology |
| EG-3 | Volumes, peaks, channel mix | OQ-008 | Technology |
| EG-4 | Service levels and exception categories | OQ-009, TDEC-002 | Technology, application |
| EG-5 | Availability, recovery and performance targets | none recorded | Technology |
| EG-6 | Retention periods | OQ-011 | Data, security |
| EG-7 | Bank data classification scheme | CON-009 | Data, security |
| EG-8 | Whether an AI governance framework exists | OQ-006, DEP-005 | Security |
| EG-9 | Communication channels and templates | DEP-008, OQ-014 | Integration |
| EG-10 | Screening trigger; fraud-signal route; exception routes into PRC-09 | Q-03, TOQ-005, Q-02 | Integration, business |
| EG-11 | Data owners and stewards | follows DEC-101 | Data |
| EG-12 | Recording of risk-methodology versions | N-16 | Data |

---

## Conclusion

### 1. Key architectural findings
1. **The solution's enterprise position is clear and confirmed by constraint.** It is a coordinating onboarding layer that requests, but never writes to, systems of record, and it keeps humans accountable for every consequential decision.
2. **All ten material integrations are with modelled external capabilities.** Their existence is **assumed or unknown** and their interfaces are **unknown**. Five are HIGH criticality, including the activation path (RSK-008).
3. **Six solution capabilities may be met by shared enterprise services** rather than new components: SOL-07, SOL-11, SOL-14, SOL-16, SOL-17, SOL-18. Their placement is an open decision.
4. **Security and governance is the most mature domain,** because AIB-001 to AIB-010 are binding and OPS-007 maps controls to them. Technology is the least mature: no NFR values and no residency decision.
5. **Two Task 3 limitations directly affect architecture:** DEC-005 (N-01) and OQ-104 (N-02).

### 2. Unresolved dependencies and decisions
- AD-1 to AD-13.
- DEP-001 to DEP-006 and DEP-008.
- The audit-path gaps (TDEC-008).

### 3. Information required from the enterprise or bank
- Regulatory interpretation and licence category.
- The current application and integration estate: core banking, CRM, IDV and screening capabilities and contracts.
- Volumes and service levels.
- Data classification, retention and residency policy.
- The AI governance framework and risk appetite.
- The approval matrix, CDD policy and risk methodology.
- Channels and templates.
- Confirmed capability ownership.

### 4. Risks that could affect solution architecture design
- **RSK-008:** interfaces cannot support coordination.
- **RSK-010:** provider unavailability.
- **RSK-017:** hosting location.
- **RSK-013 and RSK-016:** model drift and prompt injection.
- **RSK-011:** audit reconstruction, made worse by the DR-06, DR-07, DR-10 and DR-11 gaps.
- **RSK-005:** design assumptions that differ from actual obligations.
- **N-01:** designing around Task 3 positions that pre-empt open decisions.

### 5. Recommendations for the Solution Architecture Blueprint (SAD-003)
1. **Keep it logical.** Specify solution building blocks against SOL-01 to SOL-19 and the ARC-007 layers, with no products, so the design survives AD-2, AD-3 and AD-12.
2. **Design integrations as governed coordination points** with explicit assumption tags, and specify the behaviour required when a dependency is unavailable (CTL-006, AIB-009).
3. **Treat AIB-001 to AIB-010 as architecture invariants,** and show where each is enforced.
4. **Make DEC-005 and OQ-104 explicit variation points.** Do not hard-code "every outcome is human" or any referral destination.
5. **Request DEC-011 and DEC-007 early.** These two most constrain the technology and AI design.

---

## Corrections applied when committing

These were found later in the session and applied when this document was committed. No other content, classification or identifier was changed.

| Correction | Source | Change |
|---|---|---|
| Screening non-replacement basis | Task 4.3 QR-03 | §3 SOL-09 and §9: CON-005 covers identity verification providers only. Screening non-replacement is **A** (ASM-006). The session analysis cited CON-005 for both. |
| AI-004 dependency on DEC-006 | Task 4.3 QR-04 | DEC-006 added to AD-1, the §2 AI-assisted boundary row and the security domain decisions |
| XC existence labels | Task 4.4 IQ-11 | §1 diagram, §3 and §7 IAM row. XC-01 to XC-04 existence **A** (ASM-003 to ASM-006); XC-05 **A/G**; XC-06 **G**; XC-07 to XC-09 existence and interface **G**. The session analysis gave "A" for all, or "A (XC-08 exists)". |
| XC-08 owner | Task 4.3 QR-02 | No XC-08 owner is stated in this document. The ARC-002 owner is STK-011. |
| Information-direction note | Task 4.4 reconciliation (CL-07, CL-08) | Note added under §4: SAD-005 §8 prevails on information direction |

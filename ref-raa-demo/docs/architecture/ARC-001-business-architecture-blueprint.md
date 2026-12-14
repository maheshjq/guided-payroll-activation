# ARC-001 — Business Architecture Blueprint

| Attribute | Value |
|---|---|
| Document ID | ARC-001 |
| Version | 0.1.0 |
| Status | DRAFT |
| Date | 2026-10-31 |
| Task | Task 02 — Business Architecture and Capability Modelling |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Source of truth | Task 01 working baseline: BIZ-001, BIZ-007, BIZ-008 (GOV-001 HRD-001), with BIZ-002 – BIZ-006 as supporting references |
| Binding constraints | AIB-001 – AIB-010 |
| Required reviewers | STK-001, STK-002, STK-007, STK-008, STK-010, STK-014 |
| Authoritative detail | ARC-002 – ARC-008 (this document summarises; the YAML files govern) |

> **Status of inputs.** Task 01 is accepted as a *working* foundation, not as an approved business case. Every Task 01 assumption, open decision and regulatory confirmation keeps its status. In particular, the segment (ASM-001), products (DEC-003), channels (DEC-004) and the current-state process (OQ-003) remain **provisional**. This blueprint does not turn any of them into requirements.

---

## 1. Purpose and scope

This blueprint defines the **business architecture** of the customer onboarding domain:

- what the business must be able to do (capabilities);
- how value flows to the applicant and the bank (value stream);
- who is accountable (ownership and decision rights);
- how capabilities depend on each other and on enterprise capabilities (relationships); and
- how all of this traces to the Task 01 problems, objectives, KPIs and AI opportunities.

It is **not** a process design, a solution design or a technical architecture. Those layers are kept separate (§3), and technical components are deliberately not defined.

## 2. Business architecture principles

| ID | Principle | Derived from |
|---|---|---|
| BAP-01 | Capabilities describe **what**, never **how** or **with what**. Names and definitions are technology-neutral. | Task 02 brief |
| BAP-02 | Every capability has exactly one accountable owner (proposed) and traces to at least one Task 01 objective and problem. | Task 02 brief; BIZ-004 |
| BAP-03 | Policy is applied through governed, deterministic rules owned by an accountable function. | INT-2, AIB-006 |
| BAP-04 | AI-bearing capabilities are **assisting** capabilities, governed by AI oversight (BC-10.03). Decisions sit in human-accountable or rule-driven capabilities. | AIB-001 – AIB-004 |
| BAP-05 | Account activation is a rule-driven, controlled capability with no AI involvement. | AIB-002, AIB-005 |
| BAP-06 | Every human-accountable decision is recorded through Decision Audit and Traceability (BC-10.02). | AIB-007, BO-007 |
| BAP-07 | Enterprise and third-party capabilities are consumed, not replaced or re-modelled. | SCP-OUT-001, SCP-OUT-002, SCP-OUT-005 |
| BAP-08 | Provisional inputs stay visibly provisional. Jurisdiction-specific content is not assumed. | HRD-001, CON-001 |

## 3. Separation of architecture concepts

| Layer | Question | Example in this project | Defined in | Task 02 depth |
|---|---|---|---|---|
| Business capability (BC) | What must the business be able to do? | BC-03.04 Screening Alert Review | ARC-002 | L1 + L2, full traceability |
| Value stream stage (VS) | Which stage of value delivery is reached? | VS-04 Verify and Assess Customer | ARC-003 | Complete |
| Operational process (PRC) | How is the work done, by whom, in what order? | PRC-07 Screening and Alert Review | ARC-007 | Inventory only |
| Solution capability (SOL) | What must a solution provide? | SOL-10 Evidence assembly and reviewer case view | ARC-007 | Provisional candidates |
| Technical component | What deployable software implements it? | — | — | **Not defined** (later task) |

A capability can be realised by several processes and supported by several solution capabilities. These relationships are many-to-many, and ARC-007 records them. The automated validation scans capability and solution-capability names and definitions for technology terms.

## 4. Blueprint overview

```mermaid
%% business-architecture-blueprint.mmd
%% Status: DRAFT - Task 02. Layered business architecture view. Business level only; no technology.
%% Source of truth: ARC-002 (capabilities), ARC-003 (value stream), ARC-004 (decision rights), ARC-005 (information).
flowchart TB
    subgraph STAKE["Stakeholders"]
        direction LR
        K1["Applicant<br/>STK-003"]
        K2["Front line and operations<br/>STK-004, STK-005, STK-006"]
        K3["Compliance and financial crime<br/>STK-007, STK-008"]
        K4["Management and governance<br/>STK-001, STK-002, STK-010"]
    end

    subgraph VSL["Value stream VS-ONB - Onboard an Individual Retail Customer"]
        direction LR
        V1["VS-01 Initiate"] --> V2["VS-02 Capture"] --> V3["VS-03 Interpret and validate"] --> V4["VS-04 Verify and assess"] --> V6["VS-06 Decide"] --> V7["VS-07 Establish and activate"] --> V8["VS-08 Confirm and inform"]
        V4 -.->|conditional| V5["VS-05 Resolve exceptions"]
        V5 -.-> V6
    end

    subgraph CAPS["Business capabilities - ARC-002"]
        direction LR
        C1["BC-01 Customer Engagement<br/>and Application"]
        C2["BC-02 Customer Information<br/>and Evidence Management"]
        C3["BC-03 Identity Verification<br/>and Due Diligence"]
        C4["BC-04 Customer<br/>Risk Assessment"]
        C5["BC-05 Case and<br/>Exception Management"]
        C6["BC-06 Onboarding Decisioning<br/>and Approval"]
        C7["BC-07 Account<br/>Establishment"]
        C8["BC-08 Customer Communication<br/>and Status Transparency"]
        C9["BC-09 Orchestration and<br/>Performance Management"]
        C10["BC-10 Governance,<br/>Risk and Control"]
    end

    subgraph INFO["Key business information - ARC-005"]
        direction LR
        I1["Application and status"]
        I2["Customer profile and evidence"]
        I3["Due diligence, screening<br/>and risk rating"]
        I4["Decision and activation records"]
        I5["AI contribution records"]
    end

    subgraph EXT["External capabilities consumed - not replaced"]
        direction LR
        X1["Core banking and CRM<br/>XC-01, XC-02"]
        X2["Identity verification and screening<br/>XC-03, XC-04"]
        X3["Financial crime investigation<br/>XC-05"]
        X4["Enterprise AI governance, privacy,<br/>access and retention XC-06 to XC-09"]
    end

    subgraph GOVR["Binding constraints and accountability"]
        direction LR
        G1["AIB-001 to AIB-010<br/>AI and automation boundaries"]
        G2["DR-01 to DR-13<br/>human decision rights"]
    end

    STAKE --> VSL
    VSL -->|enabled by| CAPS
    CAPS -->|create and use| INFO
    CAPS -->|consume| EXT
    GOVR -.->|constrain| CAPS
    C10 -.->|governs| GOVR

    classDef stake fill:#e8f1fb,stroke:#2b5c8a,color:#10263d
    classDef vs fill:#eef6ee,stroke:#2e7d32,color:#163b18
    classDef cap fill:#fff4e0,stroke:#c77d00,color:#3a2a00
    classDef info fill:#f3eefb,stroke:#6a4c9c,color:#2a1a45
    classDef ext fill:#f1f1f1,stroke:#616161,color:#212121
    classDef gov fill:#fdecea,stroke:#b42318,color:#5a1410
    class K1,K2,K3,K4 stake
    class V1,V2,V3,V4,V5,V6,V7,V8 vs
    class C1,C2,C3,C4,C5,C6,C7,C8,C9,C10 cap
    class I1,I2,I3,I4,I5 info
    class X1,X2,X3,X4 ext
    class G1,G2 gov
```

## 5. Business capability map

The map has **10 L1 domains** and **40 L2 capabilities**, plus **9 external capabilities** that onboarding consumes. 5 L2 capabilities are new in Task 02 and are pending scope confirmation (DEC-102, PCR-002). In the diagram, these have dashed borders.

```mermaid
%% business-capability-map.mmd
%% Status: DRAFT - Task 02. GENERATED from ARC-002 - do not edit by hand.

flowchart TB
    subgraph BC_01["BC-01 Customer Engagement and Application"]
        direction TB
        BC_01_01["BC-01.01<br/>Application Initiation and Access"]
        BC_01_02["BC-01.02<br/>Product Eligibility Pre-qualification"]
        BC_01_03["BC-01.03<br/>Customer Information Capture"]
        BC_01_04["BC-01.04<br/>Consent and Disclosure Management"]
        BC_01_05["BC-01.05<br/>Customer Guidance and Assistance"]
    end
    subgraph BC_02["BC-02 Customer Information and Evidence Management"]
        direction TB
        BC_02_01["BC-02.01<br/>Document Collection and Capture Quality"]
        BC_02_02["BC-02.02<br/>Document Interpretation and Data Extraction"]
        BC_02_03["BC-02.03<br/>Information Validation and Reconciliation"]
        BC_02_04["BC-02.04<br/>Onboarding Evidence Management"]
        BC_02_05["BC-02.05<br/>Application Information Management"]
    end
    subgraph BC_03["BC-03 Identity Verification and Due Diligence"]
        direction TB
        BC_03_01["BC-03.01<br/>Identity Verification Coordination"]
        BC_03_02["BC-03.02<br/>Customer Due Diligence Management"]
        BC_03_03["BC-03.03<br/>Screening Coordination"]
        BC_03_04["BC-03.04<br/>Screening Alert Review"]
        BC_03_05["BC-03.05<br/>Financial Crime Escalation"]
    end
    subgraph BC_04["BC-04 Customer Risk Assessment"]
        direction TB
        BC_04_01["BC-04.01<br/>Customer Risk Rating"]
        BC_04_02["BC-04.02<br/>Risk Assessment Explanation"]
        BC_04_03["BC-04.03<br/>Risk Rating Override Management"]
    end
    subgraph BC_05["BC-05 Case and Exception Management"]
        direction TB
        BC_05_01["BC-05.01<br/>Exception Detection and Classification"]
        BC_05_02["BC-05.02<br/>Work Triage, Routing and Allocation"]
        BC_05_03["BC-05.03<br/>Exception Resolution"]
        BC_05_04["BC-05.04<br/>Case Preparation for Human Review"]
        BC_05_05["BC-05.05<br/>Onboarding Service Level Management"]
    end
    subgraph BC_06["BC-06 Onboarding Decisioning and Approval"]
        direction TB
        BC_06_01["BC-06.01<br/>Eligibility Determination"]
        BC_06_02["BC-06.02<br/>Approval Authority Management"]
        BC_06_03["BC-06.03<br/>Onboarding Decision Management"]
    end
    subgraph BC_07["BC-07 Account Establishment"]
        direction TB
        BC_07_01["BC-07.01<br/>Customer and Account Set-up Coordination"]
        BC_07_02["BC-07.02<br/>Account Activation Control"]
    end
    subgraph BC_08["BC-08 Customer Communication and Status Transparency"]
        direction TB
        BC_08_01["BC-08.01<br/>Application Status Tracking"]
        BC_08_02["BC-08.02<br/>Customer Notification Management"]
        BC_08_03["BC-08.03<br/>Customer Information Request Management"]
    end
    subgraph BC_09["BC-09 Onboarding Orchestration and Performance Management"]
        direction TB
        BC_09_01["BC-09.01<br/>Onboarding Journey Orchestration"]
        BC_09_02["BC-09.02<br/>Operational Performance Reporting"]
        BC_09_03["BC-09.03<br/>Capacity and Demand Planning"]
        BC_09_04["BC-09.04<br/>Benefits and KPI Measurement"]
    end
    subgraph BC_10["BC-10 Onboarding Governance, Risk and Control"]
        direction TB
        BC_10_01["BC-10.01<br/>Onboarding Policy and Business Rule Management"]
        BC_10_02["BC-10.02<br/>Decision Audit and Traceability"]
        BC_10_03["BC-10.03<br/>AI Oversight and Performance Monitoring"]
        BC_10_04["BC-10.04<br/>Onboarding Quality Assurance and Control Testing"]
        BC_10_05["BC-10.05<br/>Verification Provider Service Management"]
    end
    BC_01 ~~~ BC_03
    BC_02 ~~~ BC_04
    BC_03 ~~~ BC_05
    BC_04 ~~~ BC_06
    BC_05 ~~~ BC_07
    BC_06 ~~~ BC_08
    BC_07 ~~~ BC_09
    BC_08 ~~~ BC_10
    classDef differentiating fill:#e8f1fb,stroke:#2b5c8a,color:#10263d
    classDef core fill:#eef6ee,stroke:#2e7d32,color:#163b18
    classDef supporting fill:#fff4e0,stroke:#c77d00,color:#3a2a00
    classDef governing fill:#fdecea,stroke:#b42318,color:#5a1410
    classDef newcap stroke-dasharray:5 5,stroke-width:2px
    class BC_01_01,BC_01_03,BC_01_05,BC_08_01,BC_08_02 differentiating
    class BC_01_02,BC_01_04,BC_02_01,BC_02_02,BC_02_03,BC_02_04,BC_02_05,BC_03_01,BC_03_02,BC_03_03,BC_03_04,BC_03_05,BC_04_01,BC_04_03,BC_05_01,BC_05_02,BC_05_03,BC_06_01,BC_06_03,BC_07_01,BC_07_02,BC_08_03,BC_09_01 core
    class BC_04_02,BC_05_04,BC_05_05,BC_09_02,BC_09_03,BC_09_04,BC_10_05 supporting
    class BC_06_02,BC_10_01,BC_10_02,BC_10_03,BC_10_04 governing
    class BC_01_04,BC_10_01,BC_10_03,BC_10_04,BC_10_05 newcap
```

### 5.1 L1 domain summary

| L1 domain | Purpose | L2 capabilities | Accountable (proposed) |
|---|---|---|---|
| BC-01 Customer Engagement and Application | Let prospective customers start, complete and understand their application with minimum effort. | 5 (BC-01.01 – BC-01.05) | STK-002 Business Owner — Customer Onboarding |
| BC-02 Customer Information and Evidence Management | Obtain, interpret, validate and retain accurate customer information and supporting evidence. | 5 (BC-02.01 – BC-02.05) | STK-002 Business Owner — Customer Onboarding |
| BC-03 Identity Verification and Due Diligence | Establish who the customer is and apply due diligence and screening as policy requires. | 5 (BC-03.01 – BC-03.05) | STK-007 Compliance Function |
| BC-04 Customer Risk Assessment | Determine and explain the customer risk rating using the approved methodology. | 3 (BC-04.01 – BC-04.03) | STK-007 Compliance Function |
| BC-05 Case and Exception Management | Detect, route and resolve exceptions and prepare cases for accountable human review. | 5 (BC-05.01 – BC-05.05) | STK-002 Business Owner — Customer Onboarding |
| BC-06 Onboarding Decisioning and Approval | Reach and record accountable onboarding decisions within delegated authority. | 3 (BC-06.01 – BC-06.03) | STK-002 Business Owner — Customer Onboarding |
| BC-07 Account Establishment | Establish and activate approved customers and accounts in the systems of record under control. | 2 (BC-07.01 – BC-07.02) | STK-002 Business Owner — Customer Onboarding |
| BC-08 Customer Communication and Status Transparency | Keep applicants informed, and request and receive what is needed from them. | 3 (BC-08.01 – BC-08.03) | STK-002 Business Owner — Customer Onboarding |
| BC-09 Onboarding Orchestration and Performance Management | Coordinate the end-to-end onboarding flow and measure and plan its performance. | 4 (BC-09.01 – BC-09.04) | STK-002 Business Owner — Customer Onboarding |
| BC-10 Onboarding Governance, Risk and Control | Define, assure and evidence the rules, controls and AI oversight under which onboarding operates. | 5 (BC-10.01 – BC-10.05) | STK-002 Business Owner — Customer Onboarding |

### 5.2 Capabilities identified in Task 02

| Capability | Why it is needed (summary) | Pending |
|---|---|---|
| BC-01.04 Consent and Disclosure Management | Evidenced acceptance of terms and consents is needed in any jurisdiction; content depends on DEC-001. | DEC-102, ASM-105 |
| BC-10.01 Onboarding Policy and Business Rule Management | Deterministic policy rules (INT-2, AIB-006) need an owner, approval and versioning. | DEC-102, DEC-103 |
| BC-10.03 AI Oversight and Performance Monitoring | AI monitoring, override analysis and fallback (RSK-002, RSK-013, KPI-023, AIB-009) need an owned capability. | DEC-102, DEC-104 |
| BC-10.04 Onboarding Quality Assurance and Control Testing | KPI-008 and KPI-022 assume QA sampling. | DEC-102 |
| BC-10.05 Verification Provider Service Management | Retained providers (SCP-OUT-005) are a dependency to manage (RSK-010). | DEC-102 |

### 5.3 Automation posture and human accountability

| Automation posture | Capabilities | Count |
|---|---|---|
| RULES_DRIVEN | BC-01.01, BC-01.02, BC-01.03, BC-01.04, BC-02.03, BC-02.04, BC-02.05, BC-04.01, BC-05.01, BC-06.01, BC-07.02, BC-08.01, BC-08.02, BC-08.03, BC-09.01, BC-10.02 | 16 |
| AI_ASSISTED | BC-01.05, BC-02.01, BC-02.02, BC-04.02, BC-05.02, BC-05.04 | 6 |
| HUMAN_ACCOUNTABLE | BC-03.02, BC-03.04, BC-03.05, BC-04.03, BC-05.03, BC-06.02, BC-06.03 | 7 |
| COORDINATION | BC-03.01, BC-03.03, BC-07.01 | 3 |
| MANAGEMENT_AND_OVERSIGHT | BC-05.05, BC-09.02, BC-09.03, BC-09.04, BC-10.01, BC-10.03, BC-10.04, BC-10.05 | 8 |

The following postures follow the binding constraints and are checked by validation:

- **No AI in decision-making capabilities.** Every capability with posture HUMAN_ACCOUNTABLE has at least one decision right (ARC-004), and no decision right gives AI more than an ADVISORY role.
- **AI in screening alert review.** BC-03.04 is the only HUMAN_ACCOUNTABLE capability that hosts AI (AI-004). There it is advisory and subject to DEC-006.
- **No AI in account establishment.** BC-07.01 and BC-07.02 carry no AI opportunities.
- **Oversight of every AI-bearing capability.** All 11 AI-bearing capabilities are GOVERNED_BY BC-10.03.

## 6. Customer onboarding value stream

Value stream **VS-ONB — Onboard an Individual Retail Customer** has 8 stages. VS-05 is conditional. The segment named here is the provisional ASM-001.

```mermaid
%% onboarding-value-stream.mmd
%% Status: DRAFT - Task 02. GENERATED from ARC-003 - do not edit by hand.

flowchart LR
    VS_01["VS-01 Initiate Application<br/><i>The applicant knows early whether they can apply and has a saved application to continue.</i><br/>Enabled by: BC-01.01, BC-01.02, BC-01.04"]
    VS_02["VS-02 Capture Information and Evidence<br/><i>A complete submission, made once, with fewer later requests.</i><br/>Enabled by: BC-01.03, BC-01.04, BC-01.05, BC-02.01, BC-02.04"]
    VS_03["VS-03 Interpret and Validate Information<br/><i>Accurate, trustworthy customer information without manual re-keying.</i><br/>Enabled by: BC-02.02, BC-02.03, BC-02.04"]
    VS_04["VS-04 Verify and Assess Customer<br/><i>Assurance that the bank knows who the customer is and has applied its controls consistently.</i><br/>Enabled by: BC-02.04, BC-03.01, BC-03.02, BC-03.03, BC-03.04, BC-03.05, BC-04.01, BC-04.02, BC-04.03, BC-05.04, BC-10.05"]
    VS_05{{"VS-05 Resolve Exceptions and Information Gaps<br/><i>Problem cases are resolved quickly and consistently rather than stalling.</i><br/>Enabled by: BC-05.01, BC-05.02, BC-05.03, BC-05.04, BC-08.03"}}
    VS_06["VS-06 Decide<br/><i>A clear, explainable and accountable decision.</i><br/>Enabled by: BC-05.04, BC-06.01, BC-06.02, BC-06.03"]
    VS_07["VS-07 Establish and Activate Account<br/><i>A usable account, available as soon as controls allow.</i><br/>Enabled by: BC-07.01, BC-07.02"]
    VS_08["VS-08 Confirm and Inform<br/><i>Certainty about the outcome and the next steps.</i><br/>Enabled by: BC-08.02"]
    TRIG(["Trigger: A prospective individual retail customer decides to open an account with the bank."])
    VALUE(["End state: An active account the customer can use, and confidence in how they were treated."])
    TRIG --> VS_01 --> VS_02 --> VS_03 --> VS_04 --> VS_06
    VS_04 -.->|exceptions or gaps| VS_05
    VS_02 -.->|exceptions or gaps| VS_05
    VS_03 -.->|exceptions or gaps| VS_05
    VS_05 -.->|resolved| VS_06
    VS_06 -->|approved| VS_07 --> VS_08
    VS_06 -->|declined| VS_08
    VS_08 --> VALUE
    XCUT["Cross-cutting capabilities: BC-02.05, BC-05.05, BC-08.01, BC-09.01, BC-09.02, BC-09.03, BC-09.04, BC-10.01, BC-10.02, BC-10.03, BC-10.04"]
    XCUT -.- VS_04
    classDef stage fill:#eef6ee,stroke:#2e7d32,color:#163b18
    classDef cond fill:#fff4e0,stroke:#c77d00,color:#3a2a00,stroke-dasharray:5 5
    classDef term fill:#e8f1fb,stroke:#2b5c8a,color:#10263d
    classDef xcut fill:#f1f1f1,stroke:#616161,color:#212121
    class VS_01,VS_02,VS_03,VS_04,VS_06,VS_07,VS_08 stage
    class VS_05 cond
    class TRIG,VALUE term
    class XCUT xcut
```

| Stage | Value item | Journey stages | Human control points |
|---|---|---|---|
| VS-01 Initiate Application | The applicant knows early whether they can apply and has a saved application to continue. | JS-01 | — |
| VS-02 Capture Information and Evidence | A complete submission, made once, with fewer later requests. | JS-02, JS-03 | — |
| VS-03 Interpret and Validate Information | Accurate, trustworthy customer information without manual re-keying. | JS-04, JS-05 | DR-06, DR-07 |
| VS-04 Verify and Assess Customer | Assurance that the bank knows who the customer is and has applied its controls consistently. | JS-06, JS-07, JS-08, JS-09 | DR-03, DR-04, DR-05, DR-09 |
| VS-05 Resolve Exceptions and Information Gaps (conditional) | Problem cases are resolved quickly and consistently rather than stalling. | JS-10 | DR-08 |
| VS-06 Decide | A clear, explainable and accountable decision. | JS-11 | DR-01, DR-13 |
| VS-07 Establish and Activate Account | A usable account, available as soon as controls allow. | JS-12 | DR-02 |
| VS-08 Confirm and Inform | Certainty about the outcome and the next steps. | JS-13 | DR-11 |

Stage entry and exit criteria, KPIs and the enabling capabilities for each stage are in ARC-003.

## 7. Ownership and accountability

- The RACI for each L1 domain and the accountable and responsible owners for each L2 capability are proposed in ARC-004, using BIZ-003 role archetypes. No named individuals are assigned (DEC-101).
- **Accountability distribution (proposed):** STK-002 Business Owner — Customer Onboarding: 25; STK-007 Compliance Function: 8; STK-008 Financial Crime / AML Function: 3; STK-015 Product Management — Retail Deposit Products: 2; STK-001 Business Sponsor: 1; STK-010 Model Risk Management / AI Governance: 1.
- **Decision rights.** 13 decision rights (DR-01 – DR-13) identify every accountable human decision. 6 have ai_role NONE and 7 have ADVISORY. None allow AI to decide.
- **Contested ownership.** Ownership of risk rating (DEC-010), policy rules (DEC-103) and AI oversight (DEC-104) is contested and is the main ownership risk (RSK-102).

## 8. Capability relationships and dependencies

ARC-005 records **82 directional relationships** and **22 business information concepts**. The L1-level view below aggregates them; edge labels show the number of underlying relationships.

```mermaid
%% capability-dependency-map.mmd
%% Status: DRAFT - Task 02. GENERATED from ARC-005 - do not edit by hand.

flowchart LR
    subgraph DOM["Onboarding business capability domains"]
        BC_01["BC-01<br/>Customer Engagement and Application"]
        BC_02["BC-02<br/>Customer Information and Evidence Management"]
        BC_03["BC-03<br/>Identity Verification and Due Diligence"]
        BC_04["BC-04<br/>Customer Risk Assessment"]
        BC_05["BC-05<br/>Case and Exception Management"]
        BC_06["BC-06<br/>Onboarding Decisioning and Approval"]
        BC_07["BC-07<br/>Account Establishment"]
        BC_08["BC-08<br/>Customer Communication and Status Transparency"]
        BC_09["BC-09<br/>Onboarding Orchestration and Performance Management"]
        BC_10["BC-10<br/>Onboarding Governance, Risk and Control"]
    end
    subgraph EXTC["External capabilities"]
        XC_01[["XC-01<br/>Core Banking Account Management"]]
        XC_02[["XC-02<br/>Customer Relationship and Customer Master Management"]]
        XC_03[["XC-03<br/>Identity Verification Services"]]
        XC_04[["XC-04<br/>Screening Services"]]
        XC_05[["XC-05<br/>Financial Crime Investigation and Reporting"]]
        XC_06[["XC-06<br/>Enterprise Model Risk Management and AI Governance"]]
        XC_07[["XC-07<br/>Enterprise Data Protection and Privacy Management"]]
        XC_08[["XC-08<br/>Enterprise Identity and Access Management"]]
        XC_09[["XC-09<br/>Enterprise Records Retention"]]
    end
    BC_01 -->|information flow x3| BC_02
    BC_01 -.->|governed by x2| BC_10
    BC_01 ==>|depends on external x1| XC_07
    BC_02 -->|triggers x1| BC_03
    BC_02 -->|triggers x1| BC_05
    BC_02 -->|information flow x1| BC_08
    BC_02 -.->|governed by x4| BC_10
    BC_02 ==>|depends on external x1| XC_09
    BC_03 -->|information flow x1| BC_02
    BC_03 -->|information flow x2| BC_04
    BC_03 -.->|governed by x2| BC_10
    BC_03 -->|information flow x3| BC_10
    BC_03 ==>|depends on external x1| XC_03
    BC_03 ==>|depends on external x1| XC_04
    BC_03 ==>|depends on external x1| XC_05
    BC_04 -->|information flow x1| BC_03
    BC_04 -->|information flow x1| BC_06
    BC_04 -.->|governed by x2| BC_10
    BC_04 -->|information flow x1| BC_10
    BC_05 -.->|supports x1| BC_03
    BC_05 -.->|supports x1| BC_06
    BC_05 -->|triggers x1| BC_08
    BC_05 -.->|governed by x4| BC_10
    BC_05 -->|information flow x1| BC_10
    BC_06 -->|triggers x1| BC_07
    BC_06 -->|triggers x1| BC_08
    BC_06 -.->|governed by x1| BC_10
    BC_06 -->|information flow x2| BC_10
    BC_06 ==>|depends on external x1| XC_08
    BC_07 -->|triggers x1| BC_08
    BC_07 -.->|governed by x1| BC_10
    BC_07 -->|information flow x1| BC_10
    BC_07 ==>|depends on external x1| XC_01
    BC_07 ==>|depends on external x1| XC_02
    BC_08 -->|information flow x1| BC_01
    BC_08 -.->|governed by x2| BC_10
    BC_09 -->|information flow x1| BC_02
    BC_09 -.->|governed by x2| BC_10
    BC_10 ==>|depends on external x1| XC_03
    BC_10 ==>|depends on external x1| XC_04
    BC_10 ==>|depends on external x1| XC_06
    classDef dom fill:#fff4e0,stroke:#c77d00,color:#3a2a00
    classDef ext fill:#f1f1f1,stroke:#616161,color:#212121
    class BC_01,BC_02,BC_03,BC_04,BC_05,BC_06,BC_07,BC_08,BC_09,BC_10 dom
    class XC_01,XC_02,XC_03,XC_04,XC_05,XC_06,XC_07,XC_08,XC_09 ext
```

Key dependency observations:

1. **BC-02.03 Information Validation and Reconciliation is a hub.** Defects there propagate to verification and exceptions (RSK-001).
2. **Risk rating (BC-04.01) and due diligence (BC-03.02) depend on each other.** Policy must define how the loop terminates (DEC-010).
3. **Account set-up depends on two external systems of record** (XC-01, XC-02), which is the main delivery dependency (RSK-008).
4. **BC-10.01 and BC-10.03 govern 9 and 11 capabilities respectively** but are not yet owned (RSK-102).

## 9. Traceability to Task 01

The full matrices are in **ARC-006**. Summary:

| Coverage measure | Covered | Total |
|---|---|---|
| Business objectives covered | 8 | 8 |
| Business problems covered | 8 | 8 |
| KPIs linked to a capability | 25 | 25 |
| AI opportunities realised in a capability | 9 | 9 |
| Task 01 CAPs crosswalked | 13 | 13 |
| Journey stages covered | 13 | 13 |
| AI boundaries cited by a capability | 10 | 10 |

## 10. Proposed changes to Task 01 artifacts

No approved Task 01 business artifact was modified. Six changes are recorded in GOV-002:

| ID | Target | Status | Summary |
|---|---|---|---|
| PCR-001 | BIZ-008 | PROPOSED | Point provisional CAP-xxx to the ARC-002 crosswalk |
| PCR-002 | BIZ-008 | PROPOSED | Add five in-scope items for the new capabilities |
| PCR-003 | BIZ-005 | PROPOSED | Merge or cross-reference the Task 02 register (ARC-008) |
| PCR-004 | README | APPLIED | Navigation-only update for Task 02 structure and prefixes |
| PCR-005 | BIZ-007 | PROPOSED | AI-008 also traces to CAP-002 |
| PCR-006 | BIZ-008 | PROPOSED | CAP-003 should also support BO-001 |

## 11. Assumptions and open items

- **Task 02 items** (ARC-008): ASM-101 – ASM-106, DEC-101 – DEC-105, OQ-101 – OQ-103, RSK-101 – RSK-103.
- **Inherited Task 01 items** that constrain this blueprint include:
  - DEC-001 / OQ-002 (jurisdiction);
  - DEC-002, DEC-003, DEC-004 (segment, products, channels);
  - DEC-005 (approval matrix);
  - DEC-006 / DEC-007 / OQ-006 (AI governance);
  - DEC-009 (KPIs);
  - OQ-001 / OQ-005 / DEC-013 (sponsor and authority); and
  - OQ-003 / OQ-008 / OQ-012 (real process, operational and financial data).

  All keep their Task 01 statuses.

## 12. Boundaries of this task

Task 02 produced business architecture only. It did not produce source code, APIs, data or database schemas, AI agents, model gateways, technology choices or detailed technical architecture. It did not start Task 03.

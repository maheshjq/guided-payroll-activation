# BIZ-006 — Customer Onboarding Journey

| Attribute | Value |
|---|---|
| Document ID | BIZ-006 |
| Version | 0.1.0 |
| Status | DRAFT |
| Date | 2026-10-31 |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Required reviewers | STK-002 Business Owner, STK-005/STK-006 Operations, STK-007 Compliance, STK-008 Financial Crime |
| Diagram sources | `docs/diagrams/current-state-journey.mmd`, `docs/diagrams/proposed-future-state-journey.mmd` (embedded verbatim below) |

> **Provisional model.** No actual bank process documentation was available. The current-state journey is a **generic, illustrative** model of common industry patterns (`ILLUSTRATIVE`), and its pain points are **hypotheses** (HYP-001 – HYP-008). It must be replaced or confirmed through process walkthroughs with the bank (DEP-007, OQ-003). The future-state journey is a **proposal**, not an approved design.

---

## 1. Journey stages

| Stage | Name | Purpose | Primary actor(s) | Provisional capability |
|---|---|---|---|---|
| JS-01 | Application initiation | Start, save or resume an application; product selection and basic eligibility pre-checks | STK-003, STK-004 | CAP-001 |
| JS-02 | Customer information capture | Capture the information policy requires | STK-003, STK-004 | CAP-002 |
| JS-03 | Document submission | Submit identity and supporting documents | STK-003, STK-004 | CAP-003 |
| JS-04 | Document interpretation and extraction | Identify document types and extract data | STK-005 | CAP-003 |
| JS-05 | Information validation | Validate and cross-check data | STK-005 | CAP-004 |
| JS-06 | Identity verification | Verify identity using approved methods and providers | STK-019, STK-005 | CAP-006 |
| JS-07 | Customer due diligence | Apply CDD measures appropriate to the risk level | STK-005, STK-007 | CAP-006 |
| JS-08 | Applicable screening | Screen against the lists policy requires; review potential matches | STK-008 | CAP-006 |
| JS-09 | Risk assessment | Assign a customer risk rating using the approved methodology | STK-005, STK-008 | CAP-007 |
| JS-10 | Exception handling and human review | Resolve mismatches, missing items, referrals | STK-005, STK-006 | CAP-008 |
| JS-11 | Eligibility and approval | Apply eligibility rules; human approval per policy | STK-006, STK-008 | CAP-009 |
| JS-12 | Account creation and activation | Create and activate the account in systems of record | STK-014 (systems) | CAP-010 |
| JS-13 | Customer notification | Communicate status and outcome | STK-003, STK-016 | CAP-011 |

Cross-cutting capabilities are CAP-005 (workflow coordination), CAP-012 (reporting) and CAP-013 (decision audit and evidence).

---

## 2. Current-state journey (PROVISIONAL / ILLUSTRATIVE)

```mermaid
%% current-state-journey.mmd
%% Status: DRAFT - PROVISIONAL / ILLUSTRATIVE
%% This is a generic current-state model. It is NOT based on any specific bank's process.
%% Pain points are hypotheses (HYP-xxx) to be validated (BIZ-005). Referenced from BIZ-006.
flowchart TD
    START(["Applicant decides to open an account"])

    subgraph INTAKE["Intake - Customer and front office"]
        S01["JS-01 Application initiation<br/>channel-specific forms"]
        S02["JS-02 Customer information capture<br/>long forms, manual entry"]
        S03["JS-03 Document submission<br/>upload, email or in-branch copies"]
    end

    subgraph OPS["Back office - Operations"]
        S04["JS-04 Manual document review<br/>and re-keying"]
        S05["JS-05 Manual validation<br/>and cross-checking"]
        D01{"Information complete<br/>and correct?"}
        R01["Request missing or corrected<br/>information from customer"]
        S06["JS-06 Identity verification<br/>provider result reviewed manually"]
    end

    subgraph COMPLIANCE["Compliance and financial crime"]
        S07["JS-07 Customer due diligence<br/>evidence gathered from several systems"]
        S08["JS-08 Applicable screening<br/>alerts reviewed manually"]
        S09["JS-09 Risk assessment<br/>manual factor gathering"]
    end

    subgraph REVIEW["Exceptions and approval"]
        S10["JS-10 Exception handling<br/>ad hoc queues and routing"]
        S11["JS-11 Eligibility and approval"]
    end

    subgraph DOWNSTREAM["Downstream"]
        S12["JS-12 Account set-up in core banking<br/>manual re-keying"]
        S13["JS-13 Customer notification<br/>limited interim status"]
    end

    END1(["Account active"])
    END2(["Application declined or abandoned"])

    START --> S01 --> S02 --> S03 --> S04 --> S05 --> D01
    D01 -->|No| R01
    R01 -->|customer responds| S02
    R01 -->|no response| END2
    D01 -->|Yes| S06 --> S07 --> S08 --> S09 --> S11
    S06 -->|mismatch| S10
    S08 -->|potential match| S10
    S09 -->|elevated risk| S10
    S10 --> S11
    S11 -->|approved| S12 --> S13 --> END1
    S11 -->|declined| S13
    S13 -.->|declined| END2

    P1[/"HYP-001 Long, repetitive forms drive abandonment"/]
    P2[/"HYP-002 Re-keying drives effort and errors"/]
    P3[/"HYP-003 Defects found late cause rework"/]
    P4[/"HYP-004 No exception taxonomy, routing or SLAs"/]
    P5[/"HYP-005 Evidence collation across systems"/]
    P6[/"HYP-007 No single view of application status"/]

    P1 -.- S02
    P2 -.- S04
    P3 -.- R01
    P4 -.- S10
    P5 -.- S07
    P6 -.- S13

    classDef stage fill:#eef3fb,stroke:#3d5a80,color:#1b263b
    classDef decision fill:#fff4e0,stroke:#c77d00,color:#3a2a00
    classDef pain fill:#fdecea,stroke:#b42318,color:#5a1410
    classDef terminal fill:#e8f5e9,stroke:#2e7d32,color:#1b3d1d
    class S01,S02,S03,S04,S05,S06,S07,S08,S09,S10,S11,S12,S13,R01 stage
    class D01 decision
    class P1,P2,P3,P4,P5,P6 pain
    class START,END1,END2 terminal
```

### 2.1 Current-state pain points (hypotheses)

| Stage | Hypothesised pain point | Hypothesis | Problem |
|---|---|---|---|
| JS-01, JS-02 | Long, channel-specific forms; repeated entry | HYP-001 | BP-001 |
| JS-03 | Defective documents not detected at submission | HYP-003 | BP-001, BP-004 |
| JS-04 | Manual review and re-keying of document data | HYP-002 | BP-003, BP-004 |
| JS-05 | Late discovery of missing or inconsistent information; customer re-contact loop | HYP-003 | BP-002, BP-004 |
| JS-06 – JS-09 | Evidence gathered manually from several systems; inconsistent policy application | HYP-005, HYP-006 | BP-003, BP-006 |
| JS-10 | No exception taxonomy, routing or SLAs | HYP-004 | BP-005 |
| JS-12 | Manual re-keying into core banking | HYP-008 | BP-008 |
| JS-13 | Limited interim status; customers chase updates | HYP-007 | BP-007 |

---

## 3. Proposed future-state journey (PROPOSED)

Legend: solid arrows are process flow. Dotted arrows from the *AI assistance* lane are **advisory** contributions. Dotted arrows into CAP-013 are audit records.

```mermaid
%% proposed-future-state-journey.mmd
%% Status: DRAFT - PROPOSED. Business-level journey only; not a technical architecture.
%% Dotted arrows show ADVISORY AI contributions. AI never approves, declines, disposes of alerts or activates accounts (AIB-001 - AIB-003).
%% Referenced from BIZ-006.
flowchart TD
    subgraph CUSTOMER["Customer"]
        F01["JS-01 Start or resume application"]
        F02["JS-02 Guided information capture"]
        F03["JS-03 Upload documents"]
        F13["JS-13 Receive status updates and outcome"]
    end

    subgraph WORKFLOW["Governed workflow and deterministic rules"]
        W01["Eligibility pre-check rules"]
        W05["JS-05 Deterministic validation<br/>formats, dates, cross-field rules"]
        W06["JS-06 Coordinate identity verification"]
        W07["JS-07 Determine CDD requirements<br/>from policy and risk level"]
        W08["JS-08 Coordinate applicable screening"]
        W09["JS-09 Risk rating by approved<br/>rules methodology"]
        D01{"Exception raised, or<br/>human approval required<br/>by policy?"}
        W11["JS-11 Apply eligibility rules<br/>and record decision"]
        W12["JS-12 Controlled account<br/>activation request"]
        W13["JS-13 Template-based notification"]
        AUD[("CAP-013 Decision audit<br/>and evidence record")]
    end

    subgraph AI["AI assistance - advisory only"]
        A02["AI-002 Document quality check"]
        A01["AI-001 Classify and extract fields"]
        A03["AI-003 Consistency assistance"]
        A04["AI-004 Alert evidence preparation"]
        A05["AI-005 Risk factor explanation"]
        A06["AI-006 Exception triage recommendation"]
        A07["AI-007 Source-cited case summary"]
        A08["AI-008 Guidance and message drafting"]
    end

    subgraph HUMAN["Human review and accountable decisions"]
        H04["Verify critical extracted fields"]
        H08["Screening alert disposition"]
        H10["JS-10 Exception resolution"]
        H11["JS-11 Approval decision<br/>per approval matrix DEC-005"]
    end

    subgraph SYSTEMS["Existing providers and systems of record"]
        IDV[["Identity verification providers"]]
        SCR[["Screening capability"]]
        CBS[["Core banking and CRM"]]
        FCP[["Existing financial crime<br/>escalation process"]]
    end

    F01 --> W01 --> F02 --> F03 --> A02
    A02 -->|re-capture needed| F03
    A02 -->|acceptable| A01 --> H04 --> W05
    A08 -.-> F02
    A03 -.-> W05
    W05 -->|material mismatch| H10
    W05 -->|valid| W06
    W06 <--> IDV
    W06 --> W07 --> W08
    W08 <--> SCR
    W08 -->|potential match| A04 -.-> H08
    W08 -->|potential match| H08
    H08 -->|escalate| FCP
    H08 -->|cleared| W09
    W08 -->|no alert| W09
    A05 -.-> W09
    W09 --> D01
    D01 -->|exception| A06 -.-> H10
    D01 -->|exception| H10
    H10 -->|resolved| D01
    D01 -->|approval required| H11
    D01 -->|no exception and policy permits rules-only path| W11
    A07 -.-> H10
    A07 -.-> H11
    H11 -->|approved| W11
    H11 -->|declined| W13
    W11 --> W12 --> CBS
    CBS -->|activated| W13
    A08 -.-> W13
    W13 --> F13

    W05 -.-> AUD
    W09 -.-> AUD
    H08 -.-> AUD
    H10 -.-> AUD
    H11 -.-> AUD
    W12 -.-> AUD

    classDef cust fill:#e8f1fb,stroke:#2b5c8a,color:#10263d
    classDef wf fill:#eef6ee,stroke:#2e7d32,color:#163b18
    classDef ai fill:#f3eefb,stroke:#6a4c9c,color:#2a1a45
    classDef human fill:#fff4e0,stroke:#c77d00,color:#3a2a00
    classDef sys fill:#f1f1f1,stroke:#616161,color:#212121
    class F01,F02,F03,F13 cust
    class W01,W05,W06,W07,W08,W09,D01,W11,W12,W13,AUD wf
    class A01,A02,A03,A04,A05,A06,A07,A08 ai
    class H04,H08,H10,H11 human
    class IDV,SCR,CBS,FCP sys
```

### 3.1 Future-state stage design

| Stage | Future-state behaviour | Approach (BIZ-007) | AI support | Human control point | Key KPIs |
|---|---|---|---|---|---|
| JS-01 | Single application across channels with save and resume; rule-based eligibility pre-check | DETERMINISTIC_RULES | — | — | KPI-001 |
| JS-02 | Adaptive, guided capture; real-time completeness checks; plain-language guidance | HYBRID | AI-008 | — | KPI-001, KPI-014 |
| JS-03 | Quality feedback at capture with immediate re-capture | HYBRID | AI-002 | Customer may override; item flagged for review | KPI-013, KPI-014 |
| JS-04 | AI classification and extraction with source linkage | HYBRID | AI-001 | Verification of critical fields (AIB-004) | KPI-005, KPI-009 |
| JS-05 | Deterministic validation; AI-assisted variant matching | HYBRID | AI-003 | Material mismatches resolved by a human | KPI-008, KPI-013 |
| JS-06 | Automated coordination of existing identity verification providers | HYBRID | — | Provider referrals reviewed by a human | KPI-011 |
| JS-07 | CDD requirements derived from policy rules and risk level; evidence checklist | HYBRID | AI-007 | Enhanced measures need human judgement | KPI-019 |
| JS-08 | Coordinated screening; AI-prepared alert evidence | HYBRID | AI-004 (subject to DEC-006) | **All alerts dispositioned by an authorised human** (AIB-003) | KPI-020, KPI-022 |
| JS-09 | Risk rating computed by approved rules; AI explanation of factors | HYBRID | AI-005 | Rating overrides by a human with rationale | KPI-019 |
| JS-10 | Exception taxonomy, triage recommendation, SLA timers, case summaries | HYBRID | AI-006, AI-007 | Exceptions resolved only by humans | KPI-015 – KPI-018 |
| JS-11 | Eligibility rules; approval routed per approval matrix | HYBRID | AI-007 (summary only) | **Approval by an authorised human where policy requires** (AIB-001, DEC-005) | KPI-011, KPI-021 |
| JS-12 | Controlled, deterministic activation request after all checks and approvals | DETERMINISTIC_RULES | — (excluded, AIB-002) | Authorisation enforced by workflow | KPI-010, KPI-012 |
| JS-13 | Proactive, template-governed status and outcome notifications | HYBRID | AI-008 | Template approval; sampling | KPI-004, KPI-024 |

### 3.2 Key differences from the current state

1. **Defects caught at source** (JS-02, JS-03) rather than downstream. Addresses HYP-001 and HYP-003.
2. **Interpretation effort shifted to AI under verification** (JS-04, JS-05). Addresses HYP-002.
3. **One governed workflow and application state** across all stages. Addresses HYP-007 and HYP-008.
4. **Exceptions are first-class work items** with taxonomy, routing and SLAs. Addresses HYP-004.
5. **Reviewers receive a complete, source-cited evidence pack**. Addresses HYP-005.
6. **Policy applied by deterministic rules**, consistently. Addresses HYP-006.
7. **Every decision is recorded with full evidence** (CAP-013).

### 3.3 What does not change

- Identity verification and screening continue to use existing providers and capabilities (SCP-OUT-005).
- Systems of record stay the existing core banking and CRM (SCP-OUT-001, SCP-OUT-002).
- Human accountability for approval, alert disposition and escalation stays in place.

---

## 4. Open items for the journey

| Item | Reference |
|---|---|
| Confirm the actual current-state process through walkthroughs | OQ-003, DEP-007 |
| Channels in scope | DEC-004 |
| Approval matrix and any rules-only approval path | DEC-005 |
| Conditional activation permissibility (default: not permitted) | DEC-012 |
| Accepted document list | OQ-004 |
| Exception taxonomy and SLAs | OQ-009 |

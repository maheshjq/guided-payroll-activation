# BIZ-002 — Business Case and Value Model

| Attribute | Value |
|---|---|
| Document ID | BIZ-002 |
| Version | 0.1.0 |
| Status | DRAFT — **not approved**. Financial values are intentionally absent (CON-006). |
| Date | 2026-10-31 |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Approval authority | STK-001 Business Sponsor (to be confirmed — DEC-013) |
| Required reviewers | STK-001, STK-002, STK-007, STK-009, STK-010, STK-018 |
| Inputs | BIZ-001, BIZ-003, BIZ-004, BIZ-005, BIZ-006, BIZ-007, BIZ-008 |

> **No monetary figures appear in this document.** No bank baselines, volumes or financial parameters were provided. The document defines the **value logic** and the **calculation methodology**. Values are added only from data the bank supplies and confirms (DEC-009, OQ-008, OQ-012).

---

## 1. Executive summary

Individual retail onboarding is hypothesised to suffer from abandonment, long and unpredictable turnaround, heavy manual effort, rework, ad-hoc exception handling, inconsistent control application and poor visibility (BP-001 – BP-008). The proposed response is a governed onboarding capability: a single orchestrated workflow, deterministic policy rules, AI assistance limited to interpretation, summarisation, triage and guidance, and accountable human decisions with a full audit trail.

The business case is **ready for methodology review only**. Approval requires:

1. confirmation of the problems with bank data (OQ-003);
2. baselines for the KPIs (DEC-009);
3. approved financial parameters (OQ-012);
4. confirmation of the applicable Sri Lankan regulatory obligations (OQ-002) and licence category (OQ-017); the jurisdiction is selected (DEC-001); and
5. AI governance classification (DEC-007).

---

## 2. Value chain — end-to-end traceability

Business Problem → Business Objective → Required Capability (provisional) → AI Opportunity → Expected Benefit → KPI → Business Value

| Problem | Objective(s) | Capabilities | AI opportunities | Benefits | KPIs | Value type |
|---|---|---|---|---|---|---|
| BP-001 Abandonment and difficult journey | BO-001, BO-004 | CAP-001, CAP-002, CAP-003, CAP-011 | AI-002, AI-008 | BEN-001, BEN-006 | KPI-001, KPI-002, KPI-003, KPI-004 | Revenue protection; customer experience |
| BP-002 Long, unpredictable turnaround | BO-004, BO-002 | CAP-005, CAP-008, CAP-010 | AI-004, AI-006, AI-007 | BEN-004 | KPI-010, KPI-011, KPI-012 | Revenue (earlier funding); experience |
| BP-003 Manual handling effort | BO-002, BO-003 | CAP-003, CAP-005 | AI-001, AI-007 | BEN-002 | KPI-005, KPI-006, KPI-007 | Cost avoidance / capacity |
| BP-004 Inaccurate or incomplete information | BO-003, BO-005 | CAP-002, CAP-003, CAP-004 | AI-001, AI-002, AI-003 | BEN-003 | KPI-008, KPI-009, KPI-013, KPI-014 | Cost avoidance (rework); data quality |
| BP-005 Ad-hoc exception handling | BO-006, BO-004 | CAP-008 | AI-004, AI-006, AI-007 | BEN-004 | KPI-015, KPI-016, KPI-017, KPI-018 | Capacity; SLA adherence |
| BP-006 Inconsistent CDD / screening / risk evidence | BO-007 | CAP-006, CAP-007, CAP-009, CAP-013 | AI-004, AI-005, AI-007 | BEN-005, BEN-008 | KPI-019, KPI-020, KPI-021, KPI-022, KPI-023 | Risk reduction; control effectiveness |
| BP-007 Limited visibility | BO-008, BO-001 | CAP-011, CAP-012 | AI-008, AI-009 | BEN-006, BEN-007 | KPI-004, KPI-024, KPI-025 | Management effectiveness; contact cost avoidance |
| BP-008 Fragmented hand-offs | BO-002, BO-004, BO-008 | CAP-005, CAP-010 | — (workflow and rules; no AI needed) | BEN-002, BEN-004 | KPI-005, KPI-010, KPI-024 | Cost avoidance; speed |

> BP-008 shows that **not every problem needs AI**. The value comes from workflow coordination and deterministic integration. This is consistent with the principle that AI is introduced only where it is justified (INT-3).

---

## 3. Benefits register

| ID | Benefit | Type | Driver (what changes) | Primary KPIs | Enablers | Owner | Status |
|---|---|---|---|---|---|---|---|
| BEN-001 | Revenue protected by fewer abandoned applications | Financial — revenue | Higher completion, lower post-submission abandonment | KPI-001, KPI-002 | CAP-001, CAP-002, AI-002, AI-008 | STK-015 | DRAFT |
| BEN-002 | Operational capacity released by less manual handling | Financial — cost avoidance / capacity | Lower handling minutes per application; higher STP within policy | KPI-005, KPI-006, KPI-007 | CAP-003, CAP-005, AI-001, AI-007 | STK-002 | DRAFT |
| BEN-003 | Rework avoided through first-time-right capture | Financial — cost avoidance | Fewer information requests and rework loops | KPI-013, KPI-014, KPI-008 | CAP-002, CAP-004, AI-001, AI-002, AI-003 | STK-002 | DRAFT |
| BEN-004 | Faster, more predictable decisions and exception resolution | Financial (time-to-revenue) and non-financial | Lower time to decision and exception resolution time | KPI-010, KPI-011, KPI-016, KPI-017 | CAP-005, CAP-008, AI-006, AI-007 | STK-002 | DRAFT |
| BEN-005 | More consistent, better-evidenced due diligence and screening | Non-financial — risk reduction | Higher CDD completeness; fewer QA findings; faster documented alert reviews | KPI-019, KPI-020, KPI-021, KPI-022 | CAP-006, CAP-007, CAP-013, AI-004, AI-005, AI-007 | STK-007 | DRAFT |
| BEN-006 | Fewer customer status enquiries and a better experience | Financial (contact cost) and non-financial | Proactive status communication | KPI-004, KPI-003 | CAP-011, AI-008 | STK-016 | DRAFT |
| BEN-007 | Better management visibility and capacity planning | Non-financial — management effectiveness | Real-time pipeline and bottleneck insight | KPI-024, KPI-025, KPI-018 | CAP-012, AI-009 | STK-002 | DRAFT |
| BEN-008 | A governed, auditable foundation for AI use in onboarding | Strategic — non-financial | Recorded and monitored AI contributions; reusable governance pattern | KPI-021, KPI-023 | CAP-013, AIB-001 – AIB-010 | STK-010 | DRAFT |

---

## 4. Value calculation methodology

All parameters are **unknown** and must come from the source shown. "Δ" means the change between the baseline and the measured post-implementation value, attributed as described in §6.

### 4.1 Parameters

| Parameter | Description | Source | Status |
|---|---|---|---|
| P-01 | Annual applications started | Channel analytics (STK-018) | NOT_ESTABLISHED |
| P-02 | Annual applications submitted | Workflow data | NOT_ESTABLISHED |
| P-03 | Share of approved applications that become funded / active accounts | Core banking | NOT_ESTABLISHED |
| P-04 | Approval rate of submitted applications | Workflow data | NOT_ESTABLISHED |
| P-05 | Average annual net revenue per new active account | Finance / Product (STK-015) | NOT_ESTABLISHED |
| P-06 | Fully loaded cost per operations staff minute | Finance (STK-001) | NOT_ESTABLISHED |
| P-07 | Average staff minutes per rework event / information request | Time-and-motion study | NOT_ESTABLISHED |
| P-08 | Cost per inbound status enquiry contact | Contact centre (STK-016) | NOT_ESTABLISHED |
| P-09 | Discount rate and evaluation horizon | Finance (OQ-012) | NOT_ESTABLISHED |
| P-10 | Benefit ramp-up profile | Programme plan | NOT_ESTABLISHED |
| P-11 | Share of released capacity that is actually realisable (redeployment / avoided hiring) | Business Owner (STK-002) | NOT_ESTABLISHED |

### 4.2 Benefit formulas

| Benefit | Formula (annualised) | Notes |
|---|---|---|
| BEN-001 | `ΔKPI-001 × P-01 × P-04 × P-03 × P-05` + `ΔKPI-002 × P-02 × P-04 × P-03 × P-05` | Count only incremental accounts; check for cannibalisation of other channels. |
| BEN-002 | `ΔKPI-005 (minutes) × decided applications × P-06 × P-11` | P-11 stops released capacity being counted as cash savings unless it is actually realised. |
| BEN-003 | `ΔKPI-014 × P-02 × P-07 × P-06` | Exclude overlap with BEN-002 (rework minutes are not counted twice). |
| BEN-004 | Time-to-revenue: `ΔKPI-010 (days) / 365 × new active accounts × P-05` (only if the product earns from day one); otherwise non-financial | Usually small; mainly a customer-experience benefit. |
| BEN-005 | Non-financial. Reported as KPI movements. Optionally a risk-adjusted view, `Δ(likelihood) × impact`, using the bank's operational-risk scenarios (STK-009) | Do **not** monetise regulatory risk without Risk Management methodology. |
| BEN-006 | `ΔKPI-004 × P-02 × P-08` | |
| BEN-007, BEN-008 | Non-financial; qualitative assessment and KPI evidence | |

### 4.3 Cost model categories (values to be estimated in later tasks)

| Category | Examples | Notes |
|---|---|---|
| One-off delivery | Discovery, design, build or configure, integration, testing, data migration, training | Depends on DEC-008 (build vs buy). |
| AI-specific one-off | Ground-truth data labelling, model validation, fairness and adversarial testing, privacy impact assessment | Required by RSK-001, RSK-004, RSK-006 and RSK-016 mitigations. |
| Recurring run | Licences and subscriptions, hosting, AI service usage, provider fees, support | |
| Recurring governance | Model monitoring, QA sampling, periodic revalidation, audit | Often under-estimated. Must be included. |
| Change and adoption | Process change, operating-model redesign, communications | RSK-014 |

### 4.4 Financial evaluation method

- Net present value over P-09 horizon: `Σ (benefits_t − costs_t) / (1 + r)^t`.
- Payback period and, if the bank requires it, internal rate of return (DEC-013).
- Sensitivity analysis on the three most uncertain parameters (expected: P-05, ΔKPI-005, P-11).
- Scenario range: conservative / expected / optimistic. Each scenario must be traceable to pilot evidence or baseline data.

---

## 5. Options for evaluation

The options let the business case isolate the **incremental value of AI** from the value of workflow and rules alone.

| Option | Description | Assessment (qualitative, provisional) |
|---|---|---|
| OPT-0 | Do nothing / keep the current process | Baseline. Problems BP-001 – BP-008 persist. |
| OPT-1 | Workflow orchestration, deterministic rules, exception management and reporting, with **no AI** | Addresses BP-002, BP-005, BP-007 and BP-008 and part of BP-006. Lower risk. Limited effect on BP-003 and BP-004. |
| OPT-2 | OPT-1 **plus governed AI assistance** (AI-001 – AI-009, subject to DEC-007) within AIB-001 – AIB-010 | **Recommended for detailed evaluation.** Adds effort and accuracy benefits (BEN-002, BEN-003) and reviewer support (BEN-005), with additional governance cost and AI risks (RSK-001 – RSK-004, RSK-013, RSK-016). |
| OPT-3 | High-autonomy AI decisioning (AI approves, activates or disposes) | **Rejected.** Violates CON-003, CON-004, AIB-001 – AIB-003 and the project brief. |

The **AI value increment** is `Value(OPT-2) − Value(OPT-1)`. Each AI opportunity must show a positive increment after its governance cost, or it is deferred (INT-3).

---

## 6. Benefit attribution and realisation

| Element | Approach |
|---|---|
| Baseline | Measured before go-live over an agreed period (BIZ-004 `measurement_approach`). |
| Attribution | Controlled pilot or phased rollout with comparison groups where feasible, so that AI effects (HYP-009, HYP-010) are separated from process changes. |
| Balanced measurement | Efficiency KPIs are always reported alongside quality and control KPIs (BIZ-004 `balancing_rule`). |
| Realisation ownership | The benefit owner in §3 confirms realised benefits. Finance validates financial benefits. |
| Review cadence | Monthly during pilot; quarterly after rollout (proposed). |

---

## 7. Risks to value

| Risk | Effect on value | Reference |
|---|---|---|
| Missing baselines | Benefits cannot be proven | RSK-009 |
| AI accuracy below thresholds | Higher verification effort; BEN-002 reduced | RSK-001, RSK-013 |
| Automation bias | Control value (BEN-005) eroded | RSK-002 |
| Integration constraints | Activation remains manual; BEN-004 reduced | RSK-008 |
| Low adoption | All benefits delayed | RSK-014 |
| AI use not permitted or restricted | Value limited to OPT-1 | ASM-009, DEC-007 |
| Data residency restrictions | AI service options narrowed; cost increased | RSK-017 |

---

## 8. Approval prerequisites (not yet satisfied)

| # | Prerequisite | Reference | Status |
|---|---|---|---|
| 1 | Problem confirmation with bank data | OQ-003 | PENDING_EXTERNAL_CONFIRMATION |
| 2 | Jurisdiction selected | DEC-001 | DECIDED (HRD-002) |
| 2a | Applicable regulatory obligations and licence category confirmed | OQ-002, OQ-017 | PENDING_EXTERNAL_CONFIRMATION |
| 3 | KPI baselines established; targets agreed | DEC-009 | PENDING_EXTERNAL_CONFIRMATION |
| 4 | Financial parameters approved | OQ-012 | PENDING_EXTERNAL_CONFIRMATION |
| 5 | AI use-case classification by AI governance | DEC-007, OQ-006 | PENDING_EXTERNAL_CONFIRMATION |
| 6 | Scope confirmation (segment, products, channels) | DEC-002, DEC-003, DEC-004 | PENDING_EXTERNAL_CONFIRMATION |
| 7 | Approval authority and evaluation method confirmed | DEC-013 | PENDING_EXTERNAL_CONFIRMATION |
| 8 | Cost estimates for OPT-1 and OPT-2 | DEC-008 (later task) | NOT_STARTED |

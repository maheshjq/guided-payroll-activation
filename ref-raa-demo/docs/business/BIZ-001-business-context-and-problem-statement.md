# BIZ-001 — Business Context and Problem Statement

| Attribute | Value |
|---|---|
| Document ID | BIZ-001 |
| Version | 0.1.0 |
| Status | DRAFT |
| Date | 2026-10-31 |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Business owner | To be assigned (STK-002) — OQ-001 |
| Required reviewers | STK-001 Business Sponsor, STK-002 Business Owner, STK-007 Compliance, STK-009 Risk Management |
| Related artifacts | BIZ-002, BIZ-003, BIZ-004, BIZ-005, BIZ-006, BIZ-007, BIZ-008 |

> **Reading note.** No specific bank has been named. The jurisdiction is Sri Lanka and the primary regulator is the Central Bank of Sri Lanka (CBSL) (HRD-002). Statements about banking practice are tagged `ILLUSTRATIVE` (common industry practice, not verified for any specific institution), `ASSUMPTION` or `HYPOTHESIS`. No statement in this document is an assertion of a legal or regulatory requirement. All jurisdiction-specific requirements are **PENDING_EXTERNAL_CONFIRMATION** (OQ-002).

**Project context**

| Attribute | Position | Reference |
|---|---|---|
| Jurisdiction | Sri Lanka | DEC-001 (DECIDED), HRD-002 |
| Primary banking regulator | Central Bank of Sri Lanka (CBSL) | HRD-002 |
| Institution model | Generic licensed banking institution | HRD-002, CON-001 |
| Specific bank | Not selected | CON-001 |
| Licence category | **Unresolved**: Licensed Commercial Bank (LCB) or Licensed Specialised Bank (LSB) | OQ-017 |
| Initial customer segment | Individual retail customers (**provisional**) | ASM-001, DEC-002 |

Naming the jurisdiction and regulator does not identify any specific obligation. Applicable requirements remain subject to research and validation (OQ-002), and may depend on the licence category (OQ-017).

---

## 1. Knowledge classification summary

| Category | Items |
|---|---|
| Confirmed project decisions (from project brief) | Banking domain is customer onboarding. The initial focus is individual retail customers, recorded as a provisional assumption (ASM-001). The approach is business-first and AI-native. AI must not bypass business rules. Agents must not have unrestricted access to banking systems. Approval and account activation stay within controlled workflows. The core banking and CRM systems are not replaced. Existing identity verification providers are not replaced. |
| Business assumptions | ASM-001 – ASM-014 (BIZ-005) |
| Hypotheses requiring validation | HYP-001 – HYP-010 (BIZ-005) |
| Illustrative examples | Marked `ILLUSTRATIVE` in this document and BIZ-006 |
| Outstanding questions and decisions | OQ-001 – OQ-017, DEC-001 – DEC-013 (BIZ-005) |

---

## 2. Business context

### 2.1 Domain overview `ILLUSTRATIVE`

Customer onboarding is the set of activities by which a bank:

1. accepts an application for a product relationship;
2. establishes and verifies who the customer is;
3. understands the purpose and expected nature of the relationship to the extent its policies require;
4. assesses the risk the relationship presents;
5. decides whether, and on what terms, to accept the customer;
6. creates and activates the account; and
7. communicates the outcome.

Onboarding is the customer's first operational experience of the bank. It is also one of the bank's main points of financial-crime and conduct control. The bank must therefore balance **speed and convenience** against **control effectiveness and evidential quality**.

### 2.2 Context drivers `ILLUSTRATIVE` / `HYPOTHESIS`

| Driver | Description | Classification |
|---|---|---|
| Customer expectations | Retail customers increasingly compare onboarding with digital-first providers and expect fast, guided, mobile-friendly journeys with visible progress. | ILLUSTRATIVE |
| Cost-to-serve pressure | Manual onboarding effort is a recurring operational cost. | ILLUSTRATIVE |
| Control expectations | Banks are generally expected to apply customer due diligence consistently and to evidence it. The **specific** obligations depend on applicable Sri Lankan requirements, which may vary by licence category, and are not asserted here (OQ-002, OQ-017). | ILLUSTRATIVE; specifics PENDING_EXTERNAL_CONFIRMATION |
| Financial-crime threat evolution | Document manipulation and synthetic identities, including AI-generated forgeries, increase the importance of robust verification. | ILLUSTRATIVE |
| AI maturity | Document interpretation, summarisation and classification are now practical. Governance, explainability and accountability are prerequisites for their use in banking. | ILLUSTRATIVE |
| Legacy fragmentation | Onboarding often spans several systems (channel, CRM, workflow, screening, core banking), and hand-offs between them are manual. | HYPOTHESIS (HYP-007, HYP-008) |

### 2.3 Domain discovery by business area

The table below records the Stage 2 analysis. "Typical challenges" are hypotheses to test with the bank. They are not observed facts.

| Area | Key activities `ILLUSTRATIVE` | Typical challenges `HYPOTHESIS` | Key information flows | Dependencies | Opportunity |
|---|---|---|---|---|---|
| Onboarding lifecycle (JS-01 → JS-13) | Initiate, capture, verify, assess, decide, activate, notify | Hand-offs across teams; no single owner of end-to-end state; unpredictable elapsed time | Application state and events across all stages | Workflow ownership, system integration (DEP-003) | Single orchestrated, observable workflow (CAP-005) |
| Customer information capture (JS-02) | Personal details, contact, address, occupation and purpose information as required by policy | Long forms; repeated entry; inconsistent data between channels; free-text ambiguity | Applicant → application record → CRM / core banking | Data standards, product eligibility rules | Guided, adaptive capture; pre-fill from documents (CAP-002, AI-008) |
| Document collection and interpretation (JS-03, JS-04) | Upload or scan identity and supporting documents; classify; extract data | Poor image quality; wrong or expired documents; manual re-keying; late discovery of defects | Document image → extracted fields → validation | Accepted document list per jurisdiction (OQ-004) | Quality checks at capture; AI-assisted extraction with deterministic validation (AI-001, AI-002) |
| Identity verification (JS-06) | Verify identity through approved methods and providers | Provider results reviewed manually; mismatches between provider result and application data | Applicant data / biometrics → IDV provider → result | Existing IDV providers (ASM-005, DEP-004) | Coordinate provider calls; structured mismatch handling (CAP-006) |
| Customer due diligence (JS-07) | Collect and assess CDD information; apply enhanced measures where policy requires | Policy interpretation varies; evidence scattered; incomplete files discovered at QA | Application data + evidence → CDD file | Bank CDD policy (ASM-007, DEP-001) | Policy-driven checklists and completeness rules; evidence pack (CAP-006, CAP-013) |
| Applicable screening (JS-08) | Screening against lists the bank's policy requires (e.g. sanctions, PEP, adverse media — `ILLUSTRATIVE`) | High volumes of potential matches; slow manual triage; inconsistent rationale | Customer data → screening provider → alerts → disposition | Screening provider (ASM-006); disposition policy | AI-assisted alert evidence summary; **human disposition remains mandatory** (AI-004, DEC-006) |
| Risk assessment (JS-09) | Assign a customer risk rating using the bank's approved methodology | Manual factor gathering; inconsistent rating; weak explanation | Risk factors → rating → required due-diligence level | Approved risk methodology (ASM-007, DEC-010) | Deterministic rating engine and explainable factor summary (CAP-007, AI-005) |
| Exception handling and human review (JS-10) | Resolve data mismatches, missing items, alerts and referrals | No standard taxonomy; ad-hoc routing; SLA breaches; poor visibility | Exception → queue → reviewer → resolution | Operating model, SLAs (OQ-009) | Exception taxonomy, triage and routing; case summaries (CAP-008, AI-006, AI-007) |
| Eligibility and approval (JS-11) | Apply product eligibility rules; human approval where policy requires | Approval authority unclear; decisions poorly evidenced | Assessment results → decision → audit record | Approval matrix (DEC-005) | Rules-based eligibility and an approval workflow with recorded rationale (CAP-009) |
| Account creation and activation (JS-12) | Create customer and account in systems of record; activate | Manual set-up; re-keying into core banking; activation delays | Approved application → core banking / CRM | Core banking integration (ASM-003, DEP-003) | Controlled, deterministic activation coordination (CAP-010) |
| Customer communication and status visibility (JS-13, cross-cutting) | Acknowledge, request information, notify of outcome | Customers lack visibility; inbound status calls; inconsistent messages | Application state → notifications → customer | Approved templates and channels (DEP-008) | Proactive, template-governed status updates (CAP-011, AI-008) |

---

## 3. Business problem statement

> **Problem statement (draft).** Individual retail customers who apply to open an account may experience an onboarding process that is slow, unpredictable and effortful. Behind it may be fragmented manual processing, late discovery of information defects, inconsistent exception handling and limited end-to-end visibility. As a result, the bank risks losing applicants, incurring avoidable operating cost, applying due-diligence controls inconsistently and being unable to show how individual onboarding decisions were reached. The bank needs a governed onboarding capability that captures complete and accurate information first time, coordinates verification, due diligence, screening and risk assessment consistently, focuses human expertise on the cases that need judgement, and gives customers and management continuous visibility of progress, without weakening control or accountability.

The statement is deliberately technology-neutral. It describes **why** a solution is needed, not which technology provides it.

### 3.1 Business problems

All problems are **HYPOTHESES at problem level** until they are confirmed with bank data (OQ-003, DEP-002).

| ID | Business problem | Primary area | Root-cause hypotheses | Linked objectives |
|---|---|---|---|---|
| BP-001 | Applicants experience a lengthy, repetitive and unclear onboarding journey, which leads to abandonment and dissatisfaction. | Customer experience | HYP-001, HYP-003 | BO-001, BO-004 |
| BP-002 | Onboarding turnaround time is long and unpredictable. | Turnaround | HYP-003, HYP-004, HYP-005, HYP-008 | BO-004, BO-002 |
| BP-003 | Document and data handling relies heavily on manual, repetitive effort (re-keying, checking, collating). | Operational efficiency | HYP-002, HYP-005 | BO-002, BO-003 |
| BP-004 | Customer information is often incomplete, inaccurate or inconsistent, which causes rework and repeated customer contact. | Information accuracy / first-time-right | HYP-002, HYP-003 | BO-003, BO-005 |
| BP-005 | Exceptions are identified late, categorised inconsistently and routed ad hoc, without clear ownership or SLAs. | Exception management | HYP-004 | BO-006, BO-004 |
| BP-006 | Due diligence, screening and risk assessment may be applied and evidenced inconsistently, which weakens control effectiveness and auditability. | Risk and compliance | HYP-005, HYP-006 | BO-007 |
| BP-007 | Management and customers lack reliable, timely visibility of application status, bottlenecks and performance. | Visibility | HYP-007 | BO-008, BO-001 |
| BP-008 | Hand-offs between channels, operations, compliance and downstream systems are fragmented and largely manual. | Process integration | HYP-007, HYP-008 | BO-002, BO-004, BO-008 |

### 3.2 Root-cause hypotheses

Defined authoritatively in BIZ-005 (`hypotheses`). Summary:

| ID | Hypothesis | Validation approach |
|---|---|---|
| HYP-001 | Abandonment is driven by form length, repeated requests and unclear document requirements. | Funnel analytics; customer research |
| HYP-002 | Manual re-keying from documents is a major driver of handling effort and data errors. | Time-and-motion study; QA error analysis |
| HYP-003 | Poor-quality or incorrect document submissions at capture cause downstream rework. | Rework root-cause sampling |
| HYP-004 | The lack of an exception taxonomy, routing rules and SLAs causes queue delays. | Exception log analysis; process mining |
| HYP-005 | Reviewers spend substantial time collating evidence from several systems before deciding. | Reviewer observation; effort sampling |
| HYP-006 | Staff interpret CDD policy differently, which leads to inconsistent outcomes. | QA / compliance testing results |
| HYP-007 | No single authoritative record of application state exists. | Systems landscape review |
| HYP-008 | Hand-offs between teams and systems are manual. | Process walkthroughs |
| HYP-009 | AI-assisted extraction plus deterministic validation can reduce effort without reducing control effectiveness. | Controlled pilot against a human baseline |
| HYP-010 | Source-cited AI case summaries reduce reviewer time without reducing decision quality. | Controlled pilot; QA comparison |

### 3.3 Business consequences (if unaddressed)

| Consequence | Linked problems | Nature |
|---|---|---|
| Lost revenue from abandoned or delayed applications | BP-001, BP-002 | Financial (quantification methodology in BIZ-002) |
| Higher cost-to-serve from manual handling and rework | BP-003, BP-004, BP-008 | Financial |
| Reduced customer satisfaction and brand perception | BP-001, BP-007 | Customer / reputational |
| Inconsistent control application and weak evidence of due diligence | BP-006 | Compliance / regulatory exposure (nature depends on applicable Sri Lankan requirements, OQ-002) |
| Backlogs and SLA breaches during volume peaks | BP-005, BP-002 | Operational resilience |
| Poor management decisions caused by lack of performance data | BP-007 | Management effectiveness |
| Difficulty scaling volumes without proportional headcount | BP-003, BP-008 | Strategic |

---

## 4. Business opportunity

The bank has an opportunity to redesign onboarding as a **single, governed, observable workflow**. In that workflow:

- deterministic rules apply bank policy consistently and transparently;
- AI reduces manual interpretation effort (documents, evidence collation, triage, communication) where it is justified and controlled;
- human experts focus on cases that genuinely need judgement, supported by complete, source-referenced evidence;
- every decision is recorded with its inputs, rules, AI contributions and accountable approver;
- customers and management see progress continuously.

The opportunity is bounded by explicit scope (BIZ-008) and AI boundaries (AIB-001 – AIB-010).

---

## 5. Business vision

> *To give every eligible retail applicant a fast, clear and trustworthy path to an active account, through an onboarding capability where policy is applied consistently, AI augments rather than replaces accountable human judgement, and every decision can be explained and evidenced.*

---

## 6. Business intent

| # | Intent statement |
|---|---|
| INT-1 | Capture complete and accurate customer information **first time**, with the least customer effort. |
| INT-2 | Coordinate identity verification, due diligence, screening and risk assessment through **policy-driven, deterministic** workflow and rules. |
| INT-3 | Use AI **only where it has a justified benefit**: interpretation, summarisation, triage and guidance. Always use it **under deterministic validation and human oversight**. |
| INT-4 | Keep **approval and account activation** within controlled, authorised workflows with named human accountability where policy requires it. |
| INT-5 | Give customers, staff and management **continuous visibility** of application status and performance. |
| INT-6 | Make every onboarding outcome **auditable and explainable**. |

These intents are DRAFT and require sponsor confirmation (OQ-001).

---

## 7. Value proposition

| Beneficiary | Value proposition | Supporting benefits (BIZ-002) |
|---|---|---|
| Applicant (STK-003) | A guided, faster journey with fewer repeated requests and clear status at every step. | BEN-001, BEN-006 |
| Operations (STK-005, STK-006) | Less re-keying and evidence collation; prioritised, well-described work queues. | BEN-002, BEN-004 |
| Compliance and financial crime (STK-007, STK-008) | Consistent policy application, complete evidence packs, faster and better-documented alert reviews, with human disposition preserved. | BEN-005 |
| Risk and audit (STK-009, STK-010, STK-013) | Explainable, traceable decisions; governed AI with monitored performance. | BEN-005, BEN-008 |
| Management (STK-001, STK-002) | Real-time pipeline visibility and measurable performance; capacity to grow volumes without proportional cost. | BEN-002, BEN-007 |
| Bank (enterprise) | Revenue protection through lower abandonment, and lower cost-to-serve, while maintaining control. | BEN-001 – BEN-008 |

---

## 8. Items requiring confirmation before approval

| Item | Confirming party | Reference |
|---|---|---|
| Problem statement and BP list reflect the bank's actual situation | Business Owner, Operations | OQ-003, HYP-001 – HYP-008 |
| Applicable Sri Lankan regulatory obligations and licence category | Compliance, Legal | OQ-002, OQ-017 |
| Vision and intent statements | Business Sponsor | OQ-001 |
| Initial segment, products and channels | Business Owner, Product | DEC-002, DEC-003, DEC-004 |

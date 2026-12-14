# SAD-003 — Solution Architecture Blueprint

| Attribute | Value |
|---|---|
| Document ID | SAD-003 |
| Version | 0.1.0 |
| Status | DRAFT — for human review. Not VALIDATED or APPROVED (README §3). |
| Date | 2026-11-25 |
| Authorisation | AUTH-030 (Task 04 deliverables), within AUTH-029; decision HRD-017 |
| Source | Task 4.3 working analysis prepared in session on 2026-11-24 (session file SHA-256 `d6cfe9ee…0bfb`), with the corrections listed in the final section |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Required reviewers | STK-002, STK-014, STK-007, STK-008, STK-010, STK-011 |
| Knowledge classification | Working architecture analysis. Logical and technology-neutral. No technology, vendor or protocol selected (AUTH-029). |

**AI-Native Customer Onboarding**

> **Status:** DRAFT repository artefact created under AUTH-030. It has **not** received formal human approval.
>
> **Session labels:** Task 4.1, 4.2, 4.3 and 4.4 correspond to SAD-001, SAD-002, SAD-003 and SAD-005. References in this document to "Task 4.n" mean those documents.
>
> **Identifier conventions.** The following are registered Task 04 prefixes (README §5, PCR-034). Their values are unchanged from the working analysis:
>
> | Prefix | Meaning |
> |---|---|
> | LBB-nn | logical building block (catalogue: SAD-004) |
> | LY-n | logical layer |
> | DP-n | solution design principle |
> | VP-nn | variation point (register: SAD-007) |
> | FS-nn | solution failure scenario |
> | AD-n | Task 04 architecture decision reference (SAD-001, SAD-002) |
> | EG-n | Task 04 information-gap reference (SAD-001, SAD-002) |
>
> **QR-nn** labels are document-local: they number this document's quality-review issues and are not repository-wide IDs.
>
> Every other identifier (BC, PRC, SOL, INF, REL, XC, DR, CTL, AIB, CON, DEC, OQ, DEP, ASM, TDEC, TOQ, RSK, KPI, VS, STK, AI) is an existing baseline ID. **N-nn** refers to a Part 7 review finding recorded in GOV-001 HRD-015.

## Status codes

| Code | Meaning |
|---|---|
| **C** | Confirmed: a recorded human decision or a binding constraint |
| **W** | Working baseline: accepted for progression, but proposed content |
| **A** | Assumption |
| **G** | Information gap |
| **D** | Decision requiring approval |

**Additional label used in this blueprint:**
- **P (Proposed interpretation):** an architecture interpretation made by this blueprint. It is traceable to the cited baseline items, but it is *not* itself baseline content.

**Rule:** P items are never promoted to W or C.

---

## 1. Executive Summary

**What the blueprint proposes.** A technology-neutral logical solution architecture for AI-native customer onboarding. Its parts are:
- **Building blocks:** 15 logical building blocks (LBB-01 to LBB-15), which realise all 19 solution capabilities SOL-01 to SOL-19 (ARC-007, **W**).
- **Proposed addition:** one cross-cutting responsibility, LBB-16 *AI Execution Boundary*. It has no SOL anchor, so it is flagged for review.
- **Organisation:** the blocks are grouped into nine logical layers. Only four of those layers are distinct responsibilities; the rest are presentational groupings (§6).

**How it fits the enterprise.** The solution sits between the applicant and channel environment and the bank's existing enterprise capabilities (XC-01 to XC-09), which are **modelled, not verified**. It:
- coordinates verification and screening;
- prepares evidence;
- enforces rule precedence and approval authority;
- routes work to accountable people;
- requests account and customer-master establishment only through a deterministic workflow;
- records every human decision and AI contribution.

**What it does not do:**
- it does not replace core banking, CRM or identity verification providers (**C**: CON-002, CON-005);
- screening is coordinated, not replaced (**A**: ASM-006);
- AI has no decision, disposition, activation or write authority (**C**: AIB-001, AIB-002, AIB-003, AIB-005).

**Separation of concerns (P), drawn from AIB-001 to AIB-010 and BIZ-007.** AI-assisted functions (AI-001 to AI-009, all **pending confirmation**, **D**: DEC-007) produce **advisory outputs only**. These flow into:
- deterministic rule evaluation, which prevails over AI output (AIB-006); and
- human review, which owns every consequential decision.

All AI processing passes through an isolation and least-privilege boundary (AIB-005, AIB-008). Every contribution is recorded (AIB-007), and every AI function has a manual fallback that keeps controls in place (AIB-009).

**What prevents finalisation:**

| Category | Items |
|---|---|
| Decisions (D) | DEC-005 (approval matrix; Task 3 pre-empted it, N-01), OQ-104 (referral destinations, N-02), DEC-007, DEC-011, DEC-008, DEC-012, DEC-102 to DEC-104 |
| Information gaps (G) | Unknown enterprise estate and interfaces (OQ-016, DEP-003, DEP-004); no NFR values (OQ-008, OQ-009); no retention periods (OQ-011); no regulatory obligations (OQ-002, OQ-017) |

The blueprint is therefore **option-preserving**: 14 variation points (VP-01 to VP-14) hold these decisions open (§16).

---

## 2. Architecture Scope, Inputs and Governance Status

### 2.1 Governance checks performed (read-only)

| Check | Result |
|---|---|
| Project instructions | CLAUDE.md read. §4: business-first; no technical implementation before human approval. §5: layer separation per ARC-007; no new ID prefixes without §8. §7: no invented obligations. §8 and §10: no commits without explicit request. |
| Current authorisation | **AUTH-029** (GOV-001, 2026-11-19) authorises *preparation and commencement of Task 04 learning activities*. It prohibits selecting platforms, vendors, frameworks, databases, LLMs or components, and creating Task 04 deliverables until further human direction. |
| Permitted scope | At analysis time (2026-11-24): analysis in the response or scratchpad only. On 2026-11-25 AUTH-030 authorised this document as a DRAFT repository artefact. |
| Repository state | At analysis time: `main` at `15f36fc`, clean. The analysis itself changed nothing; this file was created under AUTH-030. |
| Task 3 status | Closed for course progression (HRD-016). Not formally complete. Limitations are carried forward, including C/K/Q/D/G findings, TASM, TDEC, TOQ and TRSK items, and N-01 to N-26. |

### 2.2 Inputs used

| Input | Status |
|---|---|
| BIZ-001 to BIZ-008 (HRD-001) | **W**. Accepted working baseline, *not* formal business-case approval. |
| ARC-001 to ARC-008 (HRD-011) | **W**. Accepted working baseline with documented limitations. |
| OPS-001 to OPS-009 (HRD-013, HRD-014, HRD-016) | **W**. Accepted for course progression; all DRAFT. |
| Task 4.1 Architecture Requirements Assessment | Working analysis. **Not approved.** |
| Task 4.2 Enterprise Architecture View | Working analysis. **Not approved.** |

### 2.3 Conflicts with this task's prompt (reported, not resolved)

| # | Prompt statement | Repository position | Treatment |
|---|---|---|---|
| 1 | Task 2 is titled "Enterprise and Solution Architecture" | CLAUDE.md §3: Task 2 is "Business Architecture and Capability Modelling"; Task 4 is "Enterprise and Solution Architecture" | CLAUDE.md titles used |
| 2 | Inputs are called "approved outputs" and "authoritative" | Task 1 to 3 are *working baselines*, not approved (README §3; HRD-001, HRD-011, HRD-016) | Treated as **W** |
| 3 | "Task 4.3" and "Task 4.4" | No Task 4 sub-steps are defined in the repository; CLAUDE.md §3 lists Task 4 as a single task | Sub-step names used as session labels only; Task 4.4 not defined (§20) |

---

## 3. Architecture Principles and Binding Constraints

### 3.1 Binding constraints (C)

| ID | Constraint (abridged) |
|---|---|
| AIB-001 | AI may recommend, summarise, extract, classify and draft. It may not approve, decline or make any final onboarding decision. |
| AIB-002 | Account creation and activation happen only through a deterministic, authorised workflow, after every required check and approval. |
| AIB-003 | Screening alert disposition and financial-crime escalation are decided by authorised humans. AI assistance is limited to evidence preparation. |
| AIB-004 | Model confidence routes work only. It is never proof of correctness or the sole basis for acceptance. |
| AIB-005 | AI has least-privilege, scoped, audited access and no direct writes to systems of record. |
| AIB-006 | Rules and policy take precedence over AI output. On conflict, the rule prevails and the case is routed. |
| AIB-007 | Every AI contribution is recorded: model or version, inputs reference, output, timestamp, and the human action taken. |
| AIB-008 | Customer-supplied content is untrusted data, never instructions. |
| AIB-009 | When AI is unavailable or degraded, processing falls back to manual handling. Controls are never skipped. |
| AIB-010 | Customer communications use approved templates. Generated text is limited to approved slots and validated before sending. |
| CON-001 | Generic Sri Lankan licensed institution regulated by CBSL. No bank is selected, and the licence category is unresolved (OQ-017). |
| CON-002, CON-005 | Core banking, CRM and identity verification providers are not replaced. |
| CON-003, CON-004, CON-008 | Rules are not bypassed; AI access is least-privilege; confidence is used only for routing. |
| CON-009 | Follow bank data protection, security and retention policy. The policy content is **G**. |
| SCP-OUT-001 to SCP-OUT-013 | Scope exclusions. Examples: credit decisioning, non-individual customers, ongoing CDD and monitoring, fraud investigation, unrestricted AI-agent access. |
| AUTH-029 | No technology or vendor selection. No Task 4 deliverables in the repository. |

### 3.2 Blueprint design principles (P)

Each principle is derived from the cited baseline items.

| # | Principle | Derived from |
|---|---|---|
| DP-1 | Coordinate, do not replace, enterprise systems of record and providers | CON-002, CON-005, ASM-006 |
| DP-2 | AI outputs are advisory artefacts consumed by rules or humans, never by systems of record | AIB-001, AIB-005, AIB-006 |
| DP-3 | Workflow progression is gated deterministically on recorded checks and human decisions | AIB-002, CTL-012, CTL-015 |
| DP-4 | Every consequential step leaves an audit record | AIB-007, REQ-035, REQ-036, KPI-021 |
| DP-5 | Unavailability pauses; it never bypasses | AIB-009, CTL-006, CTL-025, BR-034 |
| DP-6 | Unresolved decisions become variation points, not hard-coded choices | CLAUDE.md §8, HRD-016 |
| DP-7 | Shared enterprise services are placement options, not assumptions | Task 4.2 §3; DEC-008, DEC-103, DEC-104 |

The DP-n labels are local to this analysis.

---

## 4. Overall Logical Solution Architecture

**Shape of the solution (P).** There are three zones.

| Zone | Contents | Status |
|---|---|---|
| **Applicant and channel boundary** | STK-003 applicant; STK-004 assisted-channel staff. Channels are undecided. | **D**: DEC-004 |
| **Onboarding solution boundary** | LBB-01 to LBB-16, organised by layer (§6) | **W**/**P** |
| **Enterprise capability boundary** | XC-01 to XC-09. Existence is assumed; implementation and interfaces are unknown. | **A**/**G** |

**How the zones connect (P):**
- The applicant interacts only with the Experience layer (LBB-01, LBB-10).
- Operational users interact with the Human Review and Decision layer (LBB-06, LBB-07, LBB-08).
- Governance roles interact with LBB-14, LBB-15, LBB-12 and LBB-04 (rule governance).
- All enterprise interaction goes through LBB-05 (verification and screening), LBB-09 (establishment), LBB-08 (escalation and authority), and LBB-12 or LBB-14 (retention and AI governance).

**Cross-cutting concerns (P).** Security and governance apply across the whole solution boundary. They are enforced at the points mapped in §11 and §15. LBB-16 wraps every AI-assisted function.

See Diagram 1 (§13.1).

---

## 5. Logical Building Block Catalogue

**What a building block is.** Each block is an **architecture abstraction**. It does not imply:
- a separate application, service, microservice, container, agent or database;
- that the solution builds it rather than using an existing enterprise service (VP-03, DEC-008).

**How SOLs were grouped (P).** SOLs were grouped where they share:
- the same processing nature (deterministic, AI-advisory or human-decision); and
- the same primary information.

Traceability to each SOL is preserved.

### LBB-01 Applicant Interaction and Capture

| Attribute | Description |
|---|---|
| Purpose | Single applicant-facing capture boundary for application, consent, guidance and documents |
| Responsibilities | Save and resume (REQ-001); present disclosures and record consent before proceeding (REQ-003); completeness feedback (REQ-004); contextual guidance (AI-008, advisory); document intake with quality feedback that never declines (AI-002, REQ-005); flag documents accepted after an applicant override (CTL-004) |
| Related SOL | SOL-01, SOL-03, SOL-04, SOL-05 |
| Business capabilities | BC-01.01, BC-01.03, BC-01.04, BC-01.05, BC-02.01 |
| Processes | PRC-01, PRC-02 |
| Information | INF-01 (created), INF-02 (captured), INF-03 (created), INF-04 (created) |
| Interactions | LBB-04 (eligibility and completeness); LBB-16 (guidance and quality AI); LBB-11 (state); LBB-02 (documents); XC-07 via REL-077 (consent) |
| Controls | CTL-004, CTL-019, CTL-021; AIB-008, AIB-010 (guidance text) |
| Grouping rationale | All four SOLs sit at the applicant boundary. Untrusted input enters here (AIB-008), so it is the first isolation point. |
| Status | **W** (SOL, REQ); grouping **P** |
| Open decisions | DEC-004 (channels); DEC-102 (BC-01.04 scope); DEC-007 (AI-002, AI-008); ASM-105; ASM-013 (e-consent and e-documents legally acceptable); TOQ-011 (consent withdrawal); TOQ-012 (ordering of consent and pre-qualification) |

### LBB-02 Document Interpretation (AI-advisory)

| Attribute | Description |
|---|---|
| Purpose | Classify documents and extract values with source linkage |
| Responsibilities | Classification and extraction (AI-001) producing advisory values with source references (REQ-007); confidence passed to routing only (AIB-004, REQ-009) |
| Related SOL | SOL-06 |
| Business capabilities | BC-02.02 |
| Processes | PRC-03 |
| Information | Consumes INF-04; produces INF-05 (advisory until verified) |
| Interactions | LBB-16 (execution boundary); LBB-04 (validation rules); LBB-07 (low-confidence routing, BR-005); LBB-06 (human verification of critical fields, DR-06) |
| Controls | CTL-001, CTL-002, CTL-019, CTL-020, CTL-021; AIB-004, AIB-006, AIB-007, AIB-008 |
| Status | **W** (SOL); AI-001 **pending confirmation** (**D**: DEC-007) |
| Open decisions | DEC-007; DEC-008 (build, buy or reuse); DEC-011 (processing location); DR-06 critical-field standard to be defined; DR-06 audit path missing (TDEC-008) |

### LBB-03 Information Matching and Discrepancy Explanation (AI-assisted, rules-primary)

| Attribute | Description |
|---|---|
| Purpose | Compare information across sources and explain discrepancies |
| Responsibilities | Deterministic matching first, with AI fuzzy-matching assistance (AI-003); discrepancy explanation for reviewers; material discrepancies routed to a human decision (REQ-010, DR-07) |
| Related SOL | SOL-08 |
| Business capabilities | BC-02.03 |
| Processes | PRC-04 |
| Information | Consumes INF-02, INF-05, INF-07; contributes to INF-06 |
| Interactions | LBB-04 (tolerance rules, primary); LBB-16; LBB-06 (DR-07 review) |
| Controls | CTL-003, CTL-019, CTL-020; AIB-006 |
| Status | **W**; AI-003 pending (**D**: DEC-007) |
| Open decisions | Policy tolerances (DEP-001); DR-07 audit path missing (TDEC-008) |

### LBB-04 Rules and Policy Evaluation (deterministic)

| Attribute | Description |
|---|---|
| Purpose | Single point for deterministic evaluation of onboarding policy rules, with versioning |
| Responsibilities | Eligibility and completeness (SOL-02); validation tolerances; due-diligence requirement determination input; risk rating by the approved methodology; exception detection; eligibility at decision; rule precedence over AI output (AIB-006); use only approved, versioned rules (CTL-016) |
| Related SOL | SOL-02, SOL-07 |
| Business capabilities | BC-01.02, BC-01.03, BC-02.03, BC-03.02, BC-04.01, BC-05.01, BC-06.01, BC-10.01 |
| Processes | PRC-01, PRC-02, PRC-04, PRC-06, PRC-08, PRC-09, PRC-10, PRC-15 |
| Information | Uses INF-17 (rule set) and INF-22 (approval matrix, read for routing); produces INF-06, INF-11, INF-12 (detection), and the INF-08 requirements part |
| Interactions | Called by LBB-01, LBB-02, LBB-03, LBB-06, LBB-07, LBB-08, LBB-11; governed through PRC-15 / DR-10 |
| Controls | CTL-016, CTL-020; AIB-006 |
| Status | **W**; rule content **G** (DEP-001, ASM-007) |
| Open decisions | VP-04 placement (onboarding-owned or enterprise rules function, DEC-103); DEC-010 (methodology governance); N-16 (methodology version recording); DR-10 audit path missing (TDEC-008); termination of the BC-04.01 ↔ BC-03.02 loop (ARC-005 dependency risk) |

### LBB-05 Verification and Screening Coordination

| Attribute | Description |
|---|---|
| Purpose | Coordinate requests to identity verification and screening, and track provider service |
| Responsibilities | Issue verification and screening requests and receive results; route failed, inconclusive or referred identity results to human review (CTL-005); pause on provider unavailability (CTL-006, BR-034); provider service monitoring (CTL-030) |
| Related SOL | SOL-09 |
| Business capabilities | BC-03.01, BC-03.03, BC-10.05 |
| Processes | PRC-05, PRC-07, PRC-19 |
| Information | Produces INF-07 and INF-09 (from external results) |
| Interactions | XC-03 (REL-011, REL-074); XC-04 (REL-014, REL-075); LBB-11 (hold and resume); LBB-06 (review) |
| Controls | CTL-005, CTL-006, CTL-030 |
| Status | **W** / **A** (ASM-005, ASM-006) |
| Open decisions | OQ-007, DEP-004 (providers); screening trigger (Q-03); re-verification on change (TOQ-004); retry and alternative-method rules (TOQ-006); in-flight handling during outage (TOQ-003); DEC-102 (BC-10.05 scope) |

### LBB-06 Evidence and Case Assembly (human review support)

| Attribute | Description |
|---|---|
| Purpose | Assemble evidence and a reviewer case view, and host human review for evidence-centred decision rights |
| Responsibilities | Evidence management (BC-02.04); screening alert review workspace, where the human disposition DR-03 is taken (AIB-003); risk explanation (AI-005); alert evidence preparation (AI-004); case summaries (AI-007) with direct access to sources (REQ-045); summaries never substitute for evidence (CTL-022); hosts the DR-06, DR-07 and DR-09 human determinations |
| Related SOL | SOL-10 |
| Business capabilities | BC-02.04, BC-03.04, BC-04.02, BC-05.04 |
| Processes | PRC-06, PRC-07, PRC-08, PRC-09, PRC-10 |
| Information | Consumes INF-04 to INF-09 and INF-11; produces INF-10 (disposition record) and the INF-08 DD file |
| Interactions | LBB-16 (AI-004, AI-005, AI-007); LBB-08 (decision handover); LBB-12 (records); XC-09 via REL-078 (evidence retention) |
| Controls | CTL-002, CTL-003, CTL-007, CTL-008, CTL-019, CTL-022, CTL-023; AIB-003, AIB-007 |
| Status | **W**; AI-004 **D** (DEC-006 *and* DEC-007); AI-005, AI-007 **D** (DEC-007) |
| Open decisions | DEC-006 (AI in alert review); OQ-011 (retention); RSK-002 (nominal oversight) |

### LBB-07 Work and Exception Management

| Attribute | Description |
|---|---|
| Purpose | Queue, route, allocate and track work and exceptions |
| Responsibilities | Exceptions recorded and categorised (REQ-020); triage recommendation (AI-006, advisory); supervisor re-routing (REQ-022); human-only resolution (REQ-021, DR-08); ageing against service levels (REQ-025, CTL-029); return to a routing point (REQ-024) |
| Related SOL | SOL-11 |
| Business capabilities | BC-05.01, BC-05.02, BC-05.03, BC-05.05 |
| Processes | PRC-09, PRC-13 |
| Information | INF-12 (manages; detection by LBB-04) |
| Interactions | LBB-04 (detection); LBB-16 (AI-006); LBB-06; LBB-10 (information requests); LBB-11 |
| Controls | CTL-011, CTL-029; AIB-004 |
| Status | **W** |
| Open decisions | OQ-009, TDEC-002 (categories and service levels); OQ-104 (referral destinations); VS-05 routing criteria (TOQ-001); exception routes into PRC-09 (Q-02); E14 resolver inconsistency (N-07) |

### LBB-08 Decision and Approval Management (human decisions)

| Attribute | Description |
|---|---|
| Purpose | Capture accountable human decisions and enforce approval authority |
| Responsibilities | Onboarding decision approve, decline or refer (DR-01); escalation to financial crime (DR-04) with hold (BR-013); risk override with rationale (DR-05); authority enforcement from the governed approval matrix (DR-13, CTL-014); decision only when the application is ready (CTL-012) |
| Related SOL | SOL-12 |
| Business capabilities | BC-03.05, BC-04.03, BC-06.02, BC-06.03 |
| Processes | PRC-07, PRC-08, PRC-10 |
| Information | Produces INF-13; uses INF-22; produces escalation content from INF-10 |
| Interactions | LBB-06 (case); LBB-04 (eligibility); LBB-11 (gating); XC-08 via REL-079; XC-05 via REL-017 |
| Controls | CTL-009, CTL-010, CTL-012, CTL-013, CTL-014, CTL-023; AIB-001, AIB-003 |
| Status | **W**; authorities PROPOSED (**D**: DEC-101) |
| Open decisions | **DEC-005** (matrix and any rules-only path; VP-01); **OQ-104** (refer destinations; VP-02); DEC-101 |

### LBB-09 Account Establishment Control (deterministic)

| Attribute | Description |
|---|---|
| Purpose | Issue controlled establishment requests to systems of record, only after release |
| Responsibilities | Verify that every check and approval is complete; execute the DR-02 standing-authorisation release rules; request customer-master and account creation and activation; record the outcome (INF-14) |
| Related SOL | SOL-13 |
| Business capabilities | BC-07.01, BC-07.02 |
| Processes | PRC-11 |
| Information | Sends INF-02; produces INF-14 |
| Interactions | LBB-11 (release gate); XC-02 (REL-038); XC-01 (REL-037); LBB-12 |
| Controls | CTL-015, CTL-032; AIB-002, AIB-005 |
| Status | **C** for the constraint (AIB-002); **A** for the interfaces (ASM-003, ASM-004); **G** (DEP-003) |
| Open decisions | **DEC-012** (conditional activation; VP-06); RSK-008; partial-failure handling (§12, FS-03) |

### LBB-10 Customer Communication and Information Requests

| Attribute | Description |
|---|---|
| Purpose | Send template-governed notifications and information requests |
| Responsibilities | Approved templates only (CTL-017, DR-11); generated content only in approved slots, validated before sending (CTL-018, AIB-010; AI-008); information requests with responses recorded (REQ-023) |
| Related SOL | SOL-14 |
| Business capabilities | BC-08.02, BC-08.03 |
| Processes | PRC-12, PRC-09 |
| Information | Produces INF-15 |
| Interactions | LBB-16 (AI-008); LBB-11 (status triggers); LBB-07 |
| Controls | CTL-017, CTL-018, CTL-019; AIB-010 |
| Status | **W** |
| Open decisions | DEP-008, OQ-014 (channels and templates: **G**, not modelled in ARC-005); TOQ-016 (pre-send checks); DR-11 audit path missing (TDEC-008); AI-008 controls not carried into BR-024 (N-21) |

### LBB-11 Onboarding Orchestration and State Management (deterministic)

| Attribute | Description |
|---|---|
| Purpose | Coordinate the value stream, maintain application state and status, and enforce progression gates |
| Responsibilities | Journey orchestration (BC-09.01); application information state (BC-02.05, INF-01); status tracking (BC-08.01, INF-19); deterministic gates (DP-3); hold and resume on provider, escalation or AI fallback; withdrawn and lapsed end states (REQ-034) |
| Related SOL | SOL-15 |
| Business capabilities | BC-02.05, BC-08.01, BC-09.01 |
| Processes | PRC-13, PRC-12 |
| Information | Masters INF-01 and INF-19 (provisionally, **W**) |
| Interactions | All workflow-participating LBBs |
| Controls | CTL-012, CTL-025; AIB-009 |
| Status | **W** |
| Open decisions | TOQ-007 (lapse period and notification); OQ-104; DEC-004 |

### LBB-12 Decision and AI Contribution Audit

| Attribute | Description |
|---|---|
| Purpose | Record and retrieve decision and AI contribution records |
| Responsibilities | Record every AI contribution (AIB-007, INF-16); record human decisions (REQ-036); retrieval for assurance (CTL-028); detect gaps (CTL-033) |
| Related SOL | SOL-16 |
| Business capabilities | BC-10.02 |
| Processes | PRC-18 |
| Information | Masters INF-16; receives INF-13, INF-10, INF-11 overrides and INF-14 (ARC-005 REL-064 to REL-072) |
| Interactions | All LBBs that decide or use AI; retention via XC-09 (**G**) |
| Controls | CTL-019, CTL-028, CTL-033 |
| Status | **W** for modelled paths; **G** for DR-06, DR-07, DR-10 and DR-11 |
| Open decisions | **TDEC-008** (VP-11); OQ-011; N-16 |

### LBB-13 Operational Analytics and Forecasting

| Attribute | Description |
|---|---|
| Purpose | Operational performance reporting, capacity and demand insight, KPI measurement |
| Responsibilities | Reporting (REQ-044); bottleneck insight and forecasting (AI-009, conventional analytics first); override-rate signals (CTL-026, shared with LBB-14) |
| Related SOL | SOL-17 |
| Business capabilities | BC-09.02, BC-09.03, BC-09.04 |
| Processes | PRC-14 |
| Information | Masters INF-18; consumes INF-19, INF-12, INF-16 |
| Interactions | LBB-11, LBB-07, LBB-12, LBB-14 |
| Controls | CTL-026 |
| Status | **W** |
| Open decisions | VP-09 (placement in the enterprise MI estate, STK-018); DEP-002; DEC-009 |

### LBB-14 AI Oversight and Fallback Control

| Attribute | Description |
|---|---|
| Purpose | Monitor AI performance, suspend AI contributions and invoke manual fallback |
| Responsibilities | Degradation detection (CTL-024); suspension through human decision DR-12; fallback invocation (AIB-009, CTL-025); override-rate signals (CTL-026); fairness monitoring (CTL-031, proposed mitigation); reporting to enterprise AI governance (REL-076) |
| Related SOL | SOL-18 |
| Business capabilities | BC-10.03 |
| Processes | PRC-16 |
| Information | Masters INF-21; consumes INF-16 |
| Interactions | LBB-16 (suspend switch); LBB-11 (fallback routing); XC-06 via REL-076 |
| Controls | CTL-024, CTL-025, CTL-026, CTL-031 |
| Status | **W**; **D** (DEC-102 scope; DEC-104 ownership); **G** (OQ-006; thresholds DEC-007) |
| Open decisions | VP-05; TOQ-008 (reinstatement authority) |

### LBB-15 Quality Assurance

| Attribute | Description |
|---|---|
| Purpose | QA sampling and findings management |
| Responsibilities | Outcome sampling and findings (REQ-042, CTL-027); remediation feedback to rules (PRC-15) |
| Related SOL | SOL-19 |
| Business capabilities | BC-10.04 |
| Processes | PRC-17 |
| Information | Masters INF-20; consumes INF-13, INF-16 |
| Interactions | LBB-12, LBB-04 |
| Controls | CTL-027 |
| Status | **W**; **D** (DEC-102) |
| Open decisions | TOQ-009 (remediation ownership) |

### LBB-16 AI Execution Boundary (proposed addition requiring review)

| Attribute | Description |
|---|---|
| Purpose | Single logical boundary through which all AI-assisted functions execute |
| Responsibilities | Treat input as untrusted (AIB-008, CTL-021); scoped, least-privilege access with no write path to systems of record (AIB-005, CTL-032); emit advisory outputs only, to the requesting LBB; record every invocation to LBB-12 (AIB-007, CTL-019); honour suspension from LBB-14 (DR-12) |
| Related SOL | **None.** No SOL in ARC-007 corresponds. |
| Basis | AIB-005, AIB-007, AIB-008, AIB-009; CTL-019, CTL-021, CTL-032; RSK-007, RSK-016 |
| Status | **P**: a proposed logical enforcement responsibility. It is **not** a new business capability, and it would need review before adoption. |
| Open decisions | Whether it is a separate responsibility or a property of each AI-assisted LBB (VP-14); DEC-011 (where AI runs); DEC-007 |

**Coverage check.** All 19 SOLs appear exactly once as a primary anchor:

| SOL | LBB |
|---|---|
| SOL-01, SOL-03, SOL-04, SOL-05 | LBB-01 |
| SOL-06 | LBB-02 |
| SOL-08 | LBB-03 |
| SOL-02, SOL-07 | LBB-04 |
| SOL-09 | LBB-05 |
| SOL-10 | LBB-06 |
| SOL-11 | LBB-07 |
| SOL-12 | LBB-08 |
| SOL-13 | LBB-09 |
| SOL-14 | LBB-10 |
| SOL-15 | LBB-11 |
| SOL-16 | LBB-12 |
| SOL-17 | LBB-13 |
| SOL-18 | LBB-14 |
| SOL-19 | LBB-15 |

---

## 6. Logical Architecture Layer View

| Layer (local) | Purpose | LBBs (SOL) | Distinct responsibility or grouping? | Key information | Main interactions | Controls |
|---|---|---|---|---|---|---|
| LY-1 Experience and Interaction | Applicant and assisted-channel boundary; untrusted input entry | LBB-01 (SOL-01, 03, 04, 05); LBB-10 (SOL-14) | **Distinct:** the trust boundary where AIB-008 starts | INF-01 to INF-04, INF-15 | LY-5, LY-4, LY-2 | CTL-004, CTL-017, CTL-018, CTL-021 |
| LY-2 Intake and Information Processing | Turn submissions into validated information | LBB-02 (SOL-06), LBB-03 (SOL-08) | Grouping | INF-04 to INF-07 | LY-3, LY-4, LY-6 | CTL-001 to CTL-003 |
| LY-3 Business Rules and Policy Evaluation | Deterministic evaluation; precedence over AI | LBB-04 (SOL-02, SOL-07) | **Distinct:** AIB-006 needs a single precedence point | INF-17, INF-22, INF-06, INF-11 | Every layer | CTL-016, CTL-020 |
| LY-4 AI-Assisted Intelligence | Advisory AI functions AI-001 to AI-009 | Distributed: AI functions sit *inside* LBB-01, 02, 03, 06, 07, 10, 13 and execute through LBB-16 | **Grouping only.** AI is a property of several blocks, not a separate decision layer. LBB-16 is the distinct part. | INF-16 | Advisory outputs to LY-2, LY-3, LY-6 | CTL-019, CTL-021, CTL-022, CTL-023, CTL-032 |
| LY-5 Workflow and Business Orchestration | Progression, state, gating, work routing | LBB-11 (SOL-15), LBB-07 (SOL-11) | **Distinct:** DP-3 gating | INF-01, INF-12, INF-19 | All | CTL-012, CTL-025, CTL-029 |
| LY-6 Human Review and Decision Management | Accountable human decisions | LBB-06 (SOL-10), LBB-08 (SOL-12) | **Distinct:** AIB-001, AIB-003 | INF-08, INF-10, INF-13, INF-22 | LY-5, LY-3, LY-9 | CTL-007 to CTL-014, CTL-023 |
| LY-7 Information and Evidence Management | Evidence and application information | LBB-06 (evidence part), LBB-11 (INF-01) | Grouping. Evidence is managed in LBB-06 per ARC-007 (BC-02.04 → SOL-10). | INF-01, INF-04, INF-08 | LY-6, LY-9 | CTL-022, CTL-028 |
| LY-8 Enterprise Integration and Coordination | Coordinated exchange with XC-01 to XC-09 | LBB-05 (SOL-09), LBB-09 (SOL-13), plus integration points of LBB-01, 06, 08, 12, 14 | Grouping. No integration component is proposed (VP-13). | INF-02, INF-03, INF-07, INF-09, INF-10, INF-14, INF-21, INF-22 | External | CTL-005, CTL-006, CTL-015, CTL-030, CTL-032 |
| LY-9 Audit, Monitoring and Governance | Records, monitoring, QA, AI oversight, analytics | LBB-12 (SOL-16), LBB-13 (SOL-17), LBB-14 (SOL-18), LBB-15 (SOL-19) | Grouping of four distinct LBBs | INF-16, INF-18, INF-20, INF-21 | All | CTL-019, CTL-024 to CTL-028, CTL-031, CTL-033 |

**Notes on the layer view (P):**
- The layers are **logical groupings, not deployment tiers**.
- LY-4 is deliberately *not* a peer decision layer. Giving AI its own layer between intake and decisioning could be read as an AI decision stage, which AIB-001 forbids.

---

## 7. Business Workflow and Orchestration Architecture

### 7.1 Value stream coordination (W stages, P orchestration)

| Stage (ARC-003) | Orchestrated by LBB-11 | Deterministic | AI-advisory (pending, DEC-007) | Human | External | Exit gate (P, from ARC-003 exit criteria) |
|---|---|---|---|---|---|---|
| VS-01 Initiate | Create INF-01; status | LBB-04 pre-qualification (BR, REQ-002) | AI-008 guidance | — | XC-07 consent (REL-077) | Consent recorded; pre-qualification passed. The order of these is **G** (TOQ-012). |
| VS-02 Capture | Save and resume | Completeness (REQ-004) | AI-002 quality; AI-008 guidance | Review of flagged documents (H10, REQ-006). Its placement is **contested** (C-04; N-11). | — | Submission |
| VS-03 Interpret and validate | Route to LBB-02, LBB-03 | Validation (LBB-04) | AI-001, AI-003 | DR-06 critical fields; DR-07 discrepancies | — | Values verified |
| VS-04 Verify and assess | Hold on provider pause | DD requirements; risk rating (LBB-04) | AI-004, AI-005, AI-007 | DR-03 disposition; DR-04 escalation; DR-05 override; DR-09 DD determination | XC-03 (REL-011), XC-04 (REL-014), XC-05 (REL-017) | No unresolved escalation (BR-013); checks complete |
| VS-05 Resolve exceptions | LBB-07 queues | Detection (LBB-04) | AI-006 triage; AI-007 | DR-08 | — | Return to a routing point (HRD-006). The routing criteria are **G** (TOQ-001). |
| VS-06 Decide | Gate: ready for decision (CTL-012) | Eligibility (LBB-04); authority (CTL-014) | AI-007 summary | DR-01 approve / decline / refer | XC-08 authority (REL-079) | Decision recorded at the required authority |
| VS-07 Establish and activate | Release gate (DR-02) | LBB-09 deterministic requests | **None** (AIB-002) | — | XC-02 (REL-038), XC-01 (REL-037) | Account active only via the workflow (CTL-015) |
| VS-08 Confirm and inform | Trigger LBB-10 | Templates (CTL-017) | AI-008 within slots | — | Channels **G** (DEP-008) | Outcome communicated |

**Alternative outcomes (W, ARC-003):**
- **Declined:** recorded at VS-06 and communicated at VS-08.
- **Withdrawn or lapsed before decision:** LBB-11 end state (REQ-034). The lapse period and notification are **G** (TOQ-007).
- **Referral:** OQ-104 is OPEN; see VP-02.

**Mismatch with Task 3 (QR-07):** OPS-003 E15 covers stages only up to VS-05, whereas ARC-003 says the alternative end state applies "before a decision is recorded at VS-06" (N-17).

### 7.2 State, routing, exceptions and authority (P)

- **State.** LBB-11 holds the application state (INF-01) and status (INF-19). Every LBB reports outcomes to it, and only LBB-11 advances the stage. The state model is **not defined** (**G**). It should come from ARC-003 entry and exit criteria in a later step.
- **Routing.** Work items go to LBB-07 queues. AI-006 triage is advisory (AIB-004), and supervisors can re-route (REQ-022). Reviewer destinations follow DR authorities, which are **PROPOSED** (DEC-101).
- **Exceptions.** LBB-04 detects them (BC-05.01). LBB-07 manages them, a human resolves them (DR-08), and the case returns to a routing point. **G:** routes from identity verification, DD, risk, providers and activation into PRC-09 (Q-02).
- **Approvals.** LBB-08 enforces authority from INF-22. The matrix content is **D** (DEC-005). The blueprint provides an *authority-resolution point* (VP-01) and does not presume that every outcome is human-decided or that a rules-only path exists (avoiding N-01).
- **Integration effects.** Provider unavailability holds the application at VS-04 (CTL-006). An unresolved escalation holds it before VS-06 (BR-013).
- **Establishment prevention.** LBB-09 accepts a request only from LBB-11's release gate. That gate requires a recorded DR-01 approval plus the complete check set (CTL-015, AIB-002). LBB-16 has no path to LBB-09 or to XC-01 and XC-02 (AIB-005).

### 7.3 Unresolved decisions held open

| Decision | Treatment |
|---|---|
| DEC-005 | VP-01 |
| OQ-104 | VP-02 |
| DEC-012 | VP-06 |
| DEC-004 | VP-07 |

No branch, authority or destination is invented for any of them.

---

## 8. Deterministic Rules and AI-Assisted Architecture

### 8.1 Deterministic responsibilities (W baseline; P placement)

| Responsibility | LBB | Basis |
|---|---|---|
| Eligibility and completeness | LBB-04 | SOL-02; BC-01.02, BC-06.01 |
| Business rule evaluation | LBB-04 | SOL-07; ARC-002 RULES_DRIVEN posture |
| Policy precedence | LBB-04 | AIB-006, CTL-020 |
| Risk rating and validation controls | LBB-04 | BC-04.01, BC-02.03; REQ-017 |
| Approval authority enforcement | LBB-08 | CTL-014; DR-13 |
| Workflow progression | LBB-11 | BC-09.01; CTL-012 |
| Account establishment control | LBB-09 | AIB-002; CTL-015 |
| Audit recording | LBB-12 | AIB-007; BC-10.02 |
| Status management | LBB-11 | BC-08.01 |

### 8.2 AI-assisted responsibilities

All AI opportunities are **PENDING_EXTERNAL_CONFIRMATION** (BIZ-007) and gated by **D**: DEC-007. Every one executes through LBB-16, is recorded to LBB-12 (AIB-007), and can be suspended by LBB-14 (DR-12).

| AI | Purpose | Input | Advisory output | Receiving LBB | Human review | Governance controls | Audit information | Fallback |
|---|---|---|---|---|---|---|---|---|
| AI-008 | Applicant guidance; communication drafting | Application context (INF-01), templates | Guidance text; draft slot content | LBB-01; LBB-10 | Template approval (DR-11); messages sampled for review (BIZ-007) | CTL-017, CTL-018; AIB-010 | Model or version, inputs reference, output, timestamp, human action | Template-only content without generated slots |
| AI-002 | Capture-quality and completeness feedback | INF-04 | Quality flags (never a decline, REQ-005) | LBB-01 | Flagged-document review (H10; CTL-004) | CTL-004, CTL-021 | As above | Accept without the AI check; route to manual review |
| AI-001 | Classification and extraction | INF-04 | Candidate INF-05 values with source links and confidence | LBB-02 → LBB-04, LBB-06 | DR-06 critical fields always; low-confidence routing (BR-005) | CTL-001, CTL-002, CTL-020, CTL-021 | As above | Manual keying and verification |
| AI-003 | Cross-source matching assistance | INF-02, INF-05, INF-07 | Match candidates; discrepancy explanation | LBB-03 → LBB-04, LBB-06 | DR-07 for material discrepancies | CTL-003, CTL-020 | As above | Deterministic matching plus manual comparison |
| AI-005 | Risk-factor explanation | INF-11 plus the rule trace | Explanation text | LBB-06 | DR-05 override is human, with rationale | CTL-010, CTL-022 | As above | Rule trace only |
| AI-004 | Screening alert evidence preparation | INF-09 | Evidence pack | LBB-06 | DR-03 disposition always human (AIB-003) | CTL-008, CTL-022, CTL-023 | As above | Manual evidence gathering. **Use subject to DEC-006.** |
| AI-007 | Case summary for reviewers | INF-08, INF-10, INF-11 and others | Summary with citations | LBB-06 → LBB-08 | Decision-maker has direct source access (REQ-045) | CTL-022, CTL-023 | As above | Reviewer works from the sources |
| AI-006 | Exception triage recommendation | INF-12 | Suggested category and route | LBB-07 | Supervisor re-route (REQ-022); human resolution (DR-08) | CTL-011, CTL-029; AIB-004 | As above | Rule-based or manual routing |
| AI-009 | Bottleneck insight and forecasting | INF-18, INF-19 | Insight and forecasts | LBB-13 | Management decides on resourcing | CTL-026 | As above | Conventional reporting |

**Rejected or deferred AI uses (BIZ-007)** are excluded from the architecture:
- AI approval or decline;
- AI-initiated activation;
- autonomous alert disposition;
- ML-computed risk rating (deferred);
- in-house forgery determination (deferred).

No AI function has a path to LBB-08 decisions, LBB-09 requests or any XC write. See Diagram 4.

---

## 9. Information and Data Flow Architecture

**Provenance of the classifications.** The ARC-005 sensitivity hypotheses are shown **unvalidated**. "Producer" and "consumer" are **P** interpretations from the ARC-005 master capability and the ARC-007 SOL mapping. Where the classification is ARC-005 content, it is **W**.

| INF | Concept | Producing responsibility | Consuming responsibilities | External relationship | Controls | Status |
|---|---|---|---|---|---|---|
| INF-01 | Application | LBB-01 (capture); master LBB-11 | All workflow LBBs | — | CTL-012 | **W** |
| INF-02 | Customer Profile Information | LBB-01 | LBB-03, LBB-09 | → XC-02 (REL-038) | CTL-015 | **W**/**A** |
| INF-03 | Consent and Disclosure Record | LBB-01 | LBB-11 | → XC-07 (REL-077) | **No CTL** (consent has no control or audit path: N-16, BR-002) | **W**/**G** |
| INF-04 | Submitted Document | LBB-01 | LBB-02, LBB-06 | XC-09 retention (REL-078 via BC-02.04) | CTL-004, CTL-021 | **W** |
| INF-05 | Extracted Document Data | LBB-02 (advisory) | LBB-03, LBB-04, LBB-06 | — | CTL-001, CTL-002 | **W** |
| INF-06 | Validation Result | LBB-04 / LBB-03 | LBB-06, LBB-07, LBB-11 | — | CTL-003 | **W** |
| INF-07 | Identity Verification Result | LBB-05 (from XC-03) | LBB-03, LBB-06, LBB-11 | In from XC-03 (REL-011; PRC-05.S02) | CTL-005 | **W**/**A** |
| INF-08 | Due Diligence File | LBB-04 (requirements) + LBB-06 (assembly) | LBB-08 | — | CTL-007 | **W** |
| INF-09 | Screening Result and Alert | LBB-05 (from XC-04) | LBB-06 | In from XC-04 (REL-014; PRC-07.S02) | CTL-008 | **W**/**A** |
| INF-10 | Alert Disposition Record | LBB-06 (DR-03) | LBB-08, LBB-12 | → XC-05 on escalation (REL-017) | CTL-008, CTL-009 | **W** |
| INF-11 | Customer Risk Rating | LBB-04; override via LBB-08 | LBB-06, LBB-08 | — | CTL-010 | **W**; methodology version recording **G** (N-16) |
| INF-12 | Exception Work Item | LBB-04 (detect) / LBB-07 (manage) | LBB-07, LBB-13 | — | CTL-011, CTL-029 | **W** |
| INF-13 | Onboarding Decision Record | LBB-08 | LBB-09 (via LBB-11), LBB-12, LBB-15 | — | CTL-013, CTL-028 | **W** |
| INF-14 | Account Activation Record | LBB-09 | LBB-12, LBB-11 | Associated with REL-037 by ARC-005; produced on establishment and activation (PRC-11.S03–S04) | CTL-015 | **W**/**A** |
| INF-15 | Customer Information Request | LBB-10 | LBB-07, LBB-11 | Channel **G** (DEP-008) | CTL-017 | **W** |
| INF-16 | AI Contribution Record | LBB-16 → LBB-12 (master) | LBB-14, LBB-15, LBB-13 | — | CTL-019 | **C** (AIB-007) / **W** |
| INF-17 | Onboarding Policy Rule Set | Rule governance (PRC-15, DR-10) | LBB-04 | — | CTL-016 | **W**; content **G** (DEP-001) |
| INF-18 | Operational Performance Measure | LBB-13 | Management | — | — | **W**; baselines **G** (DEP-002) |
| INF-19 | Application Status | LBB-11 | LBB-10, applicant, operations | — | — | **W** |
| INF-20 | Quality Assurance Finding | LBB-15 | LBB-04 (rule change), management | — | CTL-027 | **W**/**D** (DEC-102) |
| INF-21 | AI Performance Assessment | LBB-14 | Governance | → XC-06 (REL-076) | CTL-024, CTL-026 | **W**/**D** |
| INF-22 | Approval Matrix | Governance (DR-13) | LBB-08, LBB-04 | → XC-08 (REL-079, one-way ARC-005 dependency; information direction **G**; a validation exchange is **P**) | CTL-014 | **W**; content **D** (DEC-005) |

**How each information need is met (P):**
- **Source linkage:** INF-05 values keep references to INF-04 locations (REQ-007). Reviewers open the sources directly (REQ-045).
- **Evidence for review:** LBB-06 assembles INF-04 to INF-11 into a case view. AI summaries are additive and never substitute for evidence (CTL-022).
- **Decision and AI records:** LBB-12 receives every INF-16 and every decision record. The modelled paths are REL-064 to REL-072; paths for DR-06, DR-07, DR-10 and DR-11 are **G** (TDEC-008).
- **Analytics and governance:** LBB-13 and LBB-14 consume status, exceptions and AI records.

**Carried forward:**

| Item | Gap or decision |
|---|---|
| OQ-011 | Retention periods |
| DEC-011 | Residency and hosting |
| DEC-010 | Methodology governance |
| DEP-001 | Bank CDD policy, risk methodology and approval matrix |
| DEP-002 | Historical operational data |
| N-16 | Methodology version recording |
| TDEC-008 | Audit paths |
| — | Data owners and stewards (**G**; follows DEC-101) |

Nothing physical (stores, schemas, encryption) is defined.

---

## 10. Enterprise Integration and Coordination Architecture

**Basis of each relationship.** Every relationship below is an ARC-005 `DEPENDS_ON_EXTERNAL` entry (**W**). The external capabilities are modelled, **not verified** (**A**/**G**). No API, endpoint, protocol, format or product is implied.

| REL | Business purpose | Trigger | Information | Sender (LBB) | Receiver | Criticality | Required response behaviour (P from W) | Failure / unavailability | Controls | Unresolved |
|---|---|---|---|---|---|---|---|---|---|---|
| REL-011 | Identity verification | PRC-05 at VS-04 | INF-07 | LBB-05 | XC-03 | HIGH | Result attached to the case; failed, inconclusive or referred results go to human review | Pause; never approved without the check (CTL-006, BR-034) | CTL-005, CTL-006 | OQ-007, DEP-004, TOQ-003, TOQ-006, OQ-104 |
| REL-014 | Screening | PRC-07 at VS-04 | INF-09 | LBB-05 | XC-04 | HIGH | Every potential match is dispositioned by a human (DR-03) | Pause (CTL-006) | CTL-006, CTL-008 | Q-03 (trigger), TOQ-004, ASM-006 |
| REL-017 | Financial-crime escalation | DR-04 human decision | INF-10 | LBB-08 | XC-05 | HIGH | Application held while the escalation is unresolved (BR-013) | Escalation stays pending and the application stays held | CTL-009 | TOQ-005, TOQ-010. Note: OPS-002 cites REL-016 for this route (C-01). |
| REL-038 | Customer master creation | DR-02 release at VS-07 | INF-02 | LBB-09 | XC-02 | HIGH | Deterministic request only | Establishment not completed; account not active | CTL-015, CTL-032; AIB-002, AIB-005 | ASM-004, DEP-003, RSK-008 |
| REL-037 | Account creation and activation | DR-02 release at VS-07 | INF-14 | LBB-09 | XC-01 | HIGH | Deterministic request only; outcome recorded | Same as REL-038; partial failure **G** (FS-03) | CTL-015, CTL-032 | ASM-003, DEP-003, DEC-012 |
| REL-077 | Consent and privacy | VS-01 / VS-02 consent | INF-03 | LBB-01 | XC-07 | HIGH | Consent recorded before proceeding (REQ-003) | **G**: no baseline behaviour | — (no CTL) | ASM-105, TOQ-011, DEC-102 |
| REL-078 | Evidence retention | Evidence and records created | (not named in ARC-005) | LBB-06 (ARC-005 supports LBB-06 only; LBB-12 audit-record retention has no modelled relationship, **G**) | XC-09 | MEDIUM | Retention per policy | **G** | — | OQ-011 |
| REL-079 | Approval authority and access | Decision routing at VS-06 | INF-22 | LBB-08 | XC-08 | MEDIUM | Authority checked against the matrix and identity | Decision cannot be taken without authority (CTL-014); no AI substitute | CTL-014 | DEC-005, DR-13 |
| REL-076 | AI governance reporting | PRC-16 | INF-21 | LBB-14 | XC-06 | HIGH | Assessments reported; suspension via DR-12 | **G** | CTL-024, CTL-026 | OQ-006, DEP-005, DEC-104 |
| REL-074 / REL-075 | Provider service management: **W** modelled capability dependency; system exchange not evidenced. PRC-19 describes human activity by STK-014. | PRC-19 | (not named) | LBB-05 | XC-03 / XC-04 | MEDIUM | Service problems detected (CTL-030) | — | CTL-030 | DEC-102, DEP-004 |

**Required behaviours (W/C):**
- provider unavailable → pause;
- failed or inconclusive verification → human review;
- screening match → human disposition;
- escalation → hold;
- account creation → deterministic workflow only;
- **no AI write path to any XC** (AIB-005).

**Integration gaps not modelled in ARC-005 (G).** These are **not** added as integrations:
- customer notification channels (DEP-008, OQ-014);
- non-screening fraud-signal routes (TOQ-005);
- exception routes into PRC-09 (Q-02);
- disputes and complaints (D-04).

**Integration placement (VP-13).** The solution could either:
- use an existing enterprise integration capability, or
- provide its own coordination responsibility.

This is unknown (**G**: OQ-016) and **D** (DEC-008).

---

## 11. Security, Governance and Audit Architecture

**Legend for the Basis column:**
- **C** = confirmed constraint;
- **P** = proposed logical enforcement;
- **A-ent** = enterprise service assumed, not verified;
- **D/G** = decision or gap.

| Concern | Enforcing LBB | Interaction / workflow point | Evidence produced | Baseline | Basis |
|---|---|---|---|---|---|
| Identity and access management | LBB-08 (authority); every user interaction | Every human action; decision at VS-06 | Actor identity on each decision record | XC-08, REL-079, CON-004 | **A-ent** / **P** |
| Least-privilege access | LBB-16, LBB-09 | Every AI invocation; establishment requests | Scope recorded per invocation | AIB-005, CON-004, CTL-032 | **C** / **P** |
| AI execution boundary | LBB-16 | Input from LY-1 / LY-2 | INF-16 | AIB-005, AIB-008 | **C** / **P** |
| Human decision accountability | LBB-06, LBB-08, LBB-07 | DR-01, DR-03 to DR-09 | INF-10, INF-13 and override records, each with rationale | AIB-001, AIB-003, CTL-013, CTL-023 | **C** (prohibition) / **W** (authorities) / **D** (DEC-005) |
| Deterministic activation | LBB-11 gate → LBB-09 | VS-07 | INF-14 | AIB-002, CTL-015 | **C** |
| Rule and policy precedence | LBB-04 | Wherever AI output meets a rule | Rule outcome plus routing record | AIB-006, CTL-020, CTL-016 | **C** / **W** |
| AI monitoring and suspension | LBB-14 → LBB-16 | PRC-16; DR-12 | INF-21; suspension record | CTL-024, CTL-026, DR-12 | **W**; thresholds **G** (DEC-007) |
| Untrusted customer content | LBB-01, LBB-16 | Document and text intake | Isolation evidence (**G**: what to record) | AIB-008, CTL-021, RSK-016 | **C** / **P** |
| Manual fallback | LBB-14, LBB-11, LBB-07 | Any AI suspension | Fallback event | AIB-009, CTL-025 | **C** |
| Approved communications | LBB-10 | VS-08; information requests | Template ID and slot validation | AIB-010, CTL-017, CTL-018, DR-11 | **C** / **W** |
| Data protection and privacy | LBB-01 (consent); all LBBs | Capture; processing | INF-03 | CON-009, XC-07, RSK-006, RSK-017 | **C** (follow policy) / **G** (content) / **D** (DEC-011) |
| Decision auditability | LBB-12 | All decisions | REL-064 to REL-072 records | CTL-028, CTL-033, KPI-021 | **W**; DR-06, DR-07, DR-10, DR-11 **G** (TDEC-008) |
| AI contribution traceability | LBB-16 → LBB-12 | Every AI output | INF-16 | AIB-007, CTL-019 | **C** |
| Records retention | LBB-12, LBB-06 | Record creation | — | XC-09, REL-078, OQ-011 | **A-ent** / **G** |
| External provider governance | LBB-05 | PRC-19 | Provider service records | CTL-030, CTL-006, BC-10.05 | **W** / **D** (DEC-102) |
| Fairness and outcome monitoring | LBB-14, LBB-15 | Periodic review | — | CTL-031, RSK-004 | **W** (mitigation) / **G** (criteria) |

**Regulatory position.** **No regulatory compliance is claimed.** Obligations (OQ-002) and the licence category (OQ-017) are unresolved.

---

## 12. Operational Resilience and Failure Handling

**What is and is not set.** No availability figure, recovery objective, retry policy or service-level threshold is defined:
- OQ-008 and OQ-009 are open;
- TDEC-002 is open;
- NFR values are **G**.

**Binding principle:** controls are never skipped to keep throughput up (AIB-009, CTL-025, CTL-006).

| FS | Scenario | Affected | Required behaviour | Human involvement | Workflow status | Recovery consideration | Baseline |
|---|---|---|---|---|---|---|---|
| FS-01 | Identity verification provider unavailable | LBB-05, VS-04 | Pause; never approve without the check | Operations aware via queue (LBB-07) | Held at VS-04 | Resume on availability; in-flight handling **G** | CTL-006, BR-034, REQ-043, RSK-010, TOQ-003 (**W**/**G**) |
| FS-02 | Screening unavailable | LBB-05 | Same as FS-01 | Same | Held at VS-04 | Same | CTL-006, BR-034 (**W**) |
| FS-03 | Core banking or CRM unavailable | LBB-09, VS-07 | No account active outside the workflow; establishment not completed | Operations notified (**P**) | Held at VS-07; exception work item raised; human resolves (OPS-003 E14 `initial_handling`, **W**; authority mismatch N-07) | **G**: partial completion (customer master created, account not) has no baseline rule | CTL-015, AIB-002, RSK-008, DEP-003 (**C**/**G**) |
| FS-04 | AI service unavailable | Any AI-assisted LBB | Fall back to manual handling | Manual work by the role owning the step | Continues on the manual path | Reinstatement authority **G** (TOQ-008) | AIB-009, CTL-025, DR-12 (**C**/**W**) |
| FS-05 | AI output invalid or inconclusive | LBB-02, LBB-03, LBB-07 | Never accepted on confidence; routed to human verification | DR-06, DR-07 | Continues via review | — | AIB-004, CTL-001, BR-005 (**C**/**W**) |
| FS-06 | AI output conflicts with a rule | LBB-04 | Rule prevails; case routed | Reviewer | Continues via review | — | AIB-006, CTL-020 (**C**) |
| FS-07 | Rule evaluation failure | LBB-04 | No progression without a rule outcome (**P**) | Operations / rule owner | Held (**P**) | **G**: no baseline behaviour | Derived from CTL-016, CTL-012 (**P**/**G**) |
| FS-08 | Approval authority unavailable | LBB-08, VS-06 | Decision waits; no AI or automatic substitute | Delegation **G** | Held at VS-06 | Delegation rules **G** | AIB-001, CTL-014, DEC-005 (**C**/**D**) |
| FS-09 | Workflow interruption | LBB-11 | Resume from the last recorded state (**P**) | — | As recorded | State model **G** | — (**P**/**G**) |
| FS-10 | Incomplete or inconsistent information | LBB-04, LBB-03, LBB-10 | Exception and information request; human decision on material discrepancy | DR-07, DR-08 | VS-05 | Lapse if no response (TOQ-007, **G**) | REQ-010, REQ-023, CTL-003 (**W**) |
| FS-11 | Audit recording failure | LBB-12 | The consequential step should not complete without its record (**P**) | — | Held (**P**) | Gap detection (CTL-033) | Derived from AIB-007, CTL-019, CTL-033 (**P**). **Needs a decision.** |
| FS-12 | Escalation unresolved | LBB-08 | Hold | STK-008 | Held before VS-06 | — | BR-013, CTL-009 (**W**) |

---

## 13. Architecture Diagrams

All diagrams are logical and consistent with §4 to §12.
- **Solid edges:** baseline relationships, or W content.
- **Dashed edges:** gaps (G) or proposed (P) items.

### 13.1 Diagram 1 — Overall Logical Solution Architecture

```mermaid
flowchart LR
  subgraph ACTORS["Actors - BIZ-003 W"]
    APP["STK-003 Applicant"]
    STAFF["STK-004 assisted channel<br/>STK-005 / STK-006 operations"]
    FCR["STK-008 financial-crime reviewers"]
    GOVR["STK-007 / STK-010 / STK-012 / STK-013 governance"]
  end

  subgraph SOLB["Onboarding solution boundary - logical, technology-neutral"]
    subgraph LY1["LY-1 Experience - trust boundary"]
      L01["LBB-01 Applicant interaction and capture"]
      L10["LBB-10 Communication and information requests"]
    end
    subgraph LY2["LY-2 Intake and information processing"]
      L02["LBB-02 Document interpretation - AI advisory"]
      L03["LBB-03 Matching and discrepancy explanation"]
    end
    L04["LY-3 LBB-04 Rules and policy evaluation - deterministic"]
    subgraph LY5["LY-5 Orchestration"]
      L11["LBB-11 Orchestration and state"]
      L07["LBB-07 Work and exception management"]
    end
    subgraph LY6["LY-6 Human review and decision"]
      L06["LBB-06 Evidence and case assembly"]
      L08["LBB-08 Decision and approval management"]
    end
    subgraph LY8["LY-8 Enterprise coordination"]
      L05["LBB-05 Verification and screening coordination"]
      L09["LBB-09 Account establishment control"]
    end
    subgraph LY9["LY-9 Audit, monitoring, governance"]
      L12["LBB-12 Decision and AI audit"]
      L13["LBB-13 Analytics"]
      L14["LBB-14 AI oversight and fallback"]
      L15["LBB-15 Quality assurance"]
    end
    L16["LBB-16 AI execution boundary - proposed P"]
    SEC["Cross-cutting: AIB-001..AIB-010, IAM, privacy, audit"]
  end

  subgraph EXT["Enterprise capabilities - modelled; existence and interface status per node"]
    X01["XC-01 Core banking<br/>constraint: not replaced C<br/>system / interface A/G"]
    X02["XC-02 CRM<br/>constraint: not replaced C<br/>system / interface A/G"]
    X03["XC-03 Identity verification<br/>constraint: provider not replaced C<br/>system / interface A/G"]
    X04["XC-04 Screening<br/>coordinated; system / interface A/G"]
    X05["XC-05 Financial-crime investigation<br/>constraint: outside scope C; A/G"]
    X06["XC-06 MRM / AI governance<br/>existence G"]
    X07["XC-07 Data protection and privacy<br/>existence / interface G"]
    X08["XC-08 Identity and access management<br/>existence / interface G"]
    X09["XC-09 Records retention<br/>existence / interface G"]
  end

  APP --> L01
  L10 --> APP
  STAFF --> L07
  STAFF --> L06
  FCR --> L06
  GOVR --> L14
  GOVR --> L15
  L01 --> L11
  L02 --> L04
  L03 --> L04
  L11 --> L07
  L07 --> L06
  L06 --> L08
  L08 --> L11
  L11 --> L09
  L16 -.-> L02
  L16 -.-> L03
  L05 --> X03
  L05 --> X04
  L08 --> X05
  L09 --> X01
  L09 --> X02
  L01 --> X07
  L08 --> X08
  L06 --> X09
  L14 --> X06
  L12 -.- SEC
```

### 13.2 Diagram 2 — Logical Building Block Architecture

```mermaid
flowchart TB
  L01["LBB-01 Applicant interaction and capture<br/>SOL-01, SOL-03, SOL-04, SOL-05"]
  L02["LBB-02 Document interpretation<br/>SOL-06"]
  L03["LBB-03 Matching and discrepancy explanation<br/>SOL-08"]
  L04["LBB-04 Rules and policy evaluation<br/>SOL-02, SOL-07"]
  L05["LBB-05 Verification and screening coordination<br/>SOL-09"]
  L06["LBB-06 Evidence and case assembly<br/>SOL-10"]
  L07["LBB-07 Work and exception management<br/>SOL-11"]
  L08["LBB-08 Decision and approval management<br/>SOL-12"]
  L09["LBB-09 Account establishment control<br/>SOL-13"]
  L10["LBB-10 Communication and information requests<br/>SOL-14"]
  L11["LBB-11 Orchestration and state<br/>SOL-15"]
  L12["LBB-12 Decision and AI audit<br/>SOL-16"]
  L13["LBB-13 Analytics and forecasting<br/>SOL-17"]
  L14["LBB-14 AI oversight and fallback<br/>SOL-18"]
  L15["LBB-15 Quality assurance<br/>SOL-19"]
  L16["LBB-16 AI execution boundary<br/>no SOL anchor - proposed P"]

  L01 --> L04
  L01 --> L02
  L02 --> L04
  L02 --> L03
  L03 --> L04
  L04 --> L07
  L11 --> L05
  L05 --> L06
  L04 --> L06
  L07 --> L06
  L06 --> L08
  L08 --> L11
  L11 --> L09
  L11 --> L10
  L07 --> L10
  L06 --> L12
  L08 --> L12
  L09 --> L12
  L16 --> L12
  L12 --> L13
  L12 --> L14
  L12 --> L15
  L14 --> L16
  L15 --> L04
  L16 -.->|advisory only| L01
  L16 -.->|advisory only| L02
  L16 -.->|advisory only| L03
  L16 -.->|advisory only| L06
  L16 -.->|advisory only| L07
  L16 -.->|advisory only| L10
  L16 -.->|advisory only| L13
```

### 13.3 Diagram 3 — Business Workflow and Decision Architecture

```mermaid
flowchart LR
  classDef det fill:#e8f0fe,stroke:#3b5bdb
  classDef ai fill:#fff4e6,stroke:#e8590c,stroke-dasharray: 4 3
  classDef hum fill:#ebfbee,stroke:#2b8a3e
  classDef ext fill:#f1f3f5,stroke:#495057
  classDef gap fill:#fff,stroke:#868e96,stroke-dasharray: 2 2

  V1["VS-01 Initiate<br/>pre-qualification - rules"]:::det
  V2["VS-02 Capture<br/>completeness - rules"]:::det
  V3["VS-03 Interpret and validate<br/>validation - rules"]:::det
  V4["VS-04 Verify and assess<br/>DD requirements, risk rating - rules"]:::det
  V5["VS-05 Resolve exceptions"]:::det
  V6["VS-06 Decide<br/>readiness gate CTL-012"]:::det
  V7["VS-07 Establish and activate<br/>LBB-09 deterministic only"]:::det
  V8["VS-08 Confirm and inform<br/>approved templates"]:::det

  A1["AI-008 guidance / AI-002 quality - advisory"]:::ai
  A2["AI-001 extraction / AI-003 matching - advisory"]:::ai
  A3["AI-004, AI-005, AI-007 evidence and summaries - advisory"]:::ai
  A4["AI-006 triage - advisory"]:::ai

  H3["DR-06 critical fields<br/>DR-07 discrepancies - human"]:::hum
  H4["DR-03 disposition, DR-04 escalation<br/>DR-05 override, DR-09 DD - human"]:::hum
  H5["DR-08 exception resolution - human"]:::hum
  H6["DR-01 approve / decline / refer - human<br/>authority per matrix DEC-005 D"]:::hum
  H7["DR-02 release - standing authorisation<br/>exercised by workflow rules"]:::hum

  X3["XC-03 IDV - REL-011"]:::ext
  X4["XC-04 Screening - REL-014"]:::ext
  X5["XC-05 Financial crime - REL-017"]:::ext
  X12["XC-02 / XC-01 - REL-038, REL-037"]:::ext

  D1["Declined"]
  D2["Withdrawn or lapsed before decision<br/>lapse period G TOQ-007"]
  R1["Refer - destination OQ-104 OPEN"]:::gap

  V1 --> V2 --> V3 --> V4 --> V6
  V3 -. exception .-> V5
  V4 -. exception .-> V5
  V5 -->|return to routing point| V4
  V6 -->|approve| H7 --> V7 --> V8
  V6 -->|decline| D1 --> V8
  V6 -.->|refer| R1
  V2 -.-> D2
  V5 -.-> D2

  A1 -.-> V1
  A1 -.-> V2
  A2 -.-> V3
  A3 -.-> H4
  A4 -.-> V5
  V3 --> H3
  V4 --> H4
  V5 --> H5
  V6 --> H6
  V4 <--> X3
  V4 <--> X4
  H4 -->|escalation hold BR-013| X5
  V7 --> X12
```

### 13.4 Diagram 4 — AI and Deterministic Processing Boundary

```mermaid
flowchart LR
  classDef ai fill:#fff4e6,stroke:#e8590c,stroke-dasharray: 4 3
  classDef det fill:#e8f0fe,stroke:#3b5bdb
  classDef hum fill:#ebfbee,stroke:#2b8a3e
  classDef rec fill:#f8f9fa,stroke:#495057

  IN["Customer-supplied content<br/>untrusted data - AIB-008"]
  ISO["Input isolation and validation<br/>LBB-01 / LBB-16 - CTL-021"]:::det

  subgraph AIZ["AI-assisted zone - advisory only - no decision, activation or write authority"]
    AIP["AI-001..AI-009 processing<br/>scoped, least privilege - AIB-005"]:::ai
    ADV["Advisory output<br/>values, flags, explanations, summaries, suggestions"]:::ai
  end

  RULES["Deterministic rules and policy<br/>LBB-04 - prevails over AI - AIB-006"]:::det
  HUM["Human review and decision<br/>LBB-06 / LBB-08 - AIB-001, AIB-003"]:::hum
  WF["Workflow progression gate<br/>LBB-11 - CTL-012"]:::det
  EST["Account establishment<br/>LBB-09 - AIB-002"]:::det
  SOR["Systems of record XC-01 / XC-02"]
  AUD["Audit record INF-16 and decision records<br/>LBB-12 - AIB-007"]:::rec
  FB["Manual fallback<br/>LBB-14 suspends - DR-12 - AIB-009"]:::hum

  IN --> ISO --> AIP --> ADV
  ADV -->|input only| RULES
  ADV -->|input only| HUM
  RULES --> WF
  HUM --> WF
  WF -->|only after checks and approval| EST --> SOR
  AIP --> AUD
  HUM --> AUD
  RULES --> AUD
  FB -.->|suspend| AIP
  FB -->|manual path, controls kept| HUM
  NOAI["No edge exists from the AI zone to the workflow gate, establishment or systems of record"]
  NOAI -.- AIZ
```

### 13.5 Diagram 5 — Information and Data Flow Architecture

```mermaid
flowchart LR
  L01["LBB-01 capture"] -->|INF-01, INF-02, INF-03, INF-04| L11["LBB-11 state<br/>INF-01, INF-19"]
  L01 -->|INF-04| L02["LBB-02 interpretation"]
  L02 -->|INF-05 advisory| L03["LBB-03 matching"]
  L02 -->|INF-05| L04["LBB-04 rules<br/>uses INF-17, INF-22"]
  L03 -->|INF-06| L04
  L05["LBB-05 coordination"] -->|INF-07, INF-09| L06["LBB-06 evidence and case"]
  L04 -->|INF-06, INF-11, INF-08 requirements| L06
  L04 -->|INF-12| L07["LBB-07 work"]
  L06 -->|INF-08, INF-10| L08["LBB-08 decision"]
  L08 -->|INF-13| L11
  L11 -->|release| L09["LBB-09 establishment"]
  L09 -->|INF-14| L12["LBB-12 audit<br/>INF-16 master"]
  L08 -->|INF-13, INF-10| L12
  L16["LBB-16 AI boundary"] -->|INF-16| L12
  L07 -->|INF-15 request| L10["LBB-10 communication"]
  L11 -->|INF-19| L10
  L12 -->|INF-16| L14["LBB-14 AI oversight<br/>INF-21"]
  L11 -->|INF-19, INF-12| L13["LBB-13 analytics<br/>INF-18"]
  L12 -->|INF-13, INF-16| L15["LBB-15 QA<br/>INF-20"]
  L15 -->|INF-20 to rule change| L04
```

### 13.6 Diagram 6 — Enterprise Integration Architecture

```mermaid
flowchart LR
  classDef xc fill:#ffffff,stroke:#5a6170,color:#1b1d22
  classDef a fill:#ffffff,stroke:#868e96,stroke-dasharray: 4 3,color:#1b1d22

  L01["LBB-01"]
  L05["LBB-05"]
  L06["LBB-06"]
  L08["LBB-08"]
  L09["LBB-09"]
  L14["LBB-14"]

  X01["XC-01 Core banking<br/>constraint: not replaced C<br/>system / interface A/G"]:::xc
  X02["XC-02 CRM<br/>constraint: not replaced C<br/>system / interface A/G"]:::xc
  X03["XC-03 IDV<br/>constraint: provider not replaced C<br/>system / interface A/G"]:::xc
  X04["XC-04 Screening<br/>system / interface A/G"]:::xc
  X05["XC-05 Financial crime<br/>constraint: outside scope C<br/>system / interface A/G"]:::xc
  X06["XC-06 MRM / AI governance<br/>existence G OQ-006"]:::xc
  X07["XC-07 Privacy<br/>existence / interface G"]:::xc
  X08["XC-08 IAM<br/>existence / interface G"]:::xc
  X09["XC-09 Retention<br/>existence / interface G; periods G"]:::xc
  GAP["Not modelled in ARC-005 - G:<br/>notification channels DEP-008<br/>fraud signals TOQ-005<br/>exception routes Q-02"]:::a

  L05 -->|"REL-011 INF-07 HIGH - request/result evidenced PRC-05"| X03
  L05 -->|"REL-014 INF-09 HIGH - request/result evidenced PRC-07"| X04
  L05 -->|"REL-074 MEDIUM - W modelled dependency, system exchange not evidenced"| X03
  L05 -->|"REL-075 MEDIUM - W modelled dependency, system exchange not evidenced"| X04
  L08 -->|"REL-017 INF-10 HIGH"| X05
  L09 -->|"REL-038 INF-02 HIGH"| X02
  L09 -->|"REL-037 INF-14 HIGH"| X01
  L01 -->|"REL-077 INF-03 HIGH"| X07
  L06 -->|"REL-078 MEDIUM"| X09
  L08 -->|"REL-079 INF-22 MEDIUM - one-way dependency"| X08
  X08 -.->|"validation exchange - P only"| L08
  L14 -->|"REL-076 INF-21 HIGH"| X06
```

In this diagram, solid arrows are ARC-005 capability dependencies (**W**), not information flows. The dashed arrow is a proposed (**P**) relationship. The "not replaced (C)" labels state the **constraint** only (CON-002, CON-005, SCP-OUT-011); actual systems and interfaces remain **A**/**G**. SAD-005 holds the detailed integration view.

### 13.7 Diagram 7 — Security and Governance Enforcement Architecture

```mermaid
flowchart TB
  subgraph EP["Enforcement points - logical"]
    E1["LBB-01 / LBB-16 input isolation<br/>AIB-008, CTL-021"]
    E2["LBB-16 scoped AI access, no SoR write<br/>AIB-005, CTL-032"]
    E3["LBB-04 rule precedence and versioned rules<br/>AIB-006, CTL-016, CTL-020"]
    E4["LBB-06 / LBB-08 human decisions with rationale<br/>AIB-001, AIB-003, CTL-008 to CTL-014, CTL-023"]
    E5["LBB-11 to LBB-09 release gate<br/>AIB-002, CTL-012, CTL-015"]
    E6["LBB-10 templates and slot validation<br/>AIB-010, CTL-017, CTL-018"]
    E7["LBB-12 AI and decision records<br/>AIB-007, CTL-019, CTL-028, CTL-033"]
    E8["LBB-14 monitoring, suspension, fallback<br/>AIB-009, CTL-024 to CTL-026, CTL-031, DR-12"]
    E9["LBB-05 provider pause and monitoring<br/>CTL-005, CTL-006, CTL-030"]
    E10["LBB-08 authority via XC-08<br/>CTL-014, REL-079"]
  end
  subgraph GAPS["Gaps and decisions - G / D"]
    G1["Audit paths DR-06, DR-07, DR-10, DR-11 - TDEC-008"]
    G2["Retention OQ-011; residency DEC-011"]
    G3["Consent has no control - N-16"]
    G4["AI thresholds DEC-007; ownership DEC-104"]
  end
  E1 --> E2 --> E7
  E3 --> E5
  E4 --> E5
  E4 --> E7
  E5 --> E7
  E6 --> E7
  E8 --> E2
  E9 --> E5
  E10 --> E4
  G1 -.-> E7
  G2 -.-> E7
  G3 -.-> E1
  G4 -.-> E8
```

### 13.8 Diagram 8 — Operational Resilience and Failure Handling

```mermaid
flowchart LR
  F1["FS-01/02 IDV or screening unavailable"] --> P1["Pause at VS-04<br/>never approve without check<br/>CTL-006, BR-034"]
  F3["FS-03 Core banking / CRM unavailable"] --> P3["Establishment not completed<br/>no active account outside workflow CTL-015<br/>partial completion G"]
  F4["FS-04 AI unavailable"] --> P4["Manual fallback, controls kept<br/>AIB-009, CTL-025"]
  F5["FS-05 AI output invalid or low confidence"] --> P5["Route to human verification<br/>AIB-004, CTL-001"]
  F6["FS-06 AI conflicts with rule"] --> P6["Rule prevails, case routed<br/>AIB-006"]
  F7["FS-07 Rule evaluation failure"] -.-> P7["Hold - proposed P; baseline G"]
  F8["FS-08 Approval authority unavailable"] --> P8["Decision waits; no AI substitute<br/>delegation G"]
  F9["FS-09 Workflow interruption"] -.-> P9["Resume from recorded state - P; state model G"]
  F10["FS-10 Incomplete or inconsistent info"] --> P10["Exception plus information request<br/>DR-07 / DR-08; lapse G"]
  F11["FS-11 Audit recording failure"] -.-> P11["Hold consequential step - P, needs decision<br/>CTL-033 detects gaps"]
  F12["FS-12 Escalation unresolved"] --> P12["Hold before VS-06<br/>BR-013"]
  P1 --> HQ["LBB-07 work queue visibility"]
  P3 --> HQ
  P8 --> HQ
  P10 --> HQ
```

---

## 14. Business-to-Solution Traceability Matrix

| Business capability | Process | SOL | LBB | Information | Integration | Governance control | Status |
|---|---|---|---|---|---|---|---|
| BC-01.01, BC-01.03 | PRC-01, PRC-02 | SOL-01 | LBB-01 | INF-01, INF-02 | — | CTL-021; AIB-008 | **W** |
| BC-01.02, BC-01.03, BC-06.01 | PRC-01, PRC-02, PRC-10 | SOL-02 | LBB-04 | INF-01, INF-17 | — | CTL-016 | **W** |
| BC-01.04 | PRC-01 | SOL-03 | LBB-01 | INF-03 | REL-077 → XC-07 | **G** (no CTL; N-16) | **W**/**D** (DEC-102) |
| BC-01.05 | PRC-02 | SOL-04 | LBB-01 | INF-01 | — | CTL-019, CTL-021; AIB-010 | **W**/**D** (DEC-007) |
| BC-02.01 | PRC-02 | SOL-05 | LBB-01 | INF-04 | — | CTL-004, CTL-021 | **W** |
| BC-02.02 | PRC-03 | SOL-06 | LBB-02 | INF-04, INF-05 | — | CTL-001, CTL-002, CTL-019 to CTL-021 | **W**/**D** |
| BC-02.03, BC-03.02, BC-04.01, BC-05.01, BC-06.01, BC-10.01 | PRC-04, 06, 08, 09, 10, 15 | SOL-07 | LBB-04 | INF-06, INF-08, INF-11, INF-12, INF-17 | — | CTL-016, CTL-020 | **W**/**D** (DEC-103, DEC-010) |
| BC-02.03 | PRC-04 | SOL-08 | LBB-03 | INF-05, INF-06 | — | CTL-003, CTL-020 | **W** |
| BC-03.01, BC-03.03, BC-10.05 | PRC-05, 07, 19 | SOL-09 | LBB-05 | INF-07, INF-09 | REL-011, REL-014, REL-074, REL-075 | CTL-005, CTL-006, CTL-030 | **W**/**A** |
| BC-02.04, BC-03.04, BC-04.02, BC-05.04 | PRC-06 to PRC-10 | SOL-10 | LBB-06 | INF-04, INF-08, INF-10 | REL-078 → XC-09 | CTL-007, CTL-008, CTL-022, CTL-023 | **W** |
| BC-05.01, BC-05.02, BC-05.03, BC-05.05 | PRC-09, PRC-13 | SOL-11 | LBB-07 | INF-12 | — | CTL-011, CTL-029 | **W** |
| BC-03.05, BC-04.03, BC-06.02, BC-06.03 | PRC-07, 08, 10 | SOL-12 | LBB-08 | INF-10, INF-11, INF-13, INF-22 | REL-017, REL-079 | CTL-009, CTL-010, CTL-012 to CTL-014 | **W**/**D** (DEC-005) |
| BC-07.01, BC-07.02 | PRC-11 | SOL-13 | LBB-09 | INF-02, INF-14 | REL-037, REL-038 | CTL-015, CTL-032 | **C** (AIB-002) / **A** |
| BC-08.02, BC-08.03 | PRC-12, PRC-09 | SOL-14 | LBB-10 | INF-15 | Channels **G** | CTL-017, CTL-018 | **W** |
| BC-02.05, BC-08.01, BC-09.01 | PRC-13, PRC-12 | SOL-15 | LBB-11 | INF-01, INF-19 | — | CTL-012, CTL-025 | **W** |
| BC-10.02 | PRC-18 | SOL-16 | LBB-12 | INF-13, INF-16 | Retention **G** | CTL-019, CTL-028, CTL-033 | **W**/**G** |
| BC-09.02, BC-09.03, BC-09.04 | PRC-14 | SOL-17 | LBB-13 | INF-18 | — | CTL-026 | **W** |
| BC-10.03 | PRC-16 | SOL-18 | LBB-14 | INF-21 | REL-076 → XC-06 | CTL-024 to CTL-026, CTL-031 | **W**/**D** |
| BC-10.04 | PRC-17 | SOL-19 | LBB-15 | INF-20 | — | CTL-027 | **W**/**D** |
| — (no BC) | — | — | LBB-16 | INF-16 | — | CTL-019, CTL-021, CTL-032 | **P** (proposed addition) |

**Coverage:**
- All 19 SOLs are traced, and all 40 L2 capabilities appear in at least one row.
- **G:** no process-to-control link exists for consent (BC-01.04).

---

## 15. AI Constraint Enforcement Matrix

| AIB | Binding constraint | Enforcement point | LBB | Evidence or audit record | Status |
|---|---|---|---|---|---|
| AIB-001 | No AI final decision | Decision capture accepts only an authenticated human actor at the required authority | LBB-08 (and LBB-06 for DR-03) | INF-13 with actor and rationale | **C** constraint / **P** mechanism |
| AIB-002 | Deterministic, authorised activation | Release gate requires a recorded approval and complete checks | LBB-11 → LBB-09 | INF-14 | **C** / **P** |
| AIB-003 | Human disposition and escalation | Alert review workspace; escalation decision | LBB-06, LBB-08 | INF-10 | **C** / **P** |
| AIB-004 | Confidence used only for routing | Confidence flows to the router, never to an acceptance rule | LBB-07, LBB-04 | Routing record | **C** / **P** |
| AIB-005 | Least privilege; no SoR writes | AI execution scope; no path to LBB-09 or any XC | LBB-16 | Scope per invocation in INF-16 | **C** / **P** |
| AIB-006 | Rules prevail | Single precedence point | LBB-04 | Rule outcome and routing | **C** / **P** |
| AIB-007 | Record every AI contribution | Every invocation recorded | LBB-16 → LBB-12 | INF-16 (model or version, inputs reference, output, timestamp, human action) | **C** / **P** |
| AIB-008 | Untrusted content | Input isolation | LBB-01, LBB-16 | **G** (what isolation evidence to keep) | **C** / **P** |
| AIB-009 | Manual fallback, controls kept | Suspension and fallback routing | LBB-14, LBB-11, LBB-07 | Suspension and fallback events | **C** / **P** |
| AIB-010 | Approved templates and validated slots | Pre-send validation | LBB-10 | Template ID, slot validation | **C** / **P**; checks **G** (TOQ-016) |

---

## 16. Architecture Decisions and Variation Points

| Decision | Architectural aspect | LBBs affected | Variation point and alternatives kept open | Information needed | Blocks |
|---|---|---|---|---|---|
| DEC-002, DEC-003 | Segment and product rule sets; data scope | LBB-01, LBB-04 | VP-08: rule sets parameterised by product and segment | Product and segment decision | Final rules; not logical design |
| DEC-004 | Channels; assisted-channel actors | LBB-01, LBB-10 | VP-07: experience boundary supports one or more channels | Channel decision; OQ-014 | Experience design |
| DEC-005 | Approval authority; rules-only path | LBB-08, LBB-04, LBB-11 | VP-01: authority-resolution point reads INF-22; outcome source is human-only or rules plus human per matrix | Approval matrix (DEP-001) | **Decision-flow design**; also affects KPI-006 |
| OQ-104 | Referral destinations | LBB-07, LBB-08, LBB-11 | VP-02: "refer" outcome routes to a configurable destination; none assumed | Destinations and accountable roles | Referral flow. HRD-008 required this to be resolved in Task 3 (N-02). |
| DEC-006 | AI in screening alert review | LBB-06 | VP-12: AI-004 on or off | Policy decision | AI-004 only |
| DEC-007 | Which AI functions exist | LBB-01, 02, 03, 06, 07, 10, 13, 16 | VP-05: each AI function is optional and has a manual equivalent | AI risk appetite; OQ-006 | AI design, not deterministic design |
| DEC-008 | Build, buy or reuse | All, especially LBB-02, LBB-07, LBB-11 | VP-03: LBBs are realisable by new or existing components | Estate (OQ-016, OQ-102) | Physical design |
| DEC-010 | Methodology governance | LBB-04 | VP-04 | Owner decision | Rule versioning detail |
| DEC-011 | Residency and hosting | LBB-16, all data | VP-10: processing-location constraint applied per INF | Policy | Deployment and AI service design |
| DEC-012 | Conditional activation | LBB-09, LBB-11 | VP-06: release gate supports full checks only, or a policy-defined conditional state | Policy | Activation flow |
| DEC-101 | Capability and role ownership | LBB-06, LBB-07, LBB-08 | Role-based routing | Confirmed owners | Routing configuration |
| DEC-102 | Five pending capabilities | LBB-01 (consent), LBB-04 (rules mgmt), LBB-14, LBB-15, LBB-05 (provider mgmt) | VP-11b: these LBB responsibilities are removable or externalised | Scope decision | Solution boundary |
| DEC-103 | Rule management ownership | LBB-04 | VP-04: onboarding-owned or enterprise rules function | Owner decision | Placement |
| DEC-104 | AI oversight ownership | LBB-14 | VP-05b: onboarding-owned or shared with XC-06 | Owner decision | Placement |
| OQ-101, OQ-102, OQ-016 | Enterprise alignment; current estate | All; integration | VP-03, VP-09, VP-13 | Capability model; estate inventory | Placement and integration |
| TDEC-008 | Audit paths for DR-06, DR-07, DR-10, DR-11 | LBB-12, LBB-02, LBB-03, LBB-04, LBB-10 | VP-11: record capture available at those decision points if adopted | Human decision | Audit completeness |
| (QR-09) | Separate AI boundary vs per-block property | LBB-16 | VP-14 | Architecture review | Logical refinement |

**Variation-point index.** VP-01 to VP-14, with sub-variants VP-05b and VP-11b. VP-09 covers analytics placement, and VP-13 covers integration placement.

---

## 17. Dependencies, Assumptions and Information Gaps

**Dependencies (open):**

| ID | Dependency |
|---|---|
| DEP-001 | Bank CDD policy, risk methodology, approval matrix |
| DEP-002 | Historical operational data |
| DEP-003 | Core banking and CRM interface capabilities |
| DEP-004 | Provider contracts and capabilities |
| DEP-005 | MRM and AI governance framework |
| DEP-006 | Regulatory interpretation |
| DEP-008 | Channels and templates |

**Assumptions (A):**

| IDs | Assumption |
|---|---|
| ASM-003, ASM-004 | Core banking and CRM remain systems of record with controlled interfaces |
| ASM-005, ASM-006 | Existing IDV providers and screening capability |
| ASM-007 | CDD policy expressible as rules |
| ASM-009 | AI use permitted |
| ASM-013 | E-documents, e-consent and e-signature legally acceptable |
| ASM-001, ASM-002, ASM-010 | Segment, products, channels |
| ASM-105 | Consent recording needed |
| TASM-001 to TASM-008 | Task 3 assumptions |

**Information gaps (G; EG references carried over from Task 4.2):**

| Ref | Gap |
|---|---|
| EG-1 | Regulatory obligations and licence category (OQ-002, OQ-017) |
| EG-2 | Actual systems and interfaces (OQ-007, OQ-016, DEP-003, DEP-004) |
| EG-3 | Volumes (OQ-008) |
| EG-4 | Service levels (OQ-009, TDEC-002) |
| EG-5 | NFR targets |
| EG-6 | Retention (OQ-011) |
| EG-7 | Data classification scheme |
| EG-8 | AI governance framework (OQ-006) |
| EG-9 | Channels and templates (DEP-008, OQ-014) |
| EG-10 | Screening trigger, fraud signals, exception routes (Q-03, TOQ-005, Q-02) |
| EG-11 | Data owners |
| EG-12 | Methodology version recording (N-16) |

**Added by this blueprint (G):**

| Ref | Gap |
|---|---|
| EG-13 | Application state model, which should come from ARC-003 criteria |
| EG-14 | Failure behaviour for rule evaluation, workflow interruption, audit recording and partial establishment (FS-03, FS-07, FS-09, FS-11) |
| EG-15 | Evidence to keep for input isolation (AIB-008) |
| EG-16 | Approval delegation when authority is unavailable (FS-08) |

---

## 18. Architecture Quality and Consistency Review

| Area | Result |
|---|---|
| Business alignment | All 40 L2 capabilities and VS-01 to VS-08 are covered. Human decision rights DR-01 to DR-13 are preserved. SCP-OUT exclusions are respected: no credit, fraud investigation, ongoing CDD or non-individual handling. |
| Application | SOL-01 to SOL-19 each map to exactly one LBB. One proposed addition (LBB-16) is flagged. Shared-service placement is left open (VP-03, VP-04, VP-05b, VP-09, VP-13). No microservice, container or agent is implied. |
| Data | INF-01 to INF-22 are each traced. Source linkage (REQ-007) and AI records (AIB-007) are preserved. Ownership, classification, retention and residency remain visible gaps. |
| Integration | All ten material relationships are covered, and the REL IDs were checked against ARC-005 (REL-011, 014, 017, 037, 038, 074, 075, 076, 077, 078, 079). External capabilities are kept at A/G. Provider failure behaviours are addressed. |
| Security and governance | AIB-001 to AIB-010 each have an enforcement point (§15). No AI edge reaches a decision, a release or an XC (Diagrams 4 and 6). Audit gaps are identified. |
| Operational | 12 failure scenarios. Fallback is preserved. No SLA, RTO or retry value is invented. |
| Governance | C/W/A/G/D plus P are maintained. Decisions are open. The design is technology-neutral. Repository unchanged: verified, working tree clean at `15f36fc`. |

**Issues found (reported, not silently corrected):**

| QR | Issue | Source | Treatment |
|---|---|---|---|
| QR-01 | Task 4.1 AD-1 listed the AI-bearing SOLs as SOL-04, 06, 08, 10, 11, 17, 18. That is incorrect: SOL-18 is AI *oversight*, not AI-assisted, and SOL-05 (AI-002) and SOL-14 (AI-008) were omitted. | Task 4.1 working analysis | This blueprint uses the BIZ-007 / OPS-002 mapping (§8.2) |
| QR-02 | Task 4.1 §2 gave XC-08's owner as STK-014. ARC-002 records **STK-011**. | Task 4.1 | ARC-002 value used |
| QR-03 | Task 4.2 §3 cited CON-005 as covering screening non-replacement. CON-005 covers identity verification providers only; screening is **A** (ASM-006). | Task 4.2 | Corrected classification used here |
| QR-04 | Tasks 4.1 and 4.2 did not note that AI-004 also depends on **DEC-006**. | Tasks 4.1, 4.2; BIZ-005 DEC-006 | Added (VP-12) |
| QR-05 | ARC-002 automation postures (BC-08.02 RULES_DRIVEN; BC-03.04 HUMAN_ACCOUNTABLE; BC-09.02 / BC-09.03 MANAGEMENT) do not show that AI-008, AI-004 and AI-009 operate within those capabilities (BIZ-007, OPS-002). Posture describes the capability, not every assisting function. | ARC-002 vs BIZ-007 | Recorded; no change |
| QR-06 | Human decision capture is split by ARC-007. DR-03 (BC-03.04) and DR-06, DR-07, DR-09 sit under SOL-10, SOL-06, SOL-08 and SOL-07, while DR-01, DR-04, DR-05 and DR-13 sit under SOL-12. A single decision-capture pattern may need confirming. | ARC-007 | Kept as-is; flagged for Task 4.4 |
| QR-07 | OPS-003 E15 stage range stops at VS-05; ARC-003 says the alternative end state applies before VS-06 (N-17). | OPS-003 vs ARC-003 | ARC-003 used |
| QR-08 | OPS-002 cites REL-016 for the XC-05 route; ARC-005 shows **REL-017** (C-01). | OPS-002 vs ARC-005 | ARC-005 used |
| QR-09 | LBB-16 has no SOL or BC anchor. It is justified only by AIB and CTL items. | This blueprint | Flagged as a proposed addition (VP-14) |
| QR-10 | Task 3 positions that pre-empt DEC-005 ("every outcome is human", REQ-027, CTL-013; N-01) | OPS-004, OPS-007 | Not carried into the architecture; VP-01 kept open |
| QR-11 | Consent (BC-01.04, INF-03, REL-077) has no control and no failure behaviour | OPS-005, OPS-007 (N-16) | Shown as **G** |
| QR-12 | Five failure scenarios (FS-03, FS-07, FS-09, FS-11 and the FS-08 delegation) rest on **P** behaviour with no baseline | This blueprint | Shown as P/G; human decision needed |

---

## 19. Key Findings and Recommendations

### 19.1 Findings

1. **Organisation.** The 19 SOLs organise cleanly into 15 logical building blocks without forcing any into a separate component. Four layers are genuine responsibilities:
   - LY-1, the trust boundary;
   - LY-3, rule precedence;
   - LY-5, progression gating;
   - LY-6, human decisions.

   The other layers are groupings.
2. **AI boundary.** The AI boundary is architecturally enforceable. AI exists only as advisory functions inside blocks and executes through one proposed boundary. No AI path reaches decisions, release or systems of record.
3. **Integrations.** Every material integration is with an *assumed* enterprise capability whose interface is *unknown*. Five are HIGH criticality, and the activation path carries RSK-008.
4. **Least mature areas.** These are:
   - failure behaviour beyond provider and AI outages;
   - the application state model;
   - audit completeness (TDEC-008);
   - consent controls.
5. **Unresolved policy decisions.** DEC-005 and OQ-104 are the central ones that the workflow must stay open on.

### 19.2 Recommendations for human review

| R | Recommendation |
|---|---|
| R1 | Review LBB-16 (QR-09) and the LBB grouping rationale (§5) |
| R2 | Bring DEC-005, OQ-104, DEC-007 and DEC-011 to their owners. They most constrain the remaining design. |
| R3 | Decide the P behaviours for FS-07, FS-09 and FS-11, and the partial-establishment case (FS-03) |
| R4 | Confirm whether TDEC-008's proposed audit paths are adopted (VP-11) |
| R5 | Commission the estate and interface discovery: OQ-016, OQ-102, DEP-003, DEP-004 |
| R6 | Correct the Task 4.1 and 4.2 working analyses for QR-01 to QR-04 if they are to be reused |
| R7 | Before any governed Task 4 artefact is written, obtain the Task 4 brief and authorisation (AUTH-029; CLAUDE.md §3). Update CLAUDE.md §3 through §8. |

---

## 20. Handover to Task 4.4

**The next step is undefined.** "Task 4.4" is **not defined** in the repository:
- CLAUDE.md §3 lists Task 4 (Enterprise and Solution Architecture) as a single task;
- GOV-001 AUTH-029 authorises only Task 4 learning activities.

**The next task definition must be obtained from the human reviewer** or the course roadmap. Its title, scope and activities are not assumed here.

| Handover item | Content |
|---|---|
| Established (P/W) | Logical organisation: LBB-01 to LBB-16, LY-1 to LY-9. Workflow coordination over VS-01 to VS-08. AI and deterministic separation, with an AIB enforcement point for each constraint. Information production and consumption for INF-01 to INF-22. Behaviour for ten integrations. Twelve failure scenarios. Traceability from SOL to LBB to INF to REL to CTL and AIB. |
| Unresolved | VP-01 to VP-14; QR-01 to QR-12 |
| Blocks needing refinement | LBB-11 (state model, EG-13); LBB-08 (VP-01, VP-02); LBB-12 (TDEC-008); LBB-16 (VP-14); LBB-09 (FS-03, DEC-012); LBB-01 (consent controls, QR-11) |
| Gaps blocking progression | EG-1 to EG-16, notably EG-2 (estate and interfaces), EG-3 to EG-5 (volumes, service levels, NFRs) and EG-6 (retention) |
| Decisions needing human approval | DEC-002 to DEC-008, DEC-010 to DEC-012, DEC-101 to DEC-104, OQ-104, TDEC-008; plus adoption of the P behaviours (R3) and of LBB-16 (R1) |
| Relationships needing validation | All XC relationships (existence and interface), especially REL-037 and REL-038; the REL-078 information concept (unnamed in ARC-005); the decision-capture pattern (QR-06) |
| Carry forward | This blueprint as a working analysis. HRD-016 carried-forward limitations, especially N-01 and N-02. QR-01 to QR-12. |

---

## Governance statement

| Item | Value |
|---|---|
| Status | DRAFT working architecture document |
| Authorisation | AUTH-030 (repository artefact), within AUTH-029; decision HRD-017 |
| Formal human approval | Not obtained |
| Technology selection | None |
| Vendor selection | None |
| Physical deployment architecture | Not defined |
| Implementation | Not performed |
| Repository modifications | This file only, created under AUTH-030. The analysis changed no other artefact. |
| Outstanding decisions and information gaps | Explicitly identified (§16, §17, §18; SAD-007) |

## Corrections applied when committing

These corrections come from later Task 4 work (SAD-005 issues IQ-nn and corrections TC-nn). Each was applied here so that SAD-003 and SAD-005 agree. No baseline identifier, classification or decision was changed.

| Correction | Source | Change in this document |
|---|---|---|
| REL-079 is a one-way ARC-005 dependency | SAD-005 IQ-03 | §9 INF-22 row and Diagram 6: one-way dependency; the validation exchange is shown as **P** |
| REL-074 / REL-075 are modelled dependencies with human service management (PRC-19) | SAD-005 IQ-04, TC-02 | §10 row and Diagram 6: **W** modelled dependency, system exchange not evidenced; drawn solid |
| REL-078 sender is LBB-06 only | SAD-005 IQ-06 | §10 row: LBB-12 audit-record retention shown as a separate **G** |
| FS-03 "held at VS-07" is established by OPS-003 E14 | SAD-005 IQ-09 (CL-09) | §12 FS-03 row now cites E14 (**W**). **Flagged for human confirmation.** |
| XC existence and non-replacement shown separately; XC-05 to XC-09 existence not backed by an assumption | SAD-005 IQ-11, TC-03 | Diagrams 1 and 6: neutral XC styling, constraint and system/interface status on separate lines |
| Information direction for INF-07, INF-09, INF-14 | SAD-005 §8 | §9 rows give the evidenced direction instead of "↔" |
| Errors QR-01 to QR-04 in SAD-001 / SAD-002 | This document §18 | Corrected in SAD-001 and SAD-002 when they were committed; QR rows kept here as history |

**Design chain:** Business Capability → Solution Responsibility → Logical Building Block → Information Flow → Integration Relationship → Governance Enforcement → Operational Assurance.

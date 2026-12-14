# SAD-010 — Rules, Analytics and AI Decision Framework

| Attribute | Value |
|---|---|
| Document ID | SAD-010 |
| Version | 0.1.0 |
| Status | DRAFT — for human review. Not VALIDATED or APPROVED (README §3). |
| Date | 2026-11-30 |
| Authority | Analysis under AUTH-032 (Task 05 read-only learning analysis; decision HRD-019). File saved to the repository on the explicit written instruction of the project reviewer on 2026-11-30 ("please write it as docs/solution/SAD-010-rules-analytics-ai-decision-framework.md"), recorded as HRD-020 and AUTH-033 in GOV-001. |
| Source | Task 5 working analysis (session, 2026-11-30), produced read-only against `main` at `44bb477` |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Proposed reviewers | STK-002, STK-007, STK-008, STK-010, STK-012, STK-018 (proposed only; not confirmed) |
| Knowledge classification | Working rules, analytics and AI decision framework. No technology, vendor, model, protocol, database or hosting is selected. No rule content, threshold, target or approval authority is defined. |
| Companions | OPS-005 (business rules), OPS-006 (decision model), BIZ-004 (KPIs), BIZ-007 (AI opportunities), SAD-001 to SAD-009 (DRAFT) |

**Session label.** "Task 5 — Rules, Analytics and AI Decision Framework" is roadmap Task 05 (CLAUDE.md §3). The internal headings 5-A to 5-E come from the reviewer's brief and are not repository subtask numbers.

**Identifiers.**
- **Document-local labels.** T5-R-nn (rules), T5-AN-nn (analytics), T5-AI-nn and T5-AI-Xn (AI uses), C-nn (source conflicts) are numbered inside this document only. They are **not** repository-wide identifiers and imply no approval. T5-R-nn corresponds to BR-0nn.
- **Labels from other SAD documents.** LOCAL-Q-nn (SAD-008) and CF-nn (SAD-009) are cited by reference.
- **Existing baseline IDs:** every other identifier.

**Evidence labels.** **C** = confirmed; **W** = working baseline; **A** = assumption; **G** = information gap; **D** = decision requiring approval; **P** = proposed interpretation (not a baseline class).

---

## 1. Executive Summary

**The sources already contain most of what Task 5 needs, as working-baseline material.** Nothing needed to be invented. These four sources carry the core:

| Source | What it holds |
|---|---|
| OPS-005 | 36 business rules (BR-001 to BR-036), each with a source class and status |
| OPS-006 | 17 decision points (BD-01 to BD-17), each with its authority, AI role, deterministic controls and recording path |
| BIZ-004 | 25 KPIs (KPI-001 to KPI-025), with definitions and formulas |
| BIZ-007 | 9 AI opportunities (AI-001 to AI-009), each with failure modes, oversight, controls and auditability, plus 5 rejected or deferred AI uses |

**The decision framework is already fixed at the boundary level.** Taken together, the sources set out:
- deterministic rules that take precedence over AI (BR-025);
- AI that is advisory only (BR-021);
- human authority for 13 decision rights (DR-01 to DR-13, all proposed authorities);
- a deterministic release gate before establishment (BR-022, BD-02);
- recording obligations: AIB-007 and REQ-036, with real gaps.

**What is missing is the content behind it.** Every threshold, criterion, category, tolerance, methodology, approval matrix, service level, baseline and target is G or D:
- 9 of the 36 rules are OPEN_RULE_QUESTION;
- all 25 KPIs have a baseline of NOT_ESTABLISHED and a target of TO_BE_AGREED;
- all 9 AI opportunities are PENDING_EXTERNAL_CONFIRMATION (DEC-007; DEC-006 also applies to AI-004).

**The analysis found these conflicts.** They are recorded in §13, not reconciled.
- AI-004 "suggest a review priority" vs AIB-003 "evidence preparation" only.
- KPI-021 asks for a "complete audit record", but four decision rights have no recording path.
- Several KPI data sources assume XC exchanges that Task 4.4 leaves G.
- The brief's wording differs from the source for AIB-001 and OQ-009.

**Readiness for Task 6.** Task 6 can structure the boundaries, the rule shells, the decision points and the KPI definitions. It cannot specify rule logic, approval routing, thresholds or AI acceptance criteria until DEC-005, DEC-007, DEC-010, DEC-009, OQ-009, DEC-006 and DEP-001 are resolved.

---

## 2. Authorization and Compliance Statement

| Item | Position |
|---|---|
| Authorisation conflict | Before the analysis, the assistant stopped and reported that AUTH-029 does not cover Task 05 (GOV-001 AUTH-029 `not_authorised`; CLAUDE.md §3). The reviewer then authorised recording a Task 05 authorisation, a read-only Task 5 analysis, and the Task 4 carry-forward. |
| Governance recording before the analysis | HRD-018, HRD-019, AUTH-031 and AUTH-032 added to GOV-001. One local commit, `44bb477`, containing SAD-008, SAD-009 (both unchanged) and GOV-001. Not pushed. |
| Boundary for the analysis | **AUTH-032.** Task 05 read-only learning analysis. No technology selection, implementation or Task 06 work. |
| Read-only compliance of the analysis | After the commit, the analysis used only read commands and in-memory YAML parsing. No repository file, Git state, dependency or setting changed during the analysis. |
| Authority for this file | Reviewer's instruction of 2026-11-30, recorded as HRD-020 and AUTH-033. Creating this file does not approve its content. |
| Stricter rule applied | The brief cited AUTH-029 as permitting Task 5. The repository rule (CLAUDE.md §3) is stricter and was followed. |
| Outstanding governance item | CLAUDE.md §3 still shows Task 05 as not authorised, and README §2 and CLAUDE.md §11 do not list SAD-008 to SAD-010. Updating them needs a separate change under CLAUDE.md §8. |

---

## 3. Sources Inspected and Limitations

| Source | Path | Version / status | Inspected |
|---|---|---|---|
| CLAUDE.md | `CLAUDE.md` (no subdirectory CLAUDE.md exists) | DRAFT | Full |
| GOV-001 | `docs/governance/GOV-001-decision-and-baseline-log.yaml` | AUTH-029 to AUTH-032, HRD-016 to HRD-019 | Relevant entries |
| BIZ-004 | `docs/business/BIZ-004-business-objectives-and-kpi-catalogue.yaml` | 0.1.0 DRAFT; SUPPORTING_REFERENCE (HRD-001) | BP, BO, all KPI fields, measurement approach |
| BIZ-005 | `docs/business/BIZ-005-assumptions-constraints-and-risks.yaml` | DRAFT; SUPPORTING_REFERENCE | DEC-002 to 013, OQ-002 to 017, DEP-001 to 008, ASM, RSK (targeted) |
| BIZ-007 | `docs/business/BIZ-007-ai-opportunity-assessment.yaml` | 0.1.0 DRAFT; WORKING_BASELINE (HRD-001) | Notes, ACT-01 to 13, AI-001 to 009 (all control fields), rejected uses |
| BIZ-008 | `docs/business/BIZ-008-scope-and-boundaries.yaml` | 0.1.0 DRAFT | AIB-001 to 010 verbatim |
| ARC-002, 003, 004, 005, 007, 008 | `docs/architecture/` | DRAFT; W (HRD-011) | XC, VS exit criteria, DR-01 to 13, INF and REL, SOL, DEC-101 to 104 |
| OPS-002 to OPS-007, OPS-009 | `docs/operations/` | DRAFT; W (HRD-013, HRD-014, HRD-016) | PRC steps, E-codes, REQ-001 to 045, **BR-001 to 036 (full)**, **BD-01 to 17 (full)**, CTL-001 to 033, TDEC and TOQ |
| SAD-001 to SAD-009 | `docs/solution/` | DRAFT; SAD-008 and SAD-009 committed in `44bb477` | As used in Tasks 4.1 to 4.6. SAD-003 §8.2 and §15 used for the AI enforcement points. |

**Limitations**
- BIZ-001, 002, 003 and 006, ARC-001 and 006, OPS-001 and 008, and the `validation/` reports were not re-inspected.
- Stakeholder needs are therefore traced through BP, BO and STK references in the inspected files only.
- The "Task 4.3 reconciliation report" is unavailable. The Task 4.4 reconciliation and corrections are inside SAD-005 Parts B to D.
- No stale duplicates were found. Each artefact exists once.

---

## 4. Evidence Classification Method

| Class | How it is applied here |
|---|---|
| **C** | AIB-001 to 010 and CON items (binding under HRD-001). OPS-005 rules with status CONFIRMED_BINDING restate them. The rule is C; how it is enforced is not designed. |
| **W** | OPS-005 ESTABLISHED_IN_WORKING_BASELINE; OPS-006 and ARC-004 decision structures (authorities PROPOSED); BIZ-007 assessments (W, but each AI use is PENDING_EXTERNAL_CONFIRMATION); BIZ-004 KPI definitions (supporting reference). |
| **A** | ASM items. |
| **G** | OPS-005 OPEN_RULE_QUESTION content; every "not established" parameter; KPI baselines (NOT_ESTABLISHED). |
| **D** | Open DEC and TDEC items; KPI targets (TO_BE_AGREED, DEC-009); AI approval (DEC-007, DEC-006). |
| **P** | This document's groupings, LBB placements, conceptual sequences and interpretations. |

- The source status is always shown next to the class.
- Under CLAUDE.md §7, OPS-005 BANK_SPECIFIC_POLICY rules are **placeholders**, because no bank is selected.

---

## 5. Business Rule and Policy Constraint Register

**Rows.** T5-R-nn corresponds to BR-0nn. These are document-local labels.

**Common to every row**
- Source: `docs/operations/OPS-005-business-rules.yaml`, 0.1.0, DRAFT (AUTH-026; accepted as working baseline under HRD-014).
- Approver, effective date and version are **G** for every rule.
- The proposed owner comes from OPS-005, where it is PROPOSED or NOT_ESTABLISHED.

**Column key**

| Column | Meaning |
|---|---|
| Class | Source class: LR = legal or regulatory (none occur); BP = bank-specific policy; PBR = proposed business rule; TC = technical control |
| Status | CB = CONFIRMED_BINDING; EWB = ESTABLISHED_IN_WORKING_BASELINE; ORQ = OPEN_RULE_QUESTION |
| Nature | DET = deterministic; HUM = human authority |

### 5.1 Gates and progression rules

| Row | Rule (statement **quoted**) | Class / status → evidence | Trigger → outcome (source) | Process / BC | INF | Nature | Unresolved (G/D) |
|---|---|---|---|---|---|---|---|
| T5-R-01 | "An application proceeds beyond the Initiate Application stage only if the applicant has passed basic product-eligibility pre-qualification." | BP / EWB → W (placeholder) | PRC-01.S03 → pass continues; not passed: E13 | PRC-01; BC-01.02 | INF-01 | DET (BD-16, no DR) | Criteria G (DEC-002, DEC-003); is a failure a DR-01 decision? D (TDEC-005) |
| T5-R-02 | "…only if every consent required to proceed has been recorded." | PBR / EWB → W | PRC-01.S02 → continue or E18 | PRC-01; BC-01.04 | INF-03 | DET | Which consents G (ASM-105 A, OQ-002, OQ-017); withdrawal G (TOQ-011); **no CTL** |
| T5-R-03 | "An application can be submitted only when every item of information and every document required at that point has been provided." | BP / EWB → W (placeholder) | PRC-02.S06 → accepted, or told what is missing | PRC-02; BC-01.03 | INF-02, 04 | DET | Lists G (OQ-002, OQ-004) |
| T5-R-18 | "…returns to a routing point before proceeding to the appropriate next stage." | PBR / EWB → W | PRC-09.S07 | PRC-09 | INF-12, 19 | DET | Routing criteria G (TOQ-001) |
| T5-R-19 | "…presented for an onboarding decision only when verification and assessment are complete and no exception is open." | PBR / EWB → W | Transition to PRC-10 → presented, or held | PRC-10, 13 | INF-07, 08, 10, 11, 12 | DET | — (CTL-012 is PROPOSED) |
| T5-R-22 | "An account is created and activated only after a recorded DR-01 approval and completion of every required check and approval, through the authorised workflow." | PBR / CB → **C** | PRC-11.S01 → released or not | PRC-11; BC-07.01, 07.02 | INF-13 | DET (BD-02) | Full release-condition list G; conditional activation D (DEC-012) |
| T5-R-29 | "The condition under which an application lapses before a decision … is not established." | BP / ORQ → **G** | PRC-13.S04 → P3 | PRC-13 | INF-15, 19 | DET | Period, notification, retention G (TOQ-007, OQ-011) |
| T5-R-34 | "…the affected applications are paused and are never approved without the check." | PBR / EWB → W (source: RSK-010 mitigation; TASM-007 caveat) | Check cannot complete → paused (E06) | PRC-05, 07, 19 | INF-19 | DET | Fallback content G (DEP-004, TOQ-003) |

### 5.2 Information quality and verification rules

| Row | Rule (quoted) | Class / status | Trigger → outcome | Process | INF | Nature | Unresolved |
|---|---|---|---|---|---|---|---|
| T5-R-04 | "…the document is accepted and flagged for manual review. The quality check never declines an application." | PBR / EWB → W | PRC-02.S05 override → E02, H10 | PRC-02 | INF-04 | DET then HUM (BD-15, no DR) | Quality criteria G; review placement contested (C-04 Part 4 finding); recording GAP (CTL-004) |
| T5-R-05 | "Every extracted field is checked by deterministic validation rules, and any extraction that is low-confidence or fails a rule is routed to a human verifier." | PBR / EWB → W | PRC-03.S02 → E03 | PRC-03 | INF-05 | DET | Field rules G; confidence level G ("set from pilot results") |
| T5-R-06 | "Policy-defined critical fields are verified by a person for every application, regardless of model confidence…" | PBR / EWB → W | PRC-03.S03 → DR-06 | PRC-03 | INF-04, 05 | HUM (DR-06) | Critical-field list G; recording path D (TDEC-008) |
| T5-R-07 | "Model confidence may route work … but is never proof of correctness or the sole basis for acceptance." | PBR / CB → **C** (AIB-004) | Any use of confidence | PRC-02, 03, 09 | INF-16 | DET | — |
| T5-R-08 | "A discrepancy … within policy tolerance does not need a human decision; a discrepancy outside tolerance is referred to a person…" | BP / EWB → W (placeholder) | PRC-04.S01 → DR-07 (E04) | PRC-04 | INF-02, 05, 06 | DET then HUM | Tolerances G; recording path D (TDEC-008) |
| T5-R-09 | "A verified identity result allows the application to proceed to due diligence; a failed, inconclusive or provider-referred result is routed to a person for review." | PBR / EWB → W | PRC-05.S03 → PRC-06, or E05 / H09 | PRC-05 | INF-07 | DET then HUM (BD-14, no DR) | Result categories G (OQ-007, OQ-013); conclusions G (TOQ-006); destination G (OQ-104); audit GAP (CTL-005) |

### 5.3 Due diligence, screening and risk rules

| Row | Rule (quoted) | Class / status | Trigger → outcome | Process | INF | Nature | Unresolved |
|---|---|---|---|---|---|---|---|
| T5-R-10 | "The due-diligence requirements … are those the bank's customer due-diligence policy sets for its assigned risk rating." | BP / EWB → W (placeholder) | PRC-06.S01 → requirements list in INF-08 | PRC-06 | INF-02, 07, 11 | DET | CDD policy G (ASM-007 A, OQ-002, OQ-017); the DD ↔ risk loop has no defined end (DEC-010) |
| T5-R-11 | "Whether an enhanced-measure case requires STK-007 or STK-008 authority instead of STK-005 is not established." | BP / ORQ → **G** | PRC-06.S04 | PRC-06 | INF-08 | HUM | Criteria G; authority D (TDEC-004) |
| T5-R-12 | "Every potential screening match is dispositioned by an authorised person before the application leaves the verification stage." | PBR / CB → **C** (AIB-003) | PRC-07.S02 → held until DR-03 | PRC-07 | INF-09 | HUM (DR-03) | Disposition categories G; AI evidence preparation D (DEC-006). **No match threshold is stated anywhere.** |
| T5-R-13 | "An application does not leave the verification stage while a financial-crime escalation on it is unresolved." | PBR / EWB → W | PRC-07.S05 → held at VS-04 | PRC-07 | INF-10 | DET hold | "Resolved" G (TOQ-005) |
| T5-R-14 | "The customer risk rating is the result of applying the bank's approved risk methodology to the recorded inputs." | BP / EWB → W (placeholder) | PRC-08.S01 → INF-11 | PRC-08 | INF-08, 10 | DET | Methodology G (ASM-007 A); ownership D (DEC-010). **No weights or scores exist.** |
| T5-R-15 | "The conditions under which a computed rating may be overridden are not established." | BP / ORQ → **G** | PRC-08.S04 | PRC-08 | INF-11 | HUM (DR-05) | Override rules G (DEC-010) |
| T5-R-23 | "Product eligibility is determined under the bank's product and policy rules, using the customer risk rating." | BP / ORQ → **G** | PRC-10.S01 → input to DR-01 | PRC-10 | INF-02, 11 | DET (BD-17, no DR) | Criteria G (DEC-003) |

### 5.4 Exception rules

| Row | Rule (quoted) | Class / status | Process | INF | Nature | Unresolved |
|---|---|---|---|---|---|---|
| T5-R-16 | "Every exception is assigned a category from an approved exception category list." | BP / ORQ → **G** | PRC-09.S01 | INF-12 | DET | Category list G (OQ-009); E01 to E20 is a working taxonomy only (TDEC-002 D) |
| T5-R-17 | "An exception is closed only by a person who records the outcome and rationale." | PBR / EWB → W | PRC-09.S06 | INF-12, 15 | HUM (DR-08) | Delegated authority G (OQ-009) |
| T5-R-30 | "Each exception category has a service level…; the service levels are not established." | BP / ORQ → **G** | PRC-13.S02, PRC-09 | INF-12, 19 | DET | SLAs G (OQ-009) |

### 5.5 Decision authority and AI-boundary rules

| Row | Rule (quoted) | Class / status | Process | INF | Nature | Unresolved |
|---|---|---|---|---|---|---|
| T5-R-20 | "The authority required to decide an application is determined from the approved approval matrix." | BP / ORQ → **G** | PRC-10.S02 | INF-22, 11 | DET lookup; HUM authority | **Matrix content D (DEC-005, OQ-005).** No approval limit or authority is invented. |
| T5-R-21 | "AI may recommend, summarise, extract, classify and draft, but may not approve, decline or make any final onboarding decision." | PBR / CB → **C** (AIB-001) | PRC-10 | INF-16 | — | — |
| T5-R-25 | "Deterministic rules and bank policy take precedence over any AI output; where they conflict, the rule prevails and the case is routed to a person." | PBR / CB → **C** (AIB-006) | PRC-03, 04, 08, 09 | INF-16, 17 | DET precedence | — |
| T5-R-26 | "Customer-supplied content is treated as untrusted data and never as instructions to AI components." | PBR / CB → **C** (AIB-008) | PRC-02, 03, 06, 09, 10 | INF-02, 04 | — | Isolation evidence G (EG-15). **This is not a consent rule.** |
| T5-R-27 | "…processing falls back to manual handling and controls are never skipped." | PBR / CB → **C** (AIB-009) | PRC-13, 16 | INF-21 | DET plus HUM (DR-12) | Fallback thresholds D (DEC-007, DEC-104); reinstatement G (TOQ-008) |
| T5-R-28 | "Every AI contribution is recorded with model or version identifier, inputs reference, output, timestamp and the human action taken on it." | PBR / CB → **C** (AIB-007) | 10 PRCs | INF-16 | DET | Retention G (OQ-011); step-level INF-16 outputs missing (LOCAL-Q-03) |
| T5-R-32 | "AI components have least-privilege, scoped and audited access and cannot write to systems of record directly; writes go through the deterministic workflow." | TC / CB → **C** (AIB-005) | PRC-11 | — | Technical control | Enforcement mechanism not designed |
| T5-R-35 | "A person exercising a decision right that AI assists records their own rationale, separate from the AI output." | PBR / EWB → W (RSK-002 mitigation) | 7 PRCs | INF-16 | HUM | "High-impact" undefined G |
| T5-R-36 | "Every material statement in an AI case summary cites its source evidence; uncited statements are flagged to the reviewer." | PBR / EWB → W (RSK-003 mitigation) | PRC-06, 09, 10 | INF-08, 12, 16 | DET check | — |

### 5.6 Communication, governance and retention rules

| Row | Rule (quoted) | Class / status | Process | INF | Unresolved |
|---|---|---|---|---|---|
| T5-R-24 | "Customer-facing communications use bank-approved templates; generated text is limited to approved content slots and validated before sending." | PBR / CB → **C** (AIB-010) | PRC-12, PRC-09 | INF-13, 14, 15, 19 | Templates and channels G (OQ-014, DEP-008); checks G; no template INF (CTL-017) |
| T5-R-31 | "A changed onboarding rule is used only after it has been approved by the authorised role and versioned." | PBR / EWB → W | PRC-15 | INF-17, 20 | Proposer G (TOQ-009); ownership D (DEC-103); BC-10.01 scope D (DEC-102); DR-10 path D (TDEC-008) |
| T5-R-33 | "Onboarding evidence, decision records and AI contribution records are retained for the period bank policy and applicable obligations require; the periods are not established." | BP / ORQ → **G** | PRC-06, 18 | INF-08, 13, 16 | **Periods G (OQ-011).** No period is invented. |

**Precedence relationships that are explicit in the sources**
- T5-R-25: rules over AI.
- T5-R-07: confidence is never proof.
- T5-R-22: release only after DR-01 approval and all checks.
- T5-R-12 and T5-R-13: VS-04 exit conditions.
- No precedence **among** business rules is stated. That is G.

**Rule counts by status**

| Status | Count | Rows |
|---|---|---|
| CB (C) | 10 | R-07, 12, 21, 22, 24 to 28, 32 |
| EWB (W) | 17 | — |
| ORQ (G) | 9 | R-11, 15, 16, 20, 23, 29, 30, 33, and R-01 criteria via DEC-002 and DEC-003 |

Note: R-01 is itself EWB, so the EWB and ORQ counts overlap by one row.

---

## 6. Analytics Requirement and Measure Register

**Source.** `docs/business/BIZ-004-business-objectives-and-kpi-catalogue.yaml`, 0.1.0, DRAFT, SUPPORTING_REFERENCE (HRD-001).

**Common to every KPI**
- Baseline: **NOT_ESTABLISHED (G)**.
- Target: **TO_BE_AGREED (D, DEC-009)**.
- Segment, population and time window are not defined beyond the formula: **G**.
- Data availability: **G** (DEP-002).
- Analytics are decision support only. **No KPI has decision authority.**

**Measurement rules stated in BIZ-004**
- **Balancing rule:** "Efficiency and speed KPIs (KPI-005, KPI-006, KPI-010, KPI-020) are always reported alongside quality and control KPIs (KPI-013, KPI-019, KPI-021, KPI-022) to prevent perverse incentives."
- **Who sets targets:** STK-002 proposes, STK-001 approves, and STK-007 concurs for KPI-019 to KPI-023.

**Column key.** "Type" is a P label. All KPIs are descriptive (P), except where marked "governance (source)".

### 6.1 KPI measures (BIZ-004)

| Row | KPI and name | Formula (quoted) | Unit / frequency | Business question (from BO) | Required INF (P mapping) | Notes and gaps |
|---|---|---|---|---|---|---|
| T5-AN-01 | KPI-001 Application completion rate | `submitted_applications / started_applications * 100` | % / weekly | BO-001 abandonment | INF-01, INF-19 | Source: channel analytics events. Channel D (DEC-004). |
| T5-AN-02 | KPI-002 Post-submission abandonment | `(withdrawn_applications + lapsed_applications) / submitted_applications * 100` | % / monthly | BO-001 | INF-19 | The lapse condition is G (T5-R-29), so the numerator is undefined. |
| T5-AN-03 | KPI-003 Onboarding CSAT | `sum(survey_scores) / count(survey_responses)` | score / monthly | BO-001 | None in INF-01 to 22 (G) | Survey instrument and response-rate threshold G (OQ-010) |
| T5-AN-04 | KPI-004 Status enquiries per application | `status_enquiry_contacts / submitted_applications` | / monthly | BO-001 | INF-19 | Source "contact-centre and CRM contact reason codes" assumes an XC-02 data path, which is G (§13 C-05) |
| T5-AN-05 | KPI-005 Manual handling time | `sum(active_handling_minutes) / count(decided_applications)` | min / monthly | BO-002 | INF-12, 19 (P) | No INF records effort (G). The source plans time-and-motion sampling. |
| T5-AN-06 | KPI-006 STP rate within policy boundary | `applications_without_discretionary_manual_intervention / decided_applications * 100` | % / weekly | BO-002 | INF-13, 19 | Note (quoted): "Mandatory approvals under DEC-005 are excluded … so that this KPI never rewards bypassing them". Depends on DEC-005. |
| T5-AN-07 | KPI-007 Decisions per FTE | `decided_applications / onboarding_operations_FTE` | / monthly | BO-002 | INF-13 | FTE data is outside INF (G) |
| T5-AN-08 | KPI-008 Recorded data accuracy | `correct_sampled_fields / total_sampled_fields * 100` | % / monthly | BO-003 | INF-02, INF-20 | Sampling of "systems of record" needs XC-01 / XC-02 access (G) |
| T5-AN-09 | KPI-009 Extraction field-level accuracy | `correctly_extracted_fields / total_extracted_fields * 100` | % / weekly | BO-003 | INF-05, 16 | Note: also supports model monitoring for AI-001. Ground truth comes from DR-06. |
| T5-AN-10 | KPI-010 End-to-end turnaround | "median and P90 of (activation_timestamp - submission_timestamp)" | hours / weekly | BO-004 | INF-14, 19 | Source "core banking activation events" assumes a result from XC-01. REL-037 result semantics are G (§13 C-05). Business vs calendar hours "to be agreed". |
| T5-AN-11 | KPI-011 Time to decision | "median and P90 of (decision_timestamp - submission_timestamp)" | hours / weekly | BO-004 | INF-13, 19 | — |
| T5-AN-12 | KPI-012 Approval-to-activation time | "median of (activation_timestamp - approval_timestamp)" | hours / weekly | BO-004 | INF-13, 14 | Same XC-01 caveat as KPI-010 |
| T5-AN-13 | KPI-013 First-time-right | `applications_without_rework_or_reinformation_request / decided_applications * 100` | % / weekly | BO-005 | INF-12, 15 | "Rework" is not defined (G) |
| T5-AN-14 | KPI-014 Information requests per application | `count(additional_information_requests) / submitted_applications` | / weekly | BO-005 | INF-15 | — |
| T5-AN-15 | KPI-015 Exception rate by category | `applications_with_exception[category] / submitted_applications * 100` | % / weekly (MONITOR) | BO-006 | INF-12 | Taxonomy G (OQ-009, T5-R-16) |
| T5-AN-16 | KPI-016 Exception resolution time | "median and P90 of (resolved_timestamp - created_timestamp)" | hours / weekly | BO-006 | INF-12 | — |
| T5-AN-17 | KPI-017 Exception SLA adherence | `exceptions_resolved_within_sla / exceptions_resolved * 100` | % / daily | BO-006 | INF-12 | Note (quoted): "Exception SLAs do not yet exist" (OQ-009). **Cannot be computed yet.** |
| T5-AN-18 | KPI-018 Backlog ageing | "count(open_exceptions) grouped by age_band" | count / daily | BO-006 | INF-12, 19 | Age bands G |
| T5-AN-19 | KPI-019 DD file completeness at approval | `approved_applications_with_complete_cdd_file / approved_applications * 100` | % / monthly | BO-007 | INF-08, 13 | "Complete" depends on the CDD policy (G, ASM-007) |
| T5-AN-20 | KPI-020 Screening alert review time | "median and P90 of (disposition_timestamp - alert_timestamp)" | hours / weekly | BO-007 | INF-09, 10 | Must be read with KPI-022. Alert timestamp comes from XC-04 (system A/G). |
| T5-AN-21 | KPI-021 Decision audit evidence completeness | `decisions_with_complete_audit_record / decided_applications * 100` | % / monthly | BO-007 | INF-13, 16, plus decision records | **Conflict (§13 C-02):** the definition includes "rules applied, AI contributions", but DR-06, 07, 10 and 11 have no path, and CTL-033 notes "full completeness unattainable" |
| T5-AN-22 | KPI-022 QA exception rate | `qa_cases_with_material_finding / qa_cases_sampled * 100` | % / monthly | BO-007 | INF-20 | Sampling method G (CTL-027) |
| T5-AN-23 | KPI-023 AI override and error rate (**governance, source**) | `overridden_or_corrected_ai_outputs / total_ai_outputs_reviewed * 100 (reported per AI-xxx)` | % / weekly (MONITOR) | BO-007 | INF-16, 20, 21 | Note: very low rates signal automation bias (RSK-002). Thresholds D (DEC-007). Feeds CTL-026. |
| T5-AN-24 | KPI-024 Status visibility coverage | `in_flight_applications_with_trackable_state / in_flight_applications * 100` | % / daily | BO-008 | INF-19 | The source says "workflow state store" as a **potential** source. No store is designed (G). |
| T5-AN-25 | KPI-025 MI latency | "median of (report_availability_timestamp - event_timestamp)" | hours / monthly | BO-008 | INF-18 | — |

### 6.2 Other decision-support analytics named in the sources (not KPIs)

| Row | Item | Source | Type | Decision supported | Status |
|---|---|---|---|---|---|
| T5-AN-26 | Operational performance measures computed from status and flow records | PRC-14.S01 → INF-18 | descriptive (P) | Resourcing decision by STK-002 (PRC-14.S04, a human) | W; baselines G (DEC-009, DEP-002) |
| T5-AN-27 | Bottleneck insight and volume forecasting | AI-009; PRC-14.S03 | predictive: the source says "forecast" | Management resourcing. "Forecasts are advisory". | W; PENDING (DEC-007). The source says conventional analytics first. |
| T5-AN-28 | AI performance assessment: accuracy, override, fairness, drift | INF-21; PRC-16.S02; CTL-024 | diagnostic (P) | DR-12 suspension by STK-010 | W; thresholds D (DEC-007, DEC-104) |
| T5-AN-29 | Override-rate signal | CTL-026 (BASELINE_MITIGATION) | diagnostic (P) | Oversight review | W with caveat; warning levels D |
| T5-AN-30 | Fairness monitoring | CTL-031 (BASELINE_MITIGATION); RSK-004 | diagnostic (P) | AI oversight | Protected characteristics G (PENDING_EXTERNAL_CONFIRMATION) |
| T5-AN-31 | Ageing and SLA breach monitoring | CTL-029 (PROPOSED); PRC-13.S02, S03 | descriptive (P) | Supervisor intervention (E17) | SLAs G |
| T5-AN-32 | Provider service monitoring | CTL-030 (BASELINE_MITIGATION); PRC-19 | descriptive (P) | STK-014 provider review | Service levels G (DEP-004) |
| T5-AN-33 | Audit-gap detection | CTL-033 (BASELINE_MITIGATION) | descriptive (P) | Assurance | Recording GAP |
| T5-AN-34 | QA sampling findings | PRC-17; INF-20; CTL-027 | descriptive (P) | Rule change (DR-10), remediation | Sampling G; scope D (DEC-102) |

**Candidate areas checked**

| Area | Covered by |
|---|---|
| Completion | KPI-001, 002 |
| Processing time | KPI-010, 011, 012 |
| Ageing | KPI-018, CTL-029 |
| Exceptions | KPI-015, 016, 017 |
| Rework | KPI-013, 014 |
| Screening | KPI-020 |
| Provider performance | CTL-030 |
| Quality | KPI-008, 019, 022 |
| AI quality | KPI-009, 023; INF-21 |
| **Verification-outcome distribution** | **No KPI exists (G).** Not invented. |
| **Screening referral rate** | **No KPI exists (G).** Not invented. |

---

## 7. AI Use-Case Register

**Source.** `docs/business/BIZ-007-ai-opportunity-assessment.yaml`, 0.1.0, DRAFT, WORKING_BASELINE. Process placement comes from OPS-002.

**Common to every row**
- Status: **PENDING_EXTERNAL_CONFIRMATION** (the assessment is W; approval is D under DEC-007, owner STK-010).
- Impact tier: "a PROPOSED internal indicator … not a regulatory classification".
- No model, provider or platform is selected.
- Every row is bound by AIB-005, AIB-007, AIB-008 and AIB-009, and executes through LBB-16 (P, VP-14).

### 7.1 Use cases

**T5-AI-01: AI-001 Document classification and data extraction**

| Field | Content |
|---|---|
| Process | PRC-03.S01 (VS-03, ACT-04) |
| Input and trust | INF-04, untrusted (AIB-008) |
| Output and nature | INF-05 values "each linked to its source location" (advisory) |
| Deterministic checks outside AI | Quoted: "Format and check-digit rules", "Date logic", "Cross-field consistency", "Mandatory-field completeness". Also BR-005. |
| Human authority | DR-06 STK-005, for every application (BR-006) |
| Failure and fallback | Misread, wrong type, "Fields fabricated by generative components", embedded instructions (RSK-016). Fallback: manual keying (SAD-003 §8.2, P). |
| Audit | "source image reference, extracted value, model or version, verifier identity, corrections and timestamps". DR-06 recording path D (TDEC-008). |
| Tier | MEDIUM |
| Open items | Accuracy thresholds "not yet defined" (G); DEC-011 D (personal data); DEC-008 D |

**T5-AI-02: AI-002 Document quality check at capture**

| Field | Content |
|---|---|
| Process | PRC-02.S05 (VS-02) |
| Input and trust | INF-04, untrusted |
| Output and nature | Quality feedback. "never declines an application". |
| Deterministic checks | "Accepted document type rules", "Expiry date rules" |
| Human authority | Applicant override, then manual review (BD-15, no DR) |
| Failure and fallback | False rejection; poor documents accepted; bias by document or device (RSK-004) |
| Audit | "Log quality results and customer override actions". CTL-004 recording GAP. |
| Tier | LOW |
| Open items | Note: "Not a fraud or authenticity control" |

**T5-AI-03: AI-003 Cross-source data consistency assistance**

| Field | Content |
|---|---|
| Process | PRC-04.S02 (VS-03) |
| Input and trust | INF-02 and INF-05, untrusted. The source also lists "Provider results" (INF-07), but **OPS-002 PRC-04 has no INF-07 input** (LOCAL-Q-04). |
| Output and nature | Normalisation and an explanation (explanatory) |
| Deterministic checks | "Exact-match rules for critical identifiers", "Policy tolerance rules" |
| Human authority | DR-07: "The AI cannot accept a material discrepancy" |
| Failure and fallback | False match; noise |
| Audit | "compared values, the match result, rule or model version and the explanation" |
| Tier | MEDIUM |
| Open items | Tolerances G |

**T5-AI-04: AI-004 Screening alert evidence preparation**

| Field | Content |
|---|---|
| Process | PRC-07.S03, **only if DEC-006 permits** |
| Input and trust | INF-09, INF-02, and "Historical dispositions with rationale (subject to policy)" |
| Output and nature | Evidence summary **and** "suggest a review priority". "No disposition." |
| Deterministic checks | "Screening thresholds set by policy" (content G), "Mandatory review of all alerts", "Escalation rules" |
| Human authority | DR-03 STK-008 (AIB-003); DR-04 has AI role NONE |
| Failure and fallback | Omitted evidence; low priority on a true match; automation bias (RSK-002). Fallback: manual preparation (OPS-002). |
| Audit | "alert, AI summary and version, reviewer, disposition, rationale and timestamps" |
| Tier | **HIGH** |
| Open items | DEC-006 D; note "Proceeds only if STK-008 approves". **Prioritisation vs AIB-003 (§13 C-01).** |

**T5-AI-05: AI-005 Explainable risk factor summary**

| Field | Content |
|---|---|
| Process | PRC-08.S02 |
| Input and trust | INF-11 and the rule trace |
| Output and nature | Explanation (explanatory) |
| Deterministic checks | "Rating computed only by the approved rules methodology (DEC-010)"; "Automated consistency check between explanation and rule trace" (no CTL exists for this: P/G) |
| Human authority | DR-05 override STK-008 |
| Failure and fallback | Inconsistent explanation; implied causal claims. Fallback: rule trace only. |
| Audit | "rule trace, explanation and version, and any override with rationale" |
| Tier | MEDIUM |
| Open items | Note: ML rating "explicitly NOT proposed"; DEC-010 D |

**T5-AI-06: AI-006 Exception triage and routing recommendation**

| Field | Content |
|---|---|
| Process | PRC-09.S02 |
| Input and trust | INF-12 |
| Output and nature | Category, queue, priority and "next best action" (advisory) |
| Deterministic checks | "Mandatory routing rules take precedence (AIB-006)", "SLA timers" |
| Human authority | Supervisor re-route (REQ-022); DR-08 resolution |
| Failure and fallback | Misclassification; a high-risk exception sent to a low-priority queue |
| Audit | "recommendation, the routing applied and any re-routing" |
| Tier | MEDIUM |
| Open items | Taxonomy G (OQ-009); SLAs G |

**T5-AI-07: AI-007 Case summary for human reviewers**

| Field | Content |
|---|---|
| Process | PRC-06.S03, PRC-09.S04, PRC-10.S03 |
| Input and trust | INF-08, 10, 11, 12, plus documents (untrusted) |
| Output and nature | A source-cited summary. "No recommendation to approve or decline." |
| Deterministic checks | "Citation verification", "Completeness checklist from policy rules" (BR-036) |
| Human authority | DR-09, DR-08, DR-01. The reviewer has "direct access to all source evidence" (REQ-045). |
| Failure and fallback | Fabrication (RSK-003); omitted adverse information; manipulation (RSK-016). Fallback: reviewer works from the sources. |
| Audit | "Store the summary as shown, with model or version and source references" |
| Tier | **HIGH** |
| Open items | CTL-022 is a BASELINE_MITIGATION |

**T5-AI-08: AI-008 Customer guidance and communication drafting**

| Field | Content |
|---|---|
| Process | PRC-02.S03, PRC-12.S03 |
| Input and trust | Templates, INF-19, requirement rules |
| Output and nature | Draft content in approved slots only (draft) |
| Deterministic checks | "Template enforcement", "Prohibited-content checks", "No disclosure of screening or risk details" |
| Human authority | DR-11 template approval STK-002; "Messages are sampled" |
| Failure and fallback | Inaccurate promises; "Inadvertent disclosure of sensitive information". Fallback: templates without generated slots (P). |
| Audit | "messages sent, template version and generated content". CTL-018 recording GAP. |
| Tier | MEDIUM |
| Open items | DEP-008, OQ-014 G; no template INF |

**T5-AI-09: AI-009 Bottleneck insight and volume forecasting**

| Field | Content |
|---|---|
| Process | PRC-14.S03 |
| Input and trust | Workflow events (INF-18, 19) |
| Output and nature | Insight and forecasts (advisory) |
| Deterministic checks | "Not applicable — advisory only" |
| Human authority | "Management decides on resourcing" (STK-002) |
| Failure and fallback | Under-resourcing. Fallback: conventional reporting. |
| Audit | "forecast versions and actual outcomes" |
| Tier | LOW |
| Open items | "ML component is justified only if conventional analytics proves insufficient" |

### 7.2 Rejected and deferred uses (BIZ-007, quoted)

None of these is re-proposed here.

| Row | Use | Decision | Reason |
|---|---|---|---|
| T5-AI-X1 | "AI-based approval or decline of applications" | REJECTED | AIB-001, CON-003 |
| T5-AI-X2 | "AI-initiated account creation or activation" | REJECTED | AIB-002, AIB-005 |
| T5-AI-X3 | "Autonomous screening alert disposition" | REJECTED | AIB-003 |
| T5-AI-X4 | "ML-computed customer risk rating" | DEFERRED | DEC-010, DEC-007 |
| T5-AI-X5 | In-house document authenticity or forgery determination | DEFERRED | SCP-OUT-005 |

### 7.3 Activities where AI is deliberately absent (W)

- ACT-01: initiation.
- ACT-06: identity verification ("No new AI is proposed").
- ACT-12: account creation ("AI is deliberately excluded").
- DR-02, DR-04 and DR-10 to DR-13 have AI role NONE.

### 7.4 Questions that apply to all AI use cases

| Topic | Status |
|---|---|
| Privacy | DEC-011 D for INF-02, 04, 05, 07 processing; RSK-017 |
| Training on customer data | The RSK-006 mitigation text is not a control (A/P) |
| Bias | RSK-004; CTL-031 criteria G |
| Explainability | AI-003 and AI-005 reproducibility and faithfulness requirements (W) |
| Model risk | OQ-006 G; DEP-005 G; XC-06 existence G |
| Reinstatement after suspension | TOQ-008 G |
| Retention of AI records | OQ-011 G |

---

## 8. Integrated Decision Interaction Framework

### 8.1 Responsibilities by layer

| Layer | Responsibility (source) | May not | LBB (P) |
|---|---|---|---|
| 1. Deterministic rules and approved policy | Evaluate gates, checks, ratings, eligibility, authority lookup, release conditions. Precedence over AI (BR-025, C). | Invent content. All content is G or D (§5). | LBB-04; LBB-11 gates; LBB-09 release |
| 2. Analytics and evidence | Measure, monitor and inform governance and resourcing (BIZ-004, PRC-14, PRC-16, CTL-024 to 026) | Decide any application. No KPI has authority. | LBB-13, LBB-14 (assessment), LBB-15 |
| 3. AI assistance | Extract, classify, explain, summarise, triage-recommend, draft, forecast (AIB-001) | Approve, decline, disposition, escalate, activate, write to a system of record, override a rule (AIB-001 to 003, 005, 006) | Inside LBB-01, 02, 03, 06, 07, 10, 13, through LBB-16 (P) |
| 4. Authorised human decisions | DR-01 to DR-13 (ARC-004; authorities PROPOSED) | — | LBB-06, LBB-08, LBB-07; governance roles |
| 5. Workflow progression and establishment control | Stage gates (BR-019), holds (BR-012, 013, 034), release (BR-022, BD-02), requests to XC-01 and XC-02 | Release without DR-01 approval and all checks | LBB-11, LBB-09 |

### 8.2 Decision-point framework

**Basis.** Every row is OPS-006 (W). Outcomes are quoted from OPS-006. The order of rows follows the VS stages and is not a sequencing claim.

| BD | Trigger | Evidence (INF) | Rules | Analytics | AI (limitation) | Human authority | Outcomes (source) | Gate and downstream | Recording | Failure and fallback |
|---|---|---|---|---|---|---|---|---|---|---|
| BD-16 | PRC-01.S03 (VS-01) | INF-01 | BR-001 | — | NONE | No DR. Is it DR-01? D (TDEC-005, TDEC-007) | Pass / Not passed | E13 end | NOT_MODELLED | — |
| BD-15 | Override-flagged document | INF-04 | BR-004 | — | NONE (AI-002 raised the warning) | No DR. STK-005 proposed (H10). TDEC-007. | Accepted / Replacement requested | E02, E01 | NOT_MODELLED | Placement contested (Part 4 C-04) |
| BD-06 | PRC-03.S03 (VS-03) | INF-04, 05 | BR-005, 006, 007, 035 | KPI-009 | ADVISORY AI-001; confidence routes only | DR-06 STK-005 | Accepted (as extracted or corrected) / Cannot be verified | REL-007 to validation | NOT_MODELLED (TDEC-008) | E03; AI fallback (BR-027) |
| BD-07 | PRC-04.S03 | INF-06, 02, 05 | BR-008, 025, 035 | — | ADVISORY AI-003; cannot accept | DR-07 STK-005 | Accepted / Rejected | Rejected → exception | NOT_MODELLED | E04 |
| BD-14 | PRC-05.S04 (VS-04) | INF-07 | BR-009 | — | NONE (ACT-06) | No DR. STK-005 proposed (H09). | **Not established** | Destination G (OQ-104) | NOT_MODELLED (CTL-005 GAP) | E05; provider pause E06 / BR-034 |
| BD-09 | PRC-06.S04 | INF-08, 07, 11 | BR-010, 011, 035, 036 | KPI-019 | ADVISORY AI-007; context only | DR-09 STK-005. Enhanced cases D (TDEC-004). | Satisfied / Further evidence needed / Other outcomes | Feeds rating and decision | REL-064 | E09 |
| BD-03 | PRC-07.S04 | INF-09, 02 | BR-012, 035 | KPI-020 | ADVISORY AI-004, **only if DEC-006 permits** | DR-03 STK-008 | Dispositioned (categories not established) / Escalation considered | Held at VS-04 until all dispositioned | REL-065 | E07 |
| BD-04 | PRC-07.S05 | INF-10 | BR-013 | — | NONE | DR-04 STK-008 | Escalate / Do not escalate | Escalate → XC-05 (REL-017, one-way); **hold with no release (TOQ-005)** | REL-066 | E08 |
| BD-05 | PRC-08.S04 | INF-11, 08, 10 | BR-014, 015, 035 | — | ADVISORY AI-005; never changes the rating | DR-05 STK-008 | Rating stands / Overridden | Rating → DD and eligibility | REL-067 | E10 |
| BD-08 | PRC-09.S06 (VS-05) | INF-12, 15 | BR-016, 017, 018, 035, 036 | KPI-015 to 018 | ADVISORY AI-006, AI-007 | DR-08 STK-005. Delegation G (OQ-009). | Resolved (outcome categories not established) / Information requested | Return to routing point (TOQ-001) | REL-068 | E17 |
| BD-17 | PRC-10.S01 (VS-06) | INF-11, 02 | BR-023 | — | NONE | No DR (TDEC-007) | Eligible / not eligible | Input to BD-01 | NOT_MODELLED | — |
| BD-01 | PRC-10.S04 | INF-08, 10, 11, 22 | BR-019, 020, 021, 023, 035, 036 | KPI-011 | ADVISORY AI-007; context only | DR-01 STK-006. **Matrix D (DEC-005).** Higher authority for elevated risk G. | Approve / Decline / Refer | Approve → BD-02; Decline → PRC-12; Refer → G (OQ-104) | REL-070 | E12 |
| BD-02 | PRC-11.S01 (VS-07) | INF-13 | BR-022, 032 | KPI-012 | **NONE** | DR-02 STK-002 (standing authorisation; no per-application human step) | Released / Not released | Released → REL-037 and REL-038 (unordered, G) | REL-071 | E14 hold at VS-07; partial establishment G |
| BD-10 | PRC-15.S03 | INF-17, 20 | BR-031 | KPI-022 via QA | NONE | DR-10 STK-007 (DEC-103) | Approved / Rejected | Rule release | NOT_MODELLED (TDEC-008) | — |
| BD-11 | PRC-12 (governance) | No template INF | BR-024 | — | NONE (slots only at send) | DR-11 STK-002 | Approved / Not approved | Template use | NOT_MODELLED | E19 |
| BD-12 | PRC-16.S03 | INF-16, 21 | BR-027, 028 | KPI-023, INF-21 | NONE: "AI does not assess or suspend itself" | DR-12 STK-010 (STK-002 operational) | Suspend / Continue | Manual fallback (PRC-13.S05; no REL) | REL-072 | TOQ-008 |
| BD-13 | PRC-10 precondition | INF-22 | BR-020 | — | NONE | DR-13 STK-002 | Approved / Not approved | Matrix use | REL-069 | DEC-005 |

### 8.3 Conceptual hand-off pattern (P, not a source sequence)

For each consequential decision point the pattern is:

1. Deterministic rules evaluate (layer 1).
2. AI, where permitted, prepares advisory context, and its contribution is recorded (layers 3 and AIB-007).
3. An authorised human decides, records their own rationale (BR-035), and the decision is recorded under REQ-036 where a recording path exists.
4. A workflow gate checks the recorded outcomes before progression (layer 5).
5. Analytics observe outcomes after the fact (layer 2) and feed **governance** decisions (DR-10, DR-12), never the case itself.

---

## 9. Decision-Rights and Human-Oversight Matrix

**Source.** ARC-004 `decision_rights`. All authorities are PROPOSED. Owners D (DEC-101). Approval matrix D (DEC-005). In the controls column, ER = ESTABLISHED_REQUIREMENT and BM = BASELINE_MITIGATION (OPS-007).

| DR | Decision | Type | Authority (proposed) | AI role | Oversight controls (OPS-007 status) | Open items |
|---|---|---|---|---|---|---|
| DR-01 | Approve, decline or refer | OPERATIONAL | STK-006 | ADVISORY | CTL-013 (ER), CTL-012 (PROPOSED), CTL-023 (BM) | DEC-005, OQ-104, OQ-005 |
| DR-02 | Release for activation | OPERATIONAL | STK-002 (standing authorisation) | NONE | CTL-015 (ER) | DEC-012; release list G |
| DR-03 | Disposition a screening match | OPERATIONAL | STK-008 | ADVISORY | CTL-008 (ER) | DEC-006; categories G |
| DR-04 | Escalate to financial crime | OPERATIONAL | STK-008 | NONE | CTL-009 (ER) | TOQ-005 |
| DR-05 | Override the risk rating | OPERATIONAL | STK-008 | ADVISORY | CTL-010 (ER) | DEC-010 |
| DR-06 | Accept critical extracted fields | OPERATIONAL | STK-005 | ADVISORY | CTL-002 (ER, PROPOSED_PATH) | TDEC-008 |
| DR-07 | Accept or reject a discrepancy | OPERATIONAL | STK-005 | ADVISORY | CTL-003 (ER, PROPOSED_PATH) | TDEC-008 |
| DR-08 | Resolve an exception | OPERATIONAL | STK-005 | ADVISORY | CTL-011 (ER) | OQ-009; N-07 (E14) |
| DR-09 | Due diligence satisfied | OPERATIONAL | STK-005 | ADVISORY | CTL-007 (ER) | TDEC-004 |
| DR-10 | Rule change approval | GOVERNANCE | STK-007 | NONE | CTL-016 (ER, PROPOSED_PATH) | DEC-103, TDEC-008 |
| DR-11 | Template approval | GOVERNANCE | STK-002 | NONE | CTL-017 (ER, PROPOSED_PATH) | TDEC-008 |
| DR-12 | Suspend AI and fall back | GOVERNANCE | STK-010 | NONE | CTL-024, 025 (ER); CTL-026 (BM) | DEC-104, TOQ-008 |
| DR-13 | Approval matrix approval | GOVERNANCE | STK-002 | NONE | CTL-014 (ER) | DEC-005 |
| — (BD-14 to 17) | Identity-referral review, flagged document, pre-qualification, eligibility | — | No DR | NONE | CTL-005, CTL-004 (GAP) | TDEC-007 D |

**Cross-cutting oversight**
- CTL-023 (BM): "real, not nominal" oversight.
- KPI-023 and CTL-026 automation-bias signal.
- BR-035: reviewer's own rationale.
- BR-036: citations.

---

## 10. Traceability Matrix

All mappings are evidenced in the cited sources unless marked P.

| Item | REQ | BP / BO | PRC / BD | BC | INF | SOL | LBB (P) | REL | AIB | Open items |
|---|---|---|---|---|---|---|---|---|---|---|
| R-01 to R-03 (intake gates) | REQ-002, 003, 004 | BP-001 / BO-001 | PRC-01, 02 / BD-16 | BC-01.02, 01.04, 01.03 | INF-01, 02, 03, 04 | SOL-02, 03, 01 | LBB-04, 01 | (REL-077 dependency only) | — | DEC-002, 003, ASM-105, OQ-002, 004 |
| R-04 to R-09 (quality, verification) | REQ-005 to 012 | BP-003, 004 / BO-003, 005 | PRC-02 to 05 / BD-06, 07, 14, 15 | BC-02.01 to 02.03, 03.01 | INF-04 to 07 | SOL-05 to 09 | LBB-01 to 05 | REL-011 | AIB-004, 006, 008 | TDEC-008, OQ-104, TOQ-006 |
| R-10 to R-15 (DD, screening, risk) | REQ-013 to 019 | BP-006 / BO-007 | PRC-06 to 08 / BD-03, 04, 05, 09 | BC-03.02 to 04.03 | INF-07 to 11 | SOL-07, 10, 12 | LBB-04, 06, 08 | REL-014, 017 | AIB-003, 006 | DEC-006, 010, ASM-007, TDEC-004, TOQ-005 |
| R-16 to R-18, R-30 (exceptions) | REQ-020 to 025 | BP-005 / BO-006 | PRC-09, 13 / BD-08 | BC-05.01 to 05.05 | INF-12, 15, 19 | SOL-07, 11, 14 | LBB-04, 07, 10 | — | AIB-004, 010 | OQ-009, TDEC-002, TOQ-001 |
| R-19 to R-23 (decision, release) | REQ-014, 026 to 030 | BP-002 / BO-004, 007 | PRC-10, 11 / BD-01, 02, 13, 17 | BC-06.01 to 07.02 | INF-11, 13, 14, 22 | SOL-02, 07, 12, 13 | LBB-04, 08, 09, 11 | REL-037, 038, 079 | AIB-001, 002, 005 | DEC-005, 012, 003, OQ-104 |
| R-24 to R-28, R-32, R-35, R-36 (AI boundary) | REQ-031, 035, 037 to 040, 045 | BO-007 | All AI steps / BD-12 | BC-10.02, 10.03 | INF-16, 21 | SOL-16, 18 | LBB-12, 14, 16 | REL-076 (dependency only) | AIB-001 to 010 | DEC-007, 104, OQ-006, TOQ-008 |
| R-31, R-33 (governance, retention) | REQ-041, 035, 036 | BO-007 | PRC-15, 18 / BD-10 | BC-10.01, 10.02 | INF-17, 20, 08, 13, 16 | SOL-07, 16 | LBB-04, 12 | REL-078 (dependency only; INF unnamed) | — | DEC-103, OQ-011 |
| AI-001 to 009 | per §7 | per BIZ-007 | §7 PRC steps | via CAP and ARC-006 (not re-inspected: G) | §7 | SOL-04, 05, 06, 08, 10, 11, 14, 17 | §7 | none (no AI path to any XC) | AIB-001 to 010 | DEC-007, 006, 011 |
| KPI-001 to 025 | REQ-044 | BO-001 to 008 | PRC-14 | BC-09.02 to 09.04 | §6 (P mapping) | SOL-17 | LBB-13 | (KPI-004, 008, 010, 012, 020 imply XC data: G) | — | DEC-009, DEP-002 |

**Not mapped (G)**
- KPI-003: no INF exists for survey data.
- The AI-001 to 009 → BC link: BIZ-007 cites CAP-nnn, and the CAP → BC crosswalk is in ARC-006, which was not re-inspected.
- Stakeholder needs beyond the STK roles cited.

---

## 11. Security, Privacy, Governance and Operational Considerations

| Topic | Finding | Status |
|---|---|---|
| Untrusted content | BR-026 / AIB-008 apply to every AI step that reads INF-02 or INF-04. Isolation evidence G (EG-15). **Not a consent control.** | C / G |
| Least privilege, no SoR write | BR-032 (TC) / AIB-005. Enforcement not designed. AI role NONE at BD-02. | C |
| Consent | BR-002 is a gate with no control and no audit path. Withdrawal G. | W / G |
| Disclosure | AI-008 control: "No disclosure of screening or risk details". Escalation disclosure to the applicant G. | W / G |
| Audit | Scope is AIB-007 + REQ-036 + specific process records. DR-06, 07, 10 and 11 paths D (TDEC-008). CTL-005 GAP. KPI-021 conflict (§13 C-02). | C / W / D / G |
| Retention and residency | BR-033 ORQ; OQ-011 G; DEC-011 D. Personal-data AI processing (AI-001, 003, 007) depends on DEC-011. | G / D |
| Bias and fairness | RSK-004 on AI-002 to 007; CTL-031 criteria G | W / G |
| Model risk | OQ-006, DEP-005, XC-06 existence G; DEC-007, DEC-104 D | G / D |
| Operations | Provider pause (BR-034); AI fallback (BR-027); no SLA, NFR, volume or RTO (OQ-008, OQ-009, TDEC-002) | W / G |
| Regulation | No obligation identified (OQ-002, OQ-017, DEP-006). **No compliance is claimed.** | G |

---

## 12. Assumptions (A), Information Gaps (G), Decisions (D) and Local Proposals (P)

| Class | Items (verified status) |
|---|---|
| **A** | ASM-003, 004, 005, 006 (systems and providers); ASM-007 (CDD policy and methodology expressible as rules); ASM-013 (e-consent); ASM-105 (consent recording); ASM-001, 002, 010 (segment, product, channel; provisional); TASM-007 (mitigations treated as rules); ARC-005 sensitivity hypotheses |
| **G** | Rule content for BR-011, 015, 016, 020, 023, 029, 030, 033; all criteria, tolerances, categories and thresholds (§5); all KPI baselines; OQ-002, 005, 006, 008, 009, 011, 013, 014, 017, 104; TOQ-001, 003, 005, 006, 007, 008, 009, 011, 012; EG-1 to 16; DEP-001 to DEP-008 (all **OPEN**) |
| **D** (all **OPEN**) | DEC-002 (segment, STK-001); DEC-003 (product, STK-015); DEC-004 (channels, STK-002); DEC-005 (approval matrix, STK-002); DEC-006 (AI in alert review, STK-008); DEC-007 (AI risk appetite, STK-010); DEC-009 (KPI definitions and targets, STK-001); DEC-010 (methodology governance, STK-007); DEC-011 (residency, STK-012); DEC-012 (conditional activation, STK-007); DEC-013; DEC-101 to DEC-104; TDEC-002, 004, 005, 007, 008 |
| **P** (this document) | T5-R, T5-AN and T5-AI row groupings; the layer model in §8.1; the hand-off pattern in §8.3; INF mappings for KPIs; the "descriptive" and "diagnostic" analytics labels; LBB placements; the AI fallback descriptions taken from SAD-003 §8.2 |

---

## 13. Source Conflicts and Reconciliation Issues

None of these is reconciled here.

| # | Conflict | Positions | Treatment |
|---|---|---|---|
| C-01 | **AI-004 prioritisation vs AIB-003** | BIZ-007 AI-004: "…and suggest a review priority". AIB-003: "AI assistance is limited to evidence preparation, subject to DEC-006". | Whether prioritisation counts as "evidence preparation" is **D** (DEC-006, STK-008). Not assumed. |
| C-02 | **KPI-021 vs the recording scope** | KPI-021 counts a "complete audit record (inputs, rules applied, AI contributions…)". There are no paths for DR-06, 07, 10 and 11 (TDEC-008). CTL-033 gap note: "Full completeness unattainable". | The KPI is not computable as defined until TDEC-008 is decided |
| C-03 | **Brief wording vs AIB-001** | Brief: "approve or **reject** customers". AIB-001: "may not approve, **decline** or make any final onboarding decision". | Source wording used |
| C-04 | **Brief scope vs OQ-009** | Brief: "OQ-009 service levels/NFRs". Source: "What exception categories, ownership and SLAs exist today?" NFRs are G under EG-5 and OQ-008. | Source meaning used |
| C-05 | **KPI data sources vs Task 4.4 integration status** | KPI-004 (CRM codes), KPI-008 (systems of record), KPI-010 and 012 (core banking activation events), KPI-020 (screening case records) assume data from XC-01, 02 and 04. SAD-005 has result semantics and interfaces as G. | Data availability G. No exchange inferred. |
| C-06 | **AI-003 inputs vs OPS-002** | BIZ-007 lists "Provider results". OPS-002 PRC-04 has no INF-07 input (LOCAL-Q-04). | Reported |
| C-07 | **AI-005 control vs OPS-007** | BIZ-007 deterministic control "Automated consistency check between explanation and rule trace". No CTL covers it. | P / G for Task 6 |
| C-08 | **AI-008 auditability vs CTL-018** | BIZ-007 records the generated content. CTL-018 has a recording GAP ("no per-message validation record is modelled"). | Reported |
| C-09 | **Source-class labelling** | AIB restatements (BR-007, 021, 024 to 028) are classed PROPOSED_BUSINESS_RULE with status CONFIRMED_BINDING. BR-032 is TECHNICAL_CONTROL. | Status (C) used. The class label is noted for Task 6. |
| C-10 | **Brief "DEC-002 and DEC-003 product and customer-segment"** | DEC-002 = segment; DEC-003 = product | Order clarified only |
| C-11 | **Task 05 authorisation** | The brief cited AUTH-029. GOV-001 and CLAUDE.md excluded Task 05. | Resolved procedurally by HRD-019 and AUTH-032. CLAUDE.md §3 is still stale. |

---

## 14. Task 4.5 and Task 4.6 Carry-Forward Findings

Kept visible and unresolved.

| Item | Relevance to Task 5 |
|---|---|
| LOCAL-Q-01: INF-14 named on the request to XC-01 | KPI-010 and 012 timing semantics; BD-02 outcome |
| LOCAL-Q-03: missing INF-16 step outputs | BR-028, KPI-023, AI auditability |
| LOCAL-Q-04, 05, 06, 09: LBB attribution differences | AI-003 inputs (C-06); DR-04 and DR-05 output placement |
| LOCAL-Q-13: PRC-01 order vs TOQ-012 | BR-001 vs BR-002 order G |
| LOCAL-Q-14: XC-04 owner (STK-019 vs STK-008) | DR-03 and AI-004 governance owner |
| SAD-009 CF-01: SAD-008 LOCAL-Q-12 is wrong | Correction still pending |
| CF-02 to CF-08 | SAD-002, 003 and 004 wording fixes |
| CF-10 | Partly addressed: GOV-001 records HRD-018 and AUTH-031. README and CLAUDE.md listings still pending. |
| CF-11 | SAD-009 D5 density |
| IQ-01, IQ-09, IQ-11; N-07; QR-07; QR-11 | Unchanged |
| IRK-01 to IRK-06 | IRK-06 (no implicit IDV-before-screening gate) applies to the BD-03 / BD-14 framing |

---

## 15. Quality Review and Acceptance Checklist

| Check | Result |
|---|---|
| Material statements cite a source | Yes. Rules, decisions, KPIs and AI uses are quoted with IDs. |
| Identifiers and statuses preserved | Yes. BR, BD, KPI, AI and DR IDs and source statuses are verbatim. DEC, OQ and DEP statuses verified as OPEN or unanswered. |
| No A, G or P promoted | Yes. ORQ shown as G, targets as D, AI approval as D. |
| No invented policy, threshold, target, regulatory requirement or technology | Yes. None introduced. Where the source names one (for example "screening thresholds set by policy"), its content stays G. |
| Analytics are decision support only | Yes (§6, §8.1) |
| AI advisory only, no bypass | Yes. BD-02, 04, 10 to 17 have AI role NONE. The rejected uses are kept. |
| Establishment gated | Yes. BR-022 (C), BD-02. |
| No AI write to a system of record | Yes. BR-032 (C). |
| AIB-001 to AIB-010 consistent | Yes. One wording difference reported (C-03). |
| INF, SOL, LBB, REL, DEC, OQ and DEP spelling and status | Checked against the parsed sources |
| Task 4.4 dependencies not shown as exchanges | Yes. REL-076 to 079 shown as dependency only; C-05 raised. |
| Task 4.5 and 4.6 findings visible | Yes (§14) |
| Mermaid or rendering claims | None. This document contains no diagrams. |
| Repository and Git state during the analysis | Unchanged after commit `44bb477`. This file was written afterwards on the reviewer's separate instruction (HRD-020, AUTH-033). |

**Internal consistency.** §5 to §10 agree on IDs and statuses. The known tensions are recorded in §13, not hidden.

---

## 16. Task 6 Handover Recommendations

These are candidate inputs only. **Task 6 is not authorised** (AUTH-032 explicitly excludes it).

1. **Rule shells.** BR-001 to BR-036, each with trigger, outcome, source class, status, INF, PRC and owner, ready to structure. Nine rules need content before they can become executable (§5 ORQ rows).
2. **Decision points.** BD-01 to BD-17 with authority, AI role, outcomes, gates and recording paths. Before Task 6 can specify routing: DEC-005, TDEC-007, TDEC-005 and OQ-104.
3. **AI boundary contract inputs.** AIB-001 to 010; AI-001 to 009 inputs, outputs, controls and auditability fields. Before acceptance criteria can be specified: DEC-007, DEC-006, DEC-011 and the reliability thresholds (all G).
4. **Measure definitions.** KPI-001 to 025 formulas, units, frequencies and the balancing rule. Before targets or data contracts: DEC-009, DEP-002, OQ-009 and the C-05 data-source caveats.
5. **Recording requirements.** AIB-007 and REQ-036 fields; TDEC-008 for DR-06, 07, 10 and 11; CTL-005; LOCAL-Q-03.
6. **Holds and fallbacks.** BR-012, 013, 027, 034; E06, E14; TOQ-003, TOQ-005, DEC-012.
7. **Governance before Task 6.** A Task 06 AUTH entry; a CLAUDE.md §3 / §11 update; the SAD-008 correction (CF-01); review of C-01 and C-02.

---

## Conclusion

**Established from evidence.** These exist at W level or higher, with sources:
- the rule inventory (BR-001 to 036);
- the decision model (BD-01 to 17, DR-01 to 13);
- the KPI definitions (KPI-001 to 025);
- the AI use-case assessments (AI-001 to 009 and the rejected uses);
- the binding AI boundaries (AIB-001 to 010, C).

Together they form a coherent layered framework: rules over AI, AI advisory only, human decisions, a deterministic release gate.

**Still A, G, D or P.** Every content parameter: criteria, tolerances, categories, methodology, approval matrix, SLAs, retention, thresholds, baselines and targets. Also all AI approvals (DEC-007, DEC-006), the four BDs with no decision right, four recording paths, and all P groupings in this document.

**Material contradictions.**
- C-01: AI-004 prioritisation vs AIB-003.
- C-02: KPI-021 vs the recording scope.
- C-05: KPI data sources vs the XC integration gaps.
- C-06 to C-08: BIZ-007 vs OPS-002 and OPS-007 details.
- Brief wording differences: C-03, C-04, C-10.

**Internal consistency.** Consistent, with the tensions above disclosed and not reconciled.

> **Task 5 analysis is a learning output / working proposal only. It is not formal approval, an approved baseline, or authorization to modify repository artefacts or begin Task 6 implementation.**

---

## Governance Statement

| Item | Position |
|---|---|
| Status | Task 05 rules, analytics and AI decision framework: a learning output for review. DRAFT. |
| Authority for the analysis | AUTH-032 (decision HRD-019): Task 05 read-only learning analysis |
| Authority to save this file | Reviewer's instruction of 2026-11-30, recorded as HRD-020 and AUTH-033 in GOV-001 |
| Formal approval | Not obtained. Saving this file does not accept, validate or approve its content (README §3). |
| Repository changes for this file | This file (new) and the HRD-020 and AUTH-033 entries in GOV-001. Nothing else changed. Not staged, committed or pushed. |
| Technology, vendor, model, protocol, database or hosting selection | None |
| Rule content, thresholds, KPI targets, approval authorities | Not defined. All remain G or D. |
| Implementation | Not performed |
| Task 06 | Not authorised |

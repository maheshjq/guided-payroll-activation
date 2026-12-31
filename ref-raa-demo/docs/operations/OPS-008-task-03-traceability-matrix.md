# OPS-008 — Task 3 Traceability Matrix

| Attribute | Value |
|---|---|
| Document ID | OPS-008 |
| Version | 0.1.0 |
| Status | DRAFT — for human review. Not VALIDATED or APPROVED (README §3). |
| Date | 2026-11-18 |
| Authorisation | AUTH-026 (Task 03 Part 5), within the HRD-012 planning baseline |
| Format | Hand-written Markdown (HRD-012 condition 6) |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Required reviewers | STK-002, STK-007, STK-008, STK-010, STK-018 |
| Sources | BIZ-004, BIZ-005, BIZ-007, BIZ-008, ARC-002, ARC-003, ARC-004, ARC-005, ARC-007, OPS-002 to OPS-007, OPS-009 |

## 1. Purpose and method

This matrix connects the Task 01 and Task 02 business sources to the Task 03 processes, requirements, rules, decisions and controls. It traces relationships; it does not define new items. Every row names both ends by identifier, states what the relationship means, gives its evidence and classifies it:

| Classification | Meaning |
|---|---|
| **CONFIRMED** | Stated in an accepted Task 01 or Task 02 artifact (working baseline, HRD-001, HRD-011) or in a binding AI boundary. "Confirmed" means sourced in the accepted baseline; it is not formal approval. |
| **PROPOSED** | A Task 03 relationship with stated rationale. Needs human confirmation. |
| **UNRESOLVED** | A relationship that is needed but not established, or where the sources conflict. Nothing is assumed. |

The presence of an identifier in a field does not prove a relationship is correct. Section 4 therefore assesses KPI links on their substance rather than copying them. OPS-002 and OPS-003 are used as accepted under HRD-013, with the Part 4 findings as documented limitations (OPS-009 `part_4_review_findings`).

## 2. Business problems to objectives (CONFIRMED, BIZ-004)

| Problem | Objectives that address it |
|---|---|
| BP-001 | BO-001, BO-004 |
| BP-002 | BO-002, BO-004 |
| BP-003 | BO-002, BO-003 |
| BP-004 | BO-003, BO-005 |
| BP-005 | BO-004, BO-006 |
| BP-006 | BO-007 |
| BP-007 | BO-001, BO-008 |
| BP-008 | BO-002, BO-004, BO-008 |

## 3. Objectives to KPIs (CONFIRMED, BIZ-004)

| Objective | KPIs |
|---|---|
| BO-001 | KPI-001, KPI-002, KPI-003, KPI-004 |
| BO-002 | KPI-005, KPI-006, KPI-007 |
| BO-003 | KPI-008, KPI-009 |
| BO-004 | KPI-010, KPI-011, KPI-012 |
| BO-005 | KPI-013, KPI-014 |
| BO-006 | KPI-015, KPI-016, KPI-017, KPI-018 |
| BO-007 | KPI-019, KPI-020, KPI-021, KPI-022, KPI-023 |
| BO-008 | KPI-024, KPI-025 |

## 4. KPI to process: substantive assessment

The OPS-002 KPI fields were derived mechanically from ARC-002 capability links (Part 4 K-01 to K-09). This section assesses, for each KPI definition in BIZ-004, how each process actually relates to it. OPS-002 and ARC-002 are not changed; adopting this view is TDEC-009, and any ARC-002 change is Part 4 D-02.

Contribution types: **GENERATES** — the process produces the events or records the KPI counts; **INFLUENCES** — the process's performance moves the KPI; **MEASURES** — the process computes or reports the KPI.

| KPI | Definition (BIZ-004, abridged) | Process contributions | Class | OPS-002 derived links | Difference and reason |
|---|---|---|---|---|---|
| KPI-001 | Started applications that are submitted | PRC-01 GENERATES (start), PRC-02 GENERATES (submission) and INFLUENCES | PROPOSED | PRC-01, PRC-02 | Agrees |
| KPI-002 | Submitted applications withdrawn or lapsed before decision | PRC-13 GENERATES (S04 lapse and withdrawal); PRC-09 INFLUENCES (unanswered information requests); PRC-02 INFLUENCES (capture quality, BIZ-007 AI-002 lists KPI-002); PRC-12 INFLUENCES | PROPOSED | PRC-01, PRC-02, PRC-09 | Adds PRC-13 and PRC-12. PRC-01 is before submission, so it cannot generate post-submission abandonment (K-04) |
| KPI-003 | Post-onboarding survey satisfaction | PRC-12 INFLUENCES; all customer-facing processes INFLUENCE | UNRESOLVED | PRC-12 | No modelled process generates survey data (TOQ-013) |
| KPI-004 | Status enquiries per application | PRC-12 GENERATES (S05 enquiries); PRC-12 and PRC-13 INFLUENCE (status visibility, REQ-032); PRC-02 INFLUENCES (guidance, BC-01.05) | PROPOSED | PRC-02, PRC-12 | Adds PRC-13 |
| KPI-005 | Active staff effort per application | Human steps INFLUENCE and would GENERATE effort data: PRC-02 (flagged review), PRC-03, PRC-04, PRC-05 (S04), PRC-06, PRC-07, PRC-08, PRC-09, PRC-10; PRC-11 INFLUENCES (no re-keying, BC-07.01) | UNRESOLVED | PRC-03, PRC-09, PRC-11 | Adds every process with per-application human steps (K-06). How effort is captured is not modelled (TOQ-014) |
| KPI-006 | Decided applications with no manual intervention beyond policy-mandated human steps | PRC-13 MEASURES (stage flow); PRC-03, PRC-04, PRC-09 INFLUENCE | UNRESOLVED | PRC-13 | DR-01, DR-06 and DR-09 apply to every application, so the KPI is undefined until the mandatory steps are named (K-07; Q-04) |
| KPI-007 | Applications decided per operations FTE | PRC-10 GENERATES (decisions); PRC-14 MEASURES | PROPOSED | PRC-09, PRC-14 | Adds PRC-10; PRC-09 influences only. FTE data source not modelled (TOQ-014) |
| KPI-008 | Sampled system-of-record fields matching verified evidence | PRC-17 MEASURES (sampling); PRC-03 INFLUENCES (DR-06, BIZ-007 AI-001 lists KPI-008); PRC-04 INFLUENCES (DR-07); PRC-11 INFLUENCES (values written) | PROPOSED | PRC-02, PRC-04, PRC-17 | Adds PRC-03 (K-03; ARC-002 BC-02.02 omits KPI-008 although BIZ-007 lists it, G-04) and PRC-11 |
| KPI-009 | Extracted fields matching human-verified ground truth | PRC-03 GENERATES (verified values at S03 are the ground truth); PRC-16 MEASURES | PROPOSED | PRC-03, PRC-16 | Agrees |
| KPI-010 | Submission to activation, elapsed | PRC-02 GENERATES (submission time) and PRC-11 GENERATES (activation time); PRC-13 MEASURES; PRC-03 to PRC-10 INFLUENCE | PROPOSED | PRC-11, PRC-13 | Adds start event and the intermediate processes (K-05) |
| KPI-011 | Submission to decision, elapsed | PRC-02 and PRC-10 GENERATE (start and decision times); PRC-03 to PRC-09 INFLUENCE; PRC-19 INFLUENCES (provider availability) | PROPOSED | PRC-05, PRC-09, PRC-10, PRC-19 | Adds PRC-02, PRC-03, PRC-04, PRC-06, PRC-07, PRC-08 (K-05) |
| KPI-012 | Approval to activation, elapsed | PRC-10 GENERATES (S05 approval time); PRC-11 GENERATES (activation time) and INFLUENCES | PROPOSED | PRC-11 | Adds PRC-10 as the start event |
| KPI-013 | Decided applications with no rework loop or information request | PRC-09 GENERATES (exceptions and information requests); PRC-02 and PRC-04 INFLUENCE | PROPOSED | PRC-02, PRC-04 | Adds PRC-09 |
| KPI-014 | Information requests per application | PRC-09 GENERATES (S05); PRC-02 INFLUENCES (completeness and quality feedback); PRC-12 INFLUENCES (BIZ-007 AI-008 lists KPI-014) | PROPOSED | PRC-02 | Adds PRC-09 and PRC-12 (K-02; ARC-002 BC-08.03 omits KPI-014) |
| KPI-015 | Applications raising an exception, by category | PRC-09 GENERATES (S01 classification) | UNRESOLVED | PRC-09 | Agrees on process; the category list is not established (OQ-009; K-08; Q-05) |
| KPI-016 | Exception creation to resolution, by category | PRC-09 GENERATES (S01, S06) | PROPOSED | PRC-09 | Agrees |
| KPI-017 | Exceptions resolved within category SLA | PRC-09 GENERATES; PRC-13 MEASURES (S02 ageing) | UNRESOLVED | PRC-09, PRC-13 | Agrees on processes; service levels not established (OQ-009; K-08) |
| KPI-018 | Open exceptions by age band | PRC-13 GENERATES and MEASURES (S02); PRC-09 INFLUENCES (BIZ-007 AI-006 lists KPI-018) | PROPOSED | PRC-13 | Adds PRC-09 |
| KPI-019 | Approved applications with a complete due-diligence file | PRC-06 GENERATES (file and DR-09); PRC-10 is the measurement point (approval); PRC-05 and PRC-08 INFLUENCE; PRC-15 INFLUENCES (rules define required elements) | PROPOSED | PRC-05, PRC-06, PRC-08, PRC-15 | Adds PRC-10 as the measurement point |
| KPI-020 | Alert generation to human disposition, elapsed | PRC-07 GENERATES (S02, S04); PRC-19 INFLUENCES | PROPOSED | PRC-07, PRC-19 | Agrees |
| KPI-021 | Decided applications with a complete audit record | PRC-18 MEASURES; decision processes GENERATE records: PRC-03, PRC-04, PRC-06, PRC-07, PRC-08, PRC-09, PRC-10, PRC-11; AI-assisted steps GENERATE AI contribution records; PRC-01 GENERATES the consent record | UNRESOLVED | PRC-01, PRC-06, PRC-07, PRC-08, PRC-10, PRC-18 | Adds PRC-03, PRC-04, PRC-09, PRC-11. Full completeness is unattainable while DR-06, DR-07, DR-10 and DR-11 have no recording path (K-09; TDEC-008) |
| KPI-022 | QA-sampled cases with a material finding | PRC-17 GENERATES and MEASURES; PRC-06, PRC-07, PRC-08, PRC-09, PRC-10 INFLUENCE; PRC-15 INFLUENCES (rule corrections) | PROPOSED | PRC-06, PRC-07, PRC-08, PRC-09, PRC-15, PRC-17 | Adds PRC-10 |
| KPI-023 | Per AI opportunity: outputs overridden by reviewers, and found incorrect in QA | GENERATE override data: PRC-02 (AI-002, AI-008), PRC-03 (AI-001), PRC-04 (AI-003), PRC-06, PRC-09, PRC-10 (AI-007), PRC-07 (AI-004, only if DEC-006 permits), PRC-08 (AI-005), PRC-09 (AI-006), PRC-12 (AI-008), PRC-14 (AI-009); PRC-16 MEASURES; PRC-17 MEASURES (QA part) | PROPOSED | PRC-07, PRC-08, PRC-09, PRC-16 | Adds every process with an AI-assisted step (K-01) |
| KPI-024 | In-flight applications with stage, owner and age visible | PRC-13 GENERATES (status); PRC-14 MEASURES; PRC-12 uses status | PROPOSED | PRC-12, PRC-13, PRC-14 | Agrees |
| KPI-025 | Event to appearance in management reporting, elapsed | PRC-14 GENERATES and MEASURES; PRC-13 GENERATES the source events | PROPOSED | PRC-14 | Adds PRC-13 |

Summary: 8 KPIs keep the same processes as the derived links (KPI-001, KPI-003, KPI-009, KPI-015, KPI-016, KPI-017, KPI-020, KPI-024); 17 gain processes on the evidence above; 6 are classed UNRESOLVED (KPI-003, KPI-005, KPI-006, KPI-015, KPI-017, and KPI-021 in part). One derived link is not supported: PRC-01 to KPI-002 (K-04). Baselines and targets remain open for every KPI (DEC-009).

## 5. Capabilities and value-stream stages to processes

Capability to process (CONFIRMED, ARC-007 `realises`): PRC-01 BC-01.01, BC-01.02, BC-01.04 · PRC-02 BC-01.03, BC-01.05, BC-02.01 · PRC-03 BC-02.02 · PRC-04 BC-02.03 · PRC-05 BC-03.01 · PRC-06 BC-03.02, BC-02.04 · PRC-07 BC-03.03, BC-03.04, BC-03.05 · PRC-08 BC-04.01, BC-04.02, BC-04.03 · PRC-09 BC-05.01 to BC-05.04, BC-08.03 · PRC-10 BC-06.01 to BC-06.03 · PRC-11 BC-07.01, BC-07.02 · PRC-12 BC-08.01, BC-08.02 · PRC-13 BC-09.01, BC-02.05, BC-05.05 · PRC-14 BC-09.02 to BC-09.04 · PRC-15 BC-10.01 · PRC-16 BC-10.03 · PRC-17 BC-10.04 · PRC-18 BC-10.02 · PRC-19 BC-10.05. Provisional capabilities (DEC-102): BC-01.04, BC-10.01, BC-10.03, BC-10.04, BC-10.05.

Value-stream stage to principal processes (PROPOSED, from ARC-003 entry and exit criteria and OPS-002 steps): VS-01 PRC-01 · VS-02 PRC-02 · VS-03 PRC-03, PRC-04 · VS-04 PRC-05, PRC-06, PRC-07, PRC-08 · VS-05 PRC-09 · VS-06 PRC-10 · VS-07 PRC-11 · VS-08 PRC-12 · cross-cutting PRC-13 to PRC-19. OPS-002 lists more stages for some processes because they are derived from capability links (for example PRC-06 shows VS-02 and VS-03 through BC-02.04; Part 4 C-11).

Handover note (C-02): ARC-005 REL-004 carries the consent record (INF-03) from BC-01.04 to evidence management BC-02.04, which ARC-007 assigns to PRC-06. OPS-002 records the target as PRC-02; this matrix traces it to PRC-06. OPS-002 is unchanged (D-06).

## 6. Requirements trace

All requirements are PROPOSED. Their sources are in OPS-004; the relationship class here is CONFIRMED where the requirement restates an accepted source (basis BINDING or ESTABLISHED) and PROPOSED otherwise. No requirement has basis TASK_03_PROPOSAL, so every row is CONFIRMED in source and PROPOSED as a requirement.

| Requirement | Capabilities | Processes | KPIs | Rules | Decisions | Controls | Boundaries |
|---|---|---|---|---|---|---|---|
| REQ-001 | BC-01.01 | PRC-01 | KPI-001 | — | — | — | — |
| REQ-002 | BC-01.02 | PRC-01 | KPI-001 | BR-001 | BD-16 | — | AIB-006 |
| REQ-003 | BC-01.04 | PRC-01 | KPI-021 | BR-002 | — | — | — |
| REQ-004 | BC-01.03, BC-01.05 | PRC-02 | KPI-013, KPI-014 | BR-003 | — | — | — |
| REQ-005 | BC-02.01 | PRC-02 | KPI-002, KPI-013, KPI-014 | BR-004 | — | — | AIB-004, AIB-008 |
| REQ-006 | BC-02.01 | PRC-02 | KPI-013 | BR-004 | BD-15 | CTL-004 | — |
| REQ-007 | BC-02.02 | PRC-03 | KPI-009 | BR-005 | BD-06 | CTL-001 | AIB-007 |
| REQ-008 | BC-02.02 | PRC-03 | KPI-008, KPI-009 | BR-006 | BD-06 | CTL-002 | AIB-004 |
| REQ-009 | BC-02.02, BC-05.02 | PRC-03, PRC-09 | KPI-008 | BR-005, BR-007 | BD-06 | CTL-001 | AIB-004 |
| REQ-010 | BC-02.03 | PRC-04 | KPI-008, KPI-013 | BR-008 | BD-07 | CTL-003 | AIB-006 |
| REQ-011 | BC-03.01 | PRC-05 | KPI-011, KPI-019 | BR-009 | — | — | — |
| REQ-012 | BC-03.01 | PRC-05 | KPI-011 | BR-009 | BD-14 | CTL-005 | — |
| REQ-013 | BC-03.02 | PRC-06 | KPI-019, KPI-022 | BR-010, BR-011 | BD-09 | CTL-007 | AIB-006 |
| REQ-014 | BC-03.02, BC-02.04 | PRC-06, PRC-10 | KPI-019, KPI-021 | BR-019 | BD-09 | CTL-007, CTL-012 | AIB-001 |
| REQ-015 | BC-03.04 | PRC-07 | KPI-020, KPI-022 | BR-012 | BD-03 | CTL-008 | AIB-001, AIB-003 |
| REQ-016 | BC-03.05 | PRC-07 | KPI-021 | BR-013 | BD-04 | CTL-009 | AIB-003 |
| REQ-017 | BC-04.01 | PRC-08 | KPI-019, KPI-022 | BR-014 | BD-05 | — | AIB-006 |
| REQ-018 | BC-04.02 | PRC-08 | KPI-022, KPI-023 | BR-025 | BD-05 | — | AIB-006, AIB-007 |
| REQ-019 | BC-04.03 | PRC-08 | KPI-021, KPI-022 | BR-015 | BD-05 | CTL-010 | AIB-006 |
| REQ-020 | BC-05.01 | PRC-09 | KPI-015 | BR-016 | BD-08 | — | AIB-006 |
| REQ-021 | BC-05.03 | PRC-09 | KPI-016 | BR-017 | BD-08 | CTL-011 | AIB-001 |
| REQ-022 | BC-05.02 | PRC-09 | KPI-016, KPI-018 | BR-025 | BD-08 | — | AIB-004, AIB-006 |
| REQ-023 | BC-08.03 | PRC-09, PRC-02 | KPI-002, KPI-014 | BR-024 | BD-11 | CTL-018 | AIB-010 |
| REQ-024 | BC-09.01 | PRC-09 | KPI-013 | BR-018 | BD-08 | — | — |
| REQ-025 | BC-05.05 | PRC-13, PRC-09 | KPI-017, KPI-018 | BR-030 | — | CTL-029 | — |
| REQ-026 | BC-06.03 | PRC-10 | KPI-021 | BR-019 | BD-01 | CTL-012 | — |
| REQ-027 | BC-06.03 | PRC-10 | KPI-011, KPI-021 | BR-020, BR-021, BR-023, BR-035 | BD-01, BD-17 | CTL-013, CTL-023 | AIB-001 |
| REQ-028 | BC-06.02 | PRC-10 | KPI-021 | BR-020 | BD-13 | CTL-014 | AIB-001 |
| REQ-029 | BC-07.01, BC-07.02 | PRC-11 | KPI-010, KPI-012 | BR-022 | BD-02 | CTL-015 | AIB-002, AIB-005 |
| REQ-030 | BC-07.01 | PRC-11 | KPI-021 | BR-032 | BD-02 | CTL-032 | AIB-005 |
| REQ-031 | BC-08.02 | PRC-12 | KPI-003, KPI-004 | BR-024 | BD-11 | CTL-017, CTL-018 | AIB-010 |
| REQ-032 | BC-08.01 | PRC-12 | KPI-004 | — | — | — | — |
| REQ-033 | BC-09.01, BC-02.05 | PRC-13 | KPI-024 | — | — | — | — |
| REQ-034 | BC-09.01 | PRC-13 | KPI-002 | BR-029 | — | — | — |
| REQ-035 | BC-10.02 | PRC-18, PRC-16 | KPI-021, KPI-023 | BR-028, BR-033 | — | CTL-019 | AIB-007 |
| REQ-036 | BC-10.02 | PRC-18 | KPI-021 | BR-033, BR-035 | BD-01, BD-03 to BD-09 | CTL-023, CTL-028, CTL-033 | AIB-007 |
| REQ-037 | BC-10.01, BC-10.03 | PRC-03, PRC-04, PRC-08, PRC-09 | KPI-023 | BR-025 | — | CTL-020 | AIB-006 |
| REQ-038 | BC-02.01, BC-02.02 | PRC-02, PRC-03, PRC-06, PRC-09, PRC-10 | KPI-023 | BR-026 | — | CTL-021 | AIB-008 |
| REQ-039 | BC-10.03, BC-09.01 | PRC-13, PRC-16 | KPI-023 | BR-027 | BD-12 | CTL-025 | AIB-009 |
| REQ-040 | BC-10.03 | PRC-16 | KPI-009, KPI-023 | BR-027 | BD-12 | CTL-024, CTL-026 | AIB-007, AIB-009 |
| REQ-041 | BC-10.01 | PRC-15 | KPI-019, KPI-022 | BR-031 | BD-10 | CTL-016 | AIB-006 |
| REQ-042 | BC-10.04 | PRC-17 | KPI-008, KPI-022, KPI-023 | — | — | CTL-027 | — |
| REQ-043 | BC-10.05 | PRC-19, PRC-05, PRC-07 | KPI-011, KPI-020 | BR-034 | — | CTL-006, CTL-030 | — |
| REQ-044 | BC-09.02, BC-09.04 | PRC-14 | KPI-007, KPI-025 | — | — | — | AIB-001 |
| REQ-045 | BC-03.02, BC-05.03, BC-06.03 | PRC-06, PRC-09, PRC-10 | KPI-023 | BR-036 | BD-01, BD-08, BD-09 | CTL-022 | AIB-001, AIB-008 |

Requirements with no rule (REQ-001, REQ-032, REQ-033, REQ-042, REQ-044) state needs that are not conditional logic. Requirements with no control (REQ-001 to REQ-005, REQ-011, REQ-017, REQ-018, REQ-020, REQ-022, REQ-024, REQ-032 to REQ-034, REQ-044) are needs whose assurance is through the related decision or rule, or which are not control objectives.

## 7. Rules trace

| Rule | Status (OPS-005) | Requirements | Decisions | Processes | Relationship class |
|---|---|---|---|---|---|
| BR-001 | Established | REQ-002 | BD-16 | PRC-01 | CONFIRMED (ARC-003 VS-01) |
| BR-002 | Established | REQ-003 | — | PRC-01 | CONFIRMED (ARC-003 VS-01) |
| BR-003 | Established | REQ-004 | — | PRC-02 | CONFIRMED (ARC-003 VS-03 entry) |
| BR-004 | Established | REQ-005, REQ-006 | BD-15 | PRC-02 | CONFIRMED (BIZ-007 AI-002) |
| BR-005 | Established | REQ-007, REQ-009 | BD-06 | PRC-03 | CONFIRMED (BIZ-007 AI-001; RSK-001) |
| BR-006 | Established | REQ-008 | BD-06 | PRC-03 | CONFIRMED (BIZ-007 AI-001; DR-06) |
| BR-007 | Binding | REQ-009 | BD-06 | PRC-02, PRC-03, PRC-09 | CONFIRMED (AIB-004) |
| BR-008 | Established | REQ-010 | BD-07 | PRC-04 | CONFIRMED (DR-07) |
| BR-009 | Established | REQ-011, REQ-012 | BD-14 | PRC-05 | CONFIRMED (ACT-06) |
| BR-010 | Established | REQ-013 | BD-09 | PRC-06 | CONFIRMED (ARC-003 VS-04) |
| BR-011 | Open | REQ-013 | BD-09 | PRC-06 | UNRESOLVED (TDEC-004) |
| BR-012 | Binding | REQ-015 | BD-03 | PRC-07 | CONFIRMED (AIB-003) |
| BR-013 | Established | REQ-016 | BD-04 | PRC-07 | CONFIRMED (ARC-003 VS-04) |
| BR-014 | Established | REQ-017 | BD-05 | PRC-08 | CONFIRMED (SCP-IN-007) |
| BR-015 | Open | REQ-019 | BD-05 | PRC-08 | UNRESOLVED (DEC-010) |
| BR-016 | Open | REQ-020 | BD-08 | PRC-09 | UNRESOLVED (OQ-009) |
| BR-017 | Established | REQ-021 | BD-08 | PRC-09 | CONFIRMED (BIZ-007 AI-006) |
| BR-018 | Established | REQ-024 | BD-08 | PRC-09 | CONFIRMED (ARC-003 VS-05) |
| BR-019 | Established | REQ-014, REQ-026 | BD-01 | PRC-10, PRC-13 | CONFIRMED (ARC-003 VS-06) |
| BR-020 | Open | REQ-027, REQ-028 | BD-01, BD-13 | PRC-10 | UNRESOLVED (DEC-005) |
| BR-021 | Binding | REQ-027 | BD-01 | PRC-10 | CONFIRMED (AIB-001) |
| BR-022 | Binding | REQ-029 | BD-02 | PRC-11 | CONFIRMED (AIB-002; DR-02) |
| BR-023 | Open | REQ-027 | BD-01, BD-17 | PRC-10 | UNRESOLVED (DEC-003) |
| BR-024 | Binding | REQ-023, REQ-031 | BD-11 | PRC-09, PRC-12 | CONFIRMED (AIB-010) |
| BR-025 | Binding | REQ-018, REQ-022, REQ-037 | BD-07 | PRC-03, PRC-04, PRC-08, PRC-09 | CONFIRMED (AIB-006) |
| BR-026 | Binding | REQ-038 | — | PRC-02, PRC-03, PRC-06, PRC-09, PRC-10 | CONFIRMED (AIB-008) |
| BR-027 | Binding | REQ-039, REQ-040 | BD-12 | PRC-13, PRC-16 | CONFIRMED (AIB-009) |
| BR-028 | Binding | REQ-035 | BD-12 | All processes with AI-assisted steps | CONFIRMED (AIB-007) |
| BR-029 | Open | REQ-034 | — | PRC-13 | UNRESOLVED (TOQ-007) |
| BR-030 | Open | REQ-025 | — | PRC-09, PRC-13 | UNRESOLVED (OQ-009) |
| BR-031 | Established | REQ-041 | BD-10 | PRC-15 | CONFIRMED (DR-10) |
| BR-032 | Binding | REQ-030 | BD-02 | PRC-11 | CONFIRMED (AIB-005) |
| BR-033 | Open | REQ-035, REQ-036 | — | PRC-06, PRC-18 | UNRESOLVED (OQ-011) |
| BR-034 | Established | REQ-043 | — | PRC-05, PRC-07, PRC-19 | CONFIRMED (RSK-010 mitigation) |
| BR-035 | Established | REQ-027, REQ-036 | BD-01, BD-03, BD-05 to BD-09 | PRC-03, PRC-04, PRC-06 to PRC-10 | CONFIRMED (RSK-002 mitigation) |
| BR-036 | Established | REQ-045 | BD-01, BD-08, BD-09 | PRC-06, PRC-09, PRC-10 | CONFIRMED (RSK-003 mitigation) |

"Established" rules are sourced in the accepted baseline but are not confirmed bank policy (TASM-007).

## 8. Decisions trace

| Decision | Decision right (ARC-004) | Process step | Authority (PROPOSED) | AI role | Controls | Recording | Class |
|---|---|---|---|---|---|---|---|
| BD-01 | DR-01 | PRC-10.S04 | STK-006 | ADVISORY | CTL-012, CTL-013, CTL-022, CTL-023 | REL-070 | CONFIRMED |
| BD-02 | DR-02 | PRC-11.S01 | STK-002 | NONE | CTL-015, CTL-032 | REL-071 | CONFIRMED |
| BD-03 | DR-03 | PRC-07.S04 | STK-008 | ADVISORY | CTL-008, CTL-023 | REL-065 | CONFIRMED |
| BD-04 | DR-04 | PRC-07.S05 | STK-008 | NONE | CTL-009 | REL-066 | CONFIRMED |
| BD-05 | DR-05 | PRC-08.S04 | STK-008 | ADVISORY | CTL-010, CTL-020, CTL-023 | REL-067 | CONFIRMED |
| BD-06 | DR-06 | PRC-03.S03 | STK-005 | ADVISORY | CTL-001, CTL-002, CTL-023 | Proposed path (TDEC-008) | UNRESOLVED (recording) |
| BD-07 | DR-07 | PRC-04.S03 | STK-005 | ADVISORY | CTL-003, CTL-020, CTL-023 | Proposed path (TDEC-008) | UNRESOLVED (recording) |
| BD-08 | DR-08 | PRC-09.S06 | STK-005 | ADVISORY | CTL-011, CTL-022, CTL-023, CTL-029 | REL-068 | CONFIRMED |
| BD-09 | DR-09 | PRC-06.S04 | STK-005 | ADVISORY | CTL-007, CTL-022, CTL-023 | REL-064 | CONFIRMED |
| BD-10 | DR-10 | PRC-15.S03 | STK-007 | NONE | CTL-016 | Proposed path (TDEC-008) | UNRESOLVED (recording) |
| BD-11 | DR-11 | PRC-12 (governance) | STK-002 | NONE | CTL-017, CTL-018 | Proposed path (TDEC-008) | UNRESOLVED (recording) |
| BD-12 | DR-12 | PRC-16.S03 | STK-010 | NONE | CTL-024, CTL-025, CTL-026 | REL-072 | CONFIRMED |
| BD-13 | DR-13 | PRC-10 (governance) | STK-002 | NONE | CTL-014 | REL-069 | CONFIRMED |
| BD-14 | none | PRC-05.S04 | Not established | NONE | CTL-005 | Gap | UNRESOLVED (Q-01, TDEC-007) |
| BD-15 | none | Not modelled (C-04) | Not established | NONE | CTL-004 | Gap | UNRESOLVED (Q-01, TDEC-007) |
| BD-16 | none | PRC-01.S03 | Rule-applied | NONE | — | Gap | UNRESOLVED (TDEC-005, TDEC-007) |
| BD-17 | none | PRC-10.S01 | Rule-applied | NONE | CTL-012 | Gap | UNRESOLVED (TDEC-007) |

"CONFIRMED" here means the decision right, its proposed authority and its AI role are as ARC-004 states. The authorities themselves remain PROPOSED (DEC-101, OQ-005).

## 9. Controls trace

| Control | Status (OPS-007) | Risks | Requirements | Rules | Decisions | Recording | Class |
|---|---|---|---|---|---|---|---|
| CTL-001 | Baseline mitigation | RSK-001 | REQ-007, REQ-009 | BR-005, BR-007 | BD-06 | Gap | CONFIRMED |
| CTL-002 | Established requirement | RSK-001 | REQ-008 | BR-006 | BD-06 | Proposed path | CONFIRMED (control); PROPOSED (path) |
| CTL-003 | Established requirement | RSK-001 | REQ-010 | BR-008 | BD-07 | Proposed path | CONFIRMED (control); PROPOSED (path) |
| CTL-004 | Established requirement | RSK-001, RSK-012 | REQ-006 | BR-004 | BD-15 | Gap | CONFIRMED (control); UNRESOLVED (placement, C-04) |
| CTL-005 | Established requirement | RSK-012 | REQ-012 | BR-009 | BD-14 | Gap | CONFIRMED (control); UNRESOLVED (authority, Q-01) |
| CTL-006 | Baseline mitigation | RSK-010 | REQ-043 | BR-034 | — | Gap | CONFIRMED |
| CTL-007 | Established requirement | RSK-005, RSK-011 | REQ-013, REQ-014 | BR-010, BR-011 | BD-09 | REL-064 | CONFIRMED |
| CTL-008 | Established requirement | RSK-004, RSK-007 | REQ-015 | BR-012 | BD-03 | REL-065 | CONFIRMED |
| CTL-009 | Established requirement | RSK-007, RSK-012 | REQ-016 | BR-013 | BD-04 | REL-066 | CONFIRMED |
| CTL-010 | Established requirement | RSK-011 | REQ-019 | BR-015 | BD-05 | REL-067 | CONFIRMED |
| CTL-011 | Established requirement | RSK-007, RSK-011 | REQ-021 | BR-017 | BD-08 | REL-068 | CONFIRMED |
| CTL-012 | Proposed | RSK-011 | REQ-014, REQ-026 | BR-019 | BD-01, BD-17 | Gap | PROPOSED |
| CTL-013 | Established requirement | RSK-007, RSK-011 | REQ-027 | BR-020, BR-021 | BD-01 | REL-070 | CONFIRMED |
| CTL-014 | Established requirement | RSK-011 | REQ-028 | BR-020 | BD-13 | REL-069 | CONFIRMED |
| CTL-015 | Established requirement | RSK-007 | REQ-029 | BR-022 | BD-02 | REL-071 | CONFIRMED |
| CTL-016 | Established requirement | RSK-005 | REQ-041 | BR-031 | BD-10 | Proposed path | CONFIRMED (control); PROPOSED (path) |
| CTL-017 | Established requirement | RSK-003 | REQ-031 | BR-024 | BD-11 | Proposed path | CONFIRMED (control); PROPOSED (path) |
| CTL-018 | Established requirement | RSK-003, RSK-016 | REQ-023, REQ-031 | BR-024 | BD-11 | Gap | CONFIRMED |
| CTL-019 | Established requirement | RSK-007, RSK-011 | REQ-035 | BR-028 | — | REL-053 to REL-063 | CONFIRMED |
| CTL-020 | Established requirement | RSK-007, RSK-016 | REQ-037 | BR-025 | BD-05, BD-07 | Gap | CONFIRMED |
| CTL-021 | Established requirement | RSK-016 | REQ-038 | BR-026 | — | Gap | CONFIRMED |
| CTL-022 | Baseline mitigation | RSK-002, RSK-003 | REQ-045 | BR-036 | BD-01, BD-08, BD-09 | REL-053 to REL-063 | CONFIRMED |
| CTL-023 | Baseline mitigation | RSK-002 | REQ-027, REQ-036 | BR-035 | BD-01, BD-03, BD-05 to BD-09 | With each decision | CONFIRMED |
| CTL-024 | Established requirement | RSK-013 | REQ-040 | BR-027 | BD-12 | REL-072 | CONFIRMED |
| CTL-025 | Established requirement | RSK-013 | REQ-039 | BR-027 | BD-12 | Gap | CONFIRMED |
| CTL-026 | Baseline mitigation | RSK-002, RSK-013 | REQ-040 | — | BD-12 | REL-072 | CONFIRMED |
| CTL-027 | Baseline mitigation | RSK-001, RSK-002 | REQ-042 | — | — | Gap | CONFIRMED |
| CTL-028 | Proposed | RSK-011 | REQ-036 | — | — | REL-064 to REL-072 | PROPOSED |
| CTL-029 | Proposed | — | REQ-025 | BR-030 | BD-08 | Gap | PROPOSED |
| CTL-030 | Baseline mitigation | RSK-010 | REQ-043 | BR-034 | — | Gap | CONFIRMED |
| CTL-031 | Baseline mitigation | RSK-004 | — | — | — | Gap | CONFIRMED (mitigation); no requirement stated (OPS-004 not_stated) |
| CTL-032 | Baseline mitigation | RSK-007 | REQ-030 | BR-032 | BD-02 | Gap | CONFIRMED |
| CTL-033 | Baseline mitigation | RSK-011 | REQ-036 | — | — | Gap | CONFIRMED |

"CONFIRMED" means the control is required or listed as a mitigation in the accepted baseline; it does not mean the control is designed, implemented or sufficient (TRSK-008). BIZ-005 risks not addressed by any control: RSK-006, RSK-017 (data protection and residency, OPS-004 not_stated), RSK-008, RSK-009, RSK-014, RSK-015 (programme and delivery risks outside operational control).

## 10. AI boundaries to requirements, rules and controls (CONFIRMED, BIZ-008, binding under HRD-001)

| Boundary | Requirements | Rules | Controls | Decisions where it applies |
|---|---|---|---|---|
| AIB-001 | REQ-014, REQ-015, REQ-021, REQ-027, REQ-028, REQ-044, REQ-045 | BR-021 | CTL-013, CTL-022, CTL-023 | BD-01, BD-08, BD-09, BD-13 |
| AIB-002 | REQ-029 | BR-022 | CTL-015 | BD-02 |
| AIB-003 | REQ-015, REQ-016 | BR-012 | CTL-008, CTL-009 | BD-03, BD-04 |
| AIB-004 | REQ-005, REQ-008, REQ-009, REQ-022 | BR-007 | CTL-001 | BD-06 |
| AIB-005 | REQ-029, REQ-030 | BR-032 | CTL-032 | BD-02 |
| AIB-006 | REQ-002, REQ-010, REQ-013, REQ-017 to REQ-020, REQ-022, REQ-037, REQ-041 | BR-025 | CTL-020 | BD-05, BD-07 |
| AIB-007 | REQ-007, REQ-018, REQ-035, REQ-036, REQ-040 | BR-028 | CTL-019 | All decisions with AI assistance |
| AIB-008 | REQ-005, REQ-038, REQ-045 | BR-026 | CTL-021 | BD-01, BD-08, BD-09 |
| AIB-009 | REQ-039, REQ-040 | BR-027 | CTL-025 | BD-12 |
| AIB-010 | REQ-023, REQ-031 | BR-024 | CTL-017, CTL-018 | BD-11 |

Human accountability: every per-application decision right (DR-01, DR-03 to DR-09) has a human authority and a control (section 8). Two required human reviews have no decision right: BD-14 (identity referrals) and BD-15 (flagged documents) — UNRESOLVED (Part 4 Q-01; TDEC-007).

## 11. Unresolved relationships

| Relationship | Why unresolved | Reference |
|---|---|---|
| Exceptions from PRC-05, PRC-06, PRC-08, PRC-11, PRC-19 to PRC-09 | ARC-005 models only REL-009 into exception detection | Part 4 Q-02, D-03 |
| Trigger and information for screening (PRC-07) | No ARC-005 relationship feeds BC-03.03 | Part 4 Q-03, D-03; TOQ-012 |
| AI fallback instruction PRC-16 to PRC-13 | No ARC-005 relationship from BC-10.03 to BC-09.01 | Part 4 D-03; OPS-007 CTL-025 |
| Records retention PRC-18 to XC-09 | ARC-005 links XC-09 to BC-02.04 only | Part 4 D-03; BR-033 |
| Recording of DR-06, DR-07, DR-10, DR-11 | No ARC-005 path (PCR-021) | TDEC-008; K-09 |
| Referral destinations (DR-01 refer; identity-provider referral) | OQ-104 open | OPS-003 P2 |
| Non-screening fraud indicators to DR-04 | Route not established | TOQ-005; Part 4 C-08 |
| Disputes and complaints | No capability or process | TOQ-002; Part 4 D-04 |
| Enhanced due-diligence authority | ARC-004 DR-09 says "may need" STK-007 or STK-008 | TDEC-004; BR-011 |
| STK-008 role at VS-06 | Participant in ARC-003, no decision right in ARC-004 | TOQ-010 |

## 12. Part 4 findings and this matrix

| Finding | How this matrix treats it |
|---|---|
| K-01 to K-06 | Section 4 assesses each KPI substantively and records the processes the derived links miss. OPS-002 is unchanged (D-02, TDEC-009). |
| K-07, K-08 | KPI-006, KPI-015 and KPI-017 are UNRESOLVED in section 4. |
| K-09 | KPI-021 partly UNRESOLVED; proposed recording paths are in OPS-007 (TDEC-008). |
| C-01 | Section 9 cites REL-016 and REL-017 correctly for CTL-009. |
| C-02 | Section 5 traces REL-004 to PRC-06. |
| C-03, C-11 | Exception links are not used as trace evidence; process and stage links come from ARC-007 and ARC-003. |
| Q-01 to Q-03, D-03, D-04 | Section 11. |
| G-04 | Section 4 records where ARC-002 omits KPI links stated in BIZ-007 (KPI-008, KPI-014, KPI-018 and others). |

No Part 4 finding is closed by this matrix. Dispositions are in OPS-009.

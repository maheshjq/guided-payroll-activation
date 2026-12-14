# SAD-005 — Integration Architecture View

| Attribute | Value |
|---|---|
| Document ID | SAD-005 |
| Version | 0.1.0 |
| Status | DRAFT — for human review. Not VALIDATED or APPROVED (README §3). |
| Date | 2026-11-25 |
| Authorisation | AUTH-030 (Task 04 deliverables), within AUTH-029; decision HRD-017 |
| Source | Task 4.4 working analysis, reconciliation version and final correction (session, 2026-11-24 to 2026-11-25) |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Required reviewers | STK-002, STK-014, STK-008, STK-011, STK-012, STK-007 |
| Knowledge classification | Working integration architecture. No technology, vendor or protocol selected (AUTH-029). |
| Companion | SAD-006 (Integration Inventory, structured YAML) |

**Session labels.** Task 4.1, 4.2, 4.3 and 4.4 correspond to SAD-001, SAD-002, SAD-003 and SAD-005.

**Identifiers.**
- **Registered Task 04 prefixes** (README §5, PCR-034): IP-n, IF-nn and IRK-nn, defined here. LBB-nn, VP-nn, EG-n and AD-n are defined in SAD-001 to SAD-004 and SAD-007.
- **Document-local labels:** F-nn, CL-nn, TC-nn, IQ-nn and QR-nn. They are scoped to the containing document and are **not** repository-wide IDs.
- **Existing baseline IDs:** every other identifier. N-nn refers to a Part 7 review finding recorded in GOV-001 HRD-015.

**Evidence labels**

| Label | Meaning | Class |
|---|---|---|
| **C** | Confirmed | Baseline |
| **W** | Working baseline | Baseline |
| **A** | Assumption | Baseline |
| **G** | Information gap | Baseline |
| **D** | Decision requiring approval | Baseline |
| **P** | Proposed interpretation | Not a baseline evidence class |

### Source availability

| Source | Status |
|---|---|
| CLAUDE.md; GOV-001 (AUTH-029, HRD-015, HRD-016) | Read |
| Task 4.4 working analysis | Produced in this session (scratchpad copy, SHA-256 `c78bc6d0…40c6cc`); not supplied by the user |
| Task 4.3 "Reconciliation Version" | **Not available.** The original Task 4.3 blueprint (SHA-256 `d6cfe9ee…0bfb`; now SAD-003) and its QR-01 to QR-12 register were used. Consistency with any separate reconciliation version is **not verified**. |
| Task 4.1, Task 4.2 | Session working analyses (now SAD-001, SAD-002) |
| Baseline records re-inspected | ARC-003 VS-04; ARC-005 relationships; BIZ-008 AIB-007; OPS-002 PRC-05, PRC-07, PRC-11 (preconditions, steps); OPS-003 E06, E14; OPS-004 REQ-035, REQ-036; OPS-007 CTL-019, CTL-028, CTL-033 and the controls read earlier; OPS-009 TOQ-003, TOQ-005, TOQ-010, TOQ-012 |
| Course roadmap | **Not in the repository.** The Task 4.4 definition is taken from the user's instruction. |

---

## 1. Executive Summary

The onboarding solution has **ten material integration relationship groups**, comprising **eleven REL identifiers**: REL-011, REL-014, REL-017, REL-037, REL-038, REL-074, REL-075, REL-076, REL-077, REL-078 and REL-079.

All eleven are ARC-005 `DEPENDS_ON_EXTERNAL` relationships (**W**). They connect six logical building blocks (LBB-01, LBB-05, LBB-06, LBB-08, LBB-09 and LBB-14) to all nine modelled external capabilities, XC-01 to XC-09.

**What the baseline establishes**

| What | Status | Source |
|---|---|---|
| Each dependency exists at capability level | **W** | ARC-005 |
| Request and result semantics for identity verification, screening and establishment | **W** | OPS-002 PRC-05, PRC-07, PRC-11 |
| Human review of non-clear identity results | **W** | BR-009, CTL-005, E05/H09 |
| Human disposition of every potential screening match | **C/W** | AIB-003, BR-012, CTL-008, E07 |
| Hold while an escalation is unresolved | **W** | BR-013, CTL-009 |
| Pause when a verification or screening provider is unavailable | **W** | BR-034, E06. CTL-006 is a BASELINE_MITIGATION derived from the open risk RSK-010. |
| Establishment only after the deterministic release gate | **C/W** | AIB-002, CTL-015, PRC-11.S01 |
| No AI write path | **C** | AIB-005 |
| VS-04 exit requires identity verified, all screening alerts dispositioned and no unresolved escalation | **W** | ARC-003 VS-04 exit criteria |

**What the baseline does not establish**

| What | Status |
|---|---|
| Whether any XC exists as an actual system | **A/G** |
| Any interface, payload, timing, frequency, retry, ordering or service level | **G** |
| Relative order of identity verification (PRC-05) and screening (PRC-07) | **G** (PRC-07 precondition; TOQ-012) |
| Relative order of REL-037 and REL-038 | **G** |
| Partial-establishment recovery | **G** |
| Escalation release condition and return semantics | **G** (TOQ-005) |
| Communication style | **D/G** |
| Exchange semantics and failure behaviour for consent, retention, IAM and AI-governance reporting | **G** |

**Key findings**

1. **Five HIGH relationships carry the onboarding outcome:** REL-011, REL-014, REL-017, REL-037 and REL-038. Their existence rests on ASM-003 to ASM-006, and their interfaces are unknown (DEP-003, DEP-004, OQ-007).
2. **Two HIGH relationships lack defined semantics.** REL-076 and REL-077 have no defined exchange semantics. REL-077 also has no control and no audit path (QR-11, N-16).
3. **REL-074 and REL-075 are not verified interfaces.** They are modelled capability dependencies. OPS-002 describes only human service-management activities by STK-014 (PRC-19). Any system exchange is **G**.
4. **Two kinds of retention stay separate.** REL-078 (evidence retention) is distinct from audit-record retention in LBB-12, which has no modelled relationship.
5. **REL-079 is one-way.** ARC-005 records BC-06.02 → XC-08 as a dependency. The two-way "validation exchange" is **P**.
6. **Recording coverage is narrow** (F-04). The baseline's recording obligations cover:
   - AI contributions (AIB-007);
   - human decisions exercising a decision right (REQ-036);
   - specific process-level records.

   No source establishes audit recording of every external exchange.
7. **One identifier discrepancy remains open.** The OPS-002 handoff from PRC-07.S05 to XC-05 cites REL-016 alone, but ARC-005 shows REL-017 (Part 4 C-01).

---

## 2. Scope, Governance and Sources

| Item | Position |
|---|---|
| Authorisation | AUTH-029: Task 04 learning activities. AUTH-030: creation of the Task 04 deliverables in `docs/solution/` (HRD-017). No technology, vendor, protocol or component selection. |
| CLAUDE.md | §4 no implementation before approval; §5 layer separation; §7 no invented obligations and no compliance claims; §8 human approval and visibility of open items |
| Repository state at analysis | `main` at `15f36fc`, clean, level with `origin/main` (inspected at the start of the reconciliation). This file was created later under AUTH-030. |
| Course definition of Task 4.4 | "Identify source and destination systems, information exchanged, triggers, communication patterns and failure-handling needs. Distinguish confirmed integration facts from proposed design choices." Expected outputs: "Integration Architecture View and integration inventory." Provenance: the user's instruction. **The course roadmap is not stored in the repository.** |

**Sources, in order of authority**
1. CLAUDE.md; GOV-001 (HRD-001, HRD-011, HRD-013 to HRD-017; AUTH-029, AUTH-030).
2. **Task 1–3 baseline:**
   - **BIZ-005:** ASM-003 to ASM-006, ASM-013; DEP-001 to DEP-008; RSK-005, RSK-006, RSK-008, RSK-010, RSK-011, RSK-017.
   - **BIZ-008:** AIB-001 to AIB-010; SCP-OUT-001, SCP-OUT-002, SCP-OUT-005, SCP-OUT-011.
   - **ARC-002:** XC-01 to XC-09 and their owners.
   - **ARC-003:** VS-04.
   - **ARC-005:** the eleven REL IDs; INF-01 to INF-22.
   - **ARC-007:** SOL mapping.
   - **OPS-002:** PRC-01, PRC-05, PRC-06, PRC-07, PRC-10, PRC-11, PRC-16, PRC-19.
   - **OPS-003:** E05 to E08, E14, P2, P4.
   - **OPS-004:** REQ-035, REQ-036.
   - **OPS-005:** BR-009, BR-012, BR-013, BR-034.
   - **OPS-007:** CTL-005, CTL-006, CTL-008, CTL-009, CTL-014, CTL-015, CTL-019, CTL-024, CTL-028, CTL-030, CTL-032, CTL-033.
   - **OPS-009:** TOQ-003 to TOQ-006, TOQ-010 to TOQ-012; Part 4 findings.
3. SAD-001, SAD-002 and SAD-003 (Task 4.1, 4.2 and 4.3 working analyses; DRAFT).

**Conflicts with the instruction (reported, not resolved)**

| # | Instruction | Source position | Treatment |
|---|---|---|---|
| 1 | REL-079 written "LBB-08 ↔ XC-08" | ARC-005 shows one-way `BC-06.02 → XC-08`. No OPS-002 step describes an exchange; PRC-10.S02 resolves authority internally from INF-22. | Dependency **W**; validation exchange **P** (IQ-03) |
| 2 | REL-011 and REL-014 written "→" | ARC-005 shows a one-way dependency. OPS-002 PRC-05.S01–S02 and PRC-07.S01–S02 show a request followed by a returned result. | Dependency **W**; request/result **W** from OPS-002 |
| 3 | Handover to "Task 4.5 — Data Flows", using official wording only | Only the title was supplied | Title only (§16) |
| 4 | "Task 4.3 … Reconciliation Version" | Not available in the session | Original Task 4.3 (SAD-003) used; any reconciliation version not verified |

---

## 3. Integration Context and Boundaries

| Boundary | Contents | Status |
|---|---|---|
| Logical solution boundary | LBB-01 to LBB-16 (SAD-003, SAD-004), realising SOL-01 to SOL-19 | **W** for the SOL anchors (ARC-007); **P** for the LBB grouping |
| Enterprise capability boundary | XC-01 to XC-09, modelled in ARC-002 | **W** as modelled capabilities. Existence and interface status per capability are given in the sub-table below. |

**Integration points**

| Solution point (LBB) | Business capability (ARC-005 source) | REL | XC (ARC-002 owner) |
|---|---|---|---|
| LBB-05 Verification and screening coordination | BC-03.01 | REL-011 | XC-03 Identity verification (STK-019) |
| LBB-05 | BC-03.03 | REL-014 | XC-04 Screening (STK-008) |
| LBB-05 | BC-10.05 | REL-074 | XC-03 (modelled dependency; see F-06) |
| LBB-05 | BC-10.05 | REL-075 | XC-04 (modelled dependency; see F-06) |
| LBB-08 Decision and approval management | BC-03.05 | REL-017 | XC-05 Financial-crime investigation and reporting (STK-008) |
| LBB-08 | BC-06.02 | REL-079 | XC-08 Identity and access management (STK-011) |
| LBB-09 Account establishment control | BC-07.01 | REL-037 | XC-01 Core banking (STK-014) |
| LBB-09 | BC-07.01 | REL-038 | XC-02 CRM / customer master (STK-014) |
| LBB-14 AI oversight and fallback | BC-10.03 | REL-076 | XC-06 MRM / AI governance (STK-010) |
| LBB-01 Applicant interaction and capture | BC-01.04 | REL-077 | XC-07 Data protection and privacy (STK-012) |
| LBB-06 Evidence and case assembly | BC-02.04 | REL-078 | XC-09 Records retention (STK-007) |

**External capability status vs confirmed constraints (TC-03)**

| Capability | Confirmed constraint | Actual system / interface |
|---|---|---|
| XC-01 Core banking | Not replaced — **C** (CON-002, SCP-OUT-001) | **A/G** (ASM-003; DEP-003) |
| XC-02 CRM / customer master | Not replaced — **C** (CON-002, SCP-OUT-002) | **A/G** (ASM-004; DEP-003) |
| XC-03 Identity verification | Provider not replaced — **C** (CON-005, SCP-OUT-005) | **A/G** (ASM-005; DEP-004, OQ-007) |
| XC-04 Screening | No equivalent confirmed non-replacement constraint | **A/G** (ASM-006; DEP-004) |
| XC-05 Financial-crime investigation | Outside onboarding scope — **C** (SCP-OUT-011) | **A/G** |
| XC-06 MRM / AI governance | — | No confirmed existence — **G** (OQ-006, DEP-005) |
| XC-07 Data protection and privacy | Modelled capability | Existence and interface **G** |
| XC-08 Identity and access management | Modelled capability | Existence and interface **G** |
| XC-09 Records retention | Modelled capability | Existence and interface **G** |

**A logical relationship is not a deployed interface.** An ARC-005 `DEPENDS_ON_EXTERNAL` entry records that an onboarding capability *depends on* an enterprise capability. It does **not** establish a system, an interface, an operator or an information exchange. All of these are **G** (OQ-016, OQ-102, DEP-003, DEP-004, OQ-007).

**ARC-005 arrows show dependency, not data flow.** Information direction is stated only where an OPS-002 step evidences it (§8).

---

## 4. Integration Principles and Evidence Rules

| IP | Principle | Basis | Status |
|---|---|---|---|
| IP-1 | Coordinate with external capabilities; never replace systems of record or IDV providers | CON-002, CON-005 | **C** |
| IP-2 | No AI component sends to, or writes to, any XC. Outbound exchanges originate from deterministic workflow steps or human decisions. | AIB-005, CON-004, CTL-032 | **C** constraint; **P** in its application to every REL |
| IP-3 | External results are inputs to rules and human review, never decisions in themselves | AIB-001, AIB-003, BR-009, BR-012 | **C/W** |
| IP-4 | Unavailability pauses progression; it never bypasses a check | AIB-009 (AI); BR-034, E06 (providers; CTL-006 is a BASELINE_MITIGATION from open RSK-010) | **C** for AI; **W** for providers, with that caveat |
| IP-5 | Establishment exchanges occur only after the deterministic release gate | AIB-002, CTL-015, PRC-11.S01 | **C/W** |
| **IP-6 (narrowed, F-04)** | See below | — | Mixed (see below) |
| IP-7 | No technical style is assumed until evidence exists | AUTH-029; CLAUDE.md §4 | **C** |

**IP-6: what the baseline establishes for recording.**

| Obligation | Basis | Status |
|---|---|---|
| (a) Every **AI contribution** is recorded with model or version identifier, inputs reference, output, timestamp and human action. Recording path REL-053 to REL-063. | AIB-007; REQ-035; CTL-019 | **C** for AIB-007; **W** for REQ-035 and CTL-019 |
| (b) Every **human decision exercising a decision right** is recorded with inputs, rules applied, decision-maker, rationale and timestamps | REQ-036 (ESTABLISHED_IN_WORKING_BASELINE) | **W** |
| (c) **Specific process steps** record specific results: identity result recorded (PRC-05.S03); activation recorded (PRC-11.S04); release recorded via REL-071 (CTL-015) | OPS-002; OPS-007 | **W** |
| Retrieval of decision records for assurance | CTL-028, covering REL-064 to REL-072 and excluding DR-06, DR-07, DR-10 and DR-11 | **PROPOSED** in OPS-007 |

**Recording that is not established.** No source establishes audit recording of every external exchange. The gaps:
- **CTL-005:** recording status GAP. INF-07 has no modelled flow to BC-10.02, so outcomes of human review of non-clear identity results have no audit path.
- **CTL-006 and CTL-030:** recording status GAP.
- **REL-077 consent:** no control and no audit path (QR-11, N-16).
- **REL-078:** audit behaviour unknown.
- **LBB-12 audit-record retention:** no modelled retention relationship. It is distinct from REL-078 evidence retention.

There is **no universal fail-closed rule** for when audit is unavailable. IF-11 remains **P**.

**Evidence rules**
- Every statement cites its source.
- An unsupported detail is **G** or **P**.
- Nothing is promoted.
- ARC-005 direction is dependency direction. Information direction comes from OPS-002 only; otherwise it is **G**.

---

## 5. Integration Inventory

**Applies to every entry:**
- No payload, endpoint, protocol, timing, frequency, retry, timeout, ordering or idempotency detail is given; all of these are **G**.
- "Rel. status" means the ARC-005 relationship status.
- SAD-006 holds the same content in structured form.

### 5.1 REL-011 — Identity verification

| Field | Content |
|---|---|
| Rel. status | **W** (ARC-005: BC-03.01 → XC-03, DEPENDS_ON_EXTERNAL, INF-07, HIGH) |
| Business purpose | Verify the applicant's identity through existing providers (BC-03.01; SCP-IN-006 coordination only) |
| Source → destination | LBB-05 → XC-03. Request out; result back (OPS-002 PRC-05.S01 → S02, **W**). |
| Trigger | Validated customer information available (PRC-05 trigger; REL-010). Precondition: PRC-04 has completed without an open validation exception. Order relative to screening: **G** (PRC-07 precondition; TOQ-012). |
| Information | INF-02 and INF-06 are inputs to PRC-05.S01 (**W**). INF-06 is identified as a candidate request input in PRC-05.S01; external transmission is not confirmed by the available baseline. Result: INF-07. |
| Known semantics | Request through "the bank's approved methods or providers" (method **G**). Result is verified, failed, inconclusive or provider-referred (PRC-05.S03–S04; BR-009). |
| Outcome / consumer | Verified → due diligence (PRC-06, whose trigger is "identity verification has completed"). Non-clear → human review by STK-005 (H09). INF-07 recorded (PRC-05.S03). |
| References | SOL-09; BC-03.01; PRC-05; VS-04; DR-09 (downstream); INF-02, INF-06, INF-07; CTL-005, CTL-006; AIB-005 |
| Security / privacy / audit | INF-07 hypothesised SENSITIVE_PERSONAL (ARC-005, unvalidated). DEC-011 applicable (**D**; §9). **CTL-005 recording GAP:** INF-07 has no modelled flow to BC-10.02. |
| Supported failure behaviour | Non-clear result → human review (**W**: BR-009, CTL-005, E05). Unavailable → affected applications held; no check skipped; never approved without the check (**W**: E06, BR-034; CTL-006 is a BASELINE_MITIGATION derived from open RSK-010). The process provides for maintaining and invoking provider fallback arrangements (PRC-19.S02, **W**). The specific fallback mechanism, provider coverage and operating conditions remain **G**. |
| Missing failure details | Permitted reviewer conclusions (TOQ-006); referral destination (OQ-104); in-flight handling (TOQ-003, DEP-004); re-verification after change (TOQ-004); NFRs (OQ-008, OQ-009) |
| Dependencies / decisions | ASM-005; DEP-004; OQ-007; OQ-013; DEC-011. **Validation:** STK-019 and STK-014 to confirm providers, methods and result categories. |

### 5.2 REL-014 — Screening

| Field | Content |
|---|---|
| Rel. status | **W** (BC-03.03 → XC-04, INF-09, HIGH) |
| Business purpose | Screen the applicant through the existing screening capability (BC-03.03) |
| Source → destination | LBB-05 → XC-04. Request out; results back (PRC-07.S01 → S02, **W**). |
| Trigger | Validated customer information available for screening (PRC-07 trigger). PRC-07 precondition: "PRC-04 has completed. **The order relative to PRC-05 is not established.**" (TOQ-012). Screening trigger and information **G** (Q-03). |
| Information | INF-02 is the input to PRC-07.S01 (**W**). Result: INF-09. |
| Known semantics | Results include any potential matches (PRC-07.S02) |
| Outcome / consumer | Each potential match → human disposition DR-03 by STK-008 (INF-10) at LBB-06. AI evidence preparation only if DEC-006 permits (PRC-07.S03). |
| References | SOL-09; BC-03.03, BC-03.04; PRC-07; VS-04; DR-03; INF-02, INF-09, INF-10; CTL-006, CTL-008; AIB-003 |
| Security / privacy / audit | INF-09 hypothesised CONFIDENTIAL_CONTROL. Disposition recorded via REL-065 (CTL-008, **W**). |
| Supported failure behaviour | Potential match → human disposition; held at VS-04 until all matches are dispositioned (**C**: AIB-003; **W**: BR-012, CTL-008, E07). Unavailable → affected applications held; no check skipped; never approved without the check (**W**: E06, BR-034; CTL-006 is a BASELINE_MITIGATION derived from open RSK-010). The process provides for maintaining and invoking provider fallback arrangements (PRC-19.S02, **W**). The specific fallback mechanism, provider coverage and operating conditions remain **G**. |
| Missing failure details | Screening lists and services (**G**); disposition categories (CTL-008 gap); re-screening after change (TOQ-004); in-flight handling (DEP-004, TOQ-003) |
| Dependencies / decisions | ASM-006; DEP-004; OQ-007; DEC-006. **Validation:** STK-008 and STK-014 to confirm the capability exists and how it is invoked. |

**Shared by 5.1 and 5.2 (W): VS-04 exit criteria.** Exit from VS-04 requires identity verified, due-diligence requirements met, all screening alerts dispositioned and no unresolved escalation (ARC-003 VS-04 exit criteria). This is an exit condition, **not** an ordering between REL-011 and REL-014. No such ordering is established (TOQ-012).

### 5.3 REL-017 — Financial-crime escalation

| Field | Content |
|---|---|
| Rel. status | **W** (BC-03.05 → XC-05, INF-10, HIGH) |
| Business purpose | Hand an application to the financial-crime process when an authorised reviewer decides escalation is warranted. The investigation is outside onboarding (SCP-OUT-011). |
| Source → destination | LBB-08 → XC-05 (escalation handoff; OPS-002 handoff from PRC-07.S05) |
| Trigger | Human decision DR-04 at PRC-07.S05 (STK-008), or a signal raised by a human (E08) |
| Information | INF-10 |
| Known semantics | One-way handoff of the escalation (**W**). **Release condition and return semantics: G** (TOQ-005; CTL-009 gap "meaning of 'resolved'"). |
| Outcome / consumer | XC-05 investigates (outside scope). The onboarding application is **held** (BR-013, CTL-009). |
| References | SOL-12; BC-03.05; PRC-07; VS-04; DR-04; INF-10; CTL-009; AIB-003 |
| Security / privacy / audit | Escalation decision recorded via REL-066 (CTL-009, **W**). Disclosure to the applicant has no source (**G**); see the AI-008 deterministic controls (N-21). |
| Supported failure behaviour | The application does not leave the verification stage while an escalation is unresolved (**W**: BR-013; CTL-009 "hold at VS-04 while unresolved"). **No source establishes the release condition**, so no transition out of the hold is shown. |
| Missing failure details | Meaning of "resolved" and outcome return (**G**: TOQ-005); route for non-screening fraud indicators (**G**: TOQ-005, C-08); XC-05 role at VS-06 (**G**: TOQ-010) |
| Identifier discrepancy (reported, not corrected) | The OPS-002 handoff `PRC-07.S05 → XC-05` cites **REL-016** (Part 4 C-01). ARC-005 defines REL-016 as BC-03.04 → BC-03.05 and REL-017 as BC-03.05 → XC-05. OPS-003 E07/E08 and CTL-009 cite the chain REL-016 → REL-017 consistently. OPS-008 §12 falsely claims that §9 cites both for CTL-009 (N-04). |
| Dependencies / decisions | DEC-005; TOQ-005; TOQ-010. **Validation:** STK-008 to confirm escalation intake and any outcome-return arrangement. |

### 5.4 REL-037 — Account creation and activation (core banking)

| Field | Content |
|---|---|
| Rel. status | **W** (BC-07.01 → XC-01, INF-14, HIGH) |
| Business purpose | Establish and activate the account in the system of record, which is not replaced (CON-002) |
| Source → destination | LBB-09 → XC-01. Establishment request (PRC-11.S02); establishment (PRC-11.S03). |
| Trigger | Per-application execution gate: the DR-01 approval is recorded and every required check and approval is complete. No individual human release step is modelled (PRC-11.S01; ARC-004 DR-02; CTL-015). |
| Information | INF-14 (ARC-005; OPS-002 handoff). PRC-11.S02 inputs: INF-02 and INF-13. |
| Known semantics | Request → establishment → controlled activation, recorded (PRC-11.S02–S04). **Relative order of REL-037 and REL-038: G.** |
| Outcome / consumer | Activation recorded (INF-14) → outcome communication (PRC-11.S05) |
| References | SOL-13; BC-07.01, BC-07.02; PRC-11; VS-07; DR-02; INF-13, INF-14; CTL-015, CTL-032; AIB-002, AIB-005 |
| Security / privacy / audit | Release recorded via REL-071 (CTL-015, **W**). No AI write path (**C**: AIB-005). DEC-011: Conditional/G (§9). |
| Supported failure behaviour | No account active outside the workflow or before every check and approval (**C/W**: AIB-002, CTL-015). On establishment or activation failure, **E14 (W)** applies: the application is held at VS-07, the failure is raised as an exception work item, and a human resolves it (DR-08). **E14 authority mismatch:** responsible STK-014 (PROPOSED) vs DR-08 authority STK-005 (N-07). The E14 escalation path to STK-002 is marked "ESTABLISHED", but the meaning of that term is open (C-06, D-05). |
| Missing failure details | **Partial completion, relative ordering and recovery: G.** No transaction coordination, rollback, compensation or idempotency is established. Conditional activation **D** (DEC-012). Interface **G** (DEP-003). |
| Dependencies / decisions | ASM-003; DEP-003; RSK-008; DEC-012; OQ-016 |

### 5.5 REL-038 — Customer master creation (CRM)

| Field | Content |
|---|---|
| Rel. status | **W** (BC-07.01 → XC-02, INF-02, HIGH) |
| Business purpose | Establish the customer in the CRM / customer master, which is not replaced (CON-002) |
| Source → destination | LBB-09 → XC-02 (PRC-11.S02 → S03) |
| Trigger | Same execution gate as REL-037 (PRC-11.S01) |
| Information | INF-02 |
| Known semantics | Establishment request; the customer is established by the system of record (PRC-11.S03). **Relative order to REL-037: G.** |
| Outcome / consumer | Customer established; contributes to establishment completion (PRC-11.S03). Which combination of external results is needed before S04 is **G**. |
| References | SOL-13; BC-07.01; PRC-11; VS-07; DR-02; INF-02; CTL-015, CTL-032; AIB-002, AIB-005 |
| Security / privacy / audit | INF-02 hypothesised PERSONAL. DEC-011 applicable (**D**; §9). |
| Supported failure behaviour | As REL-037 (E14: held at VS-07; human resolves; N-07) |
| Missing failure details | As REL-037. Existing-customer matching or duplicate handling: **G**. |
| Dependencies / decisions | ASM-004; DEP-003; RSK-008; OQ-016 |

### 5.6 REL-076 — AI governance reporting

| Field | Content |
|---|---|
| Rel. status | **W** (BC-10.03 → XC-06, INF-21, HIGH) |
| Business purpose | Report AI performance assessments to enterprise model risk management / AI governance |
| Source → destination | LBB-14 → XC-06 (governance reporting dependency) |
| Trigger | PRC-16 periodic review or degradation signal. Frequency **G** (CTL-024 gap). |
| Information | INF-21 (direction **G**) |
| Known semantics | Reporting dependency. Suspension is a human decision inside onboarding (DR-12, STK-010). |
| Outcome / consumer | **G** (what XC-06 does with the report) |
| References | SOL-18; BC-10.03; PRC-16; DR-12; INF-16, INF-21; CTL-024, CTL-026; AIB-007, AIB-009 |
| Security / privacy / audit | Review recorded via REL-072 (CTL-024, **W**). DEC-011 not established as applicable (§9). |
| Supported failure behaviour | None for the relationship (**G**). AI fallback is independent of it (AIB-009; OPS-003 P4). |
| Missing failure details | XC-06 existence and framework (**G**: OQ-006, DEP-005); accountability split (**D**: DEC-104); thresholds (**D**: DEC-007); reinstatement authority (TOQ-008) |
| Dependencies / decisions | OQ-006; DEP-005; DEC-104; DEC-102 |

### 5.7 REL-077 — Consent and privacy

| Field | Content |
|---|---|
| Rel. status | **W** (BC-01.04 → XC-07, DEPENDS_ON_EXTERNAL, INF-03, HIGH) |
| Business purpose | A **modelled capability dependency associated with consent and privacy**: consent and disclosure management (BC-01.04) depends on enterprise data protection and privacy (XC-07). ARC-005 records the dependency and names INF-03 as the associated concept. **No business purpose for an exchange is stated in the baseline.** |
| Source → destination | Dependency LBB-01 → XC-07 (ARC-005 direction). **Information direction: G.** It is not inferred from the dependency arrow. |
| Trigger | **G.** Consent is recorded internally at PRC-01.S02 (**W**), but no OPS-002 step references XC-07 or REL-077. |
| Information | INF-03 (ARC-005 concept; direction **G**) |
| Exchange semantics | **G** |
| Outcome / consumer | **G** |
| References | SOL-03; BC-01.04; PRC-01; VS-01, VS-02; INF-03 |
| Control / audit | **None in the baseline.** BR-002 has no CTL, and consent has no audit path (QR-11, N-16). AIB-008 input isolation is a separate concern and **not** a consent control. |
| Supported failure behaviour | **G** |
| Missing details | Consent withdrawal after start (TOQ-011); ordering of consent and pre-qualification (TOQ-012); e-consent acceptability (ASM-013, **A**); consent content (ASM-105, **A**; OQ-002) |
| Dependencies / decisions | DEC-102 (BC-01.04 scope); DEC-011 (applicable to INF-03, §9); STK-012 |

### 5.8 REL-078 — Evidence retention

| Field | Content |
|---|---|
| Rel. status | **W** (BC-02.04 → XC-09, DEPENDS_ON_EXTERNAL, **no information concept named**, MEDIUM) |
| Business purpose | Evidence management depends on enterprise records retention |
| Source → destination | Dependency LBB-06 → XC-09 |
| Trigger | **G.** PRC-06.S02 notes that retention requirements apply to evidence assembly. |
| Information | Unnamed in the working baseline (**G**). Candidates only: INF-04 (**P**) and INF-08 (**P**). Neither is assigned to REL-078 as an established relationship. |
| Semantics / outcome | **G** |
| References | SOL-10; BC-02.04; PRC-06 |
| Security / privacy / audit | Retention periods unknown (OQ-011, CON-009); audit behaviour unknown. **Distinct from LBB-12 audit-record retention**, which has no modelled relationship (**G**). DEC-011: Conditional/G (§9). |
| Supported failure behaviour | **G** |
| Dependencies / decisions | OQ-011; CON-009; STK-007 |

### 5.9 REL-079 — Approval authority and access

| Field | Content |
|---|---|
| Rel. status | **W** (BC-06.02 → XC-08, INF-22, MEDIUM) |
| Business purpose | Approval authority management depends on enterprise identity and access management |
| Source → destination | ARC-005 dependency **LBB-08 → XC-08 (one-way)**. A two-way "validation exchange" is **P** (IQ-03). |
| Trigger | Decision routing at VS-06. PRC-10.S02 determines authority from INF-22 internally; **no step describes an exchange with XC-08** (**G**). |
| Information | INF-22 (ARC-005 concept; direction **G**) |
| Semantics | **G.** No identity source, role mapping or delegation is assumed. |
| Outcome / consumer | Authority enforcement for DR-01 and other decision rights (CTL-014, **W**) |
| References | SOL-12; BC-06.02; PRC-10; VS-06; DR-13, DR-01; INF-22; CTL-014; AIB-001 |
| Security / privacy / audit | Matrix versions approved via REL-069 (CTL-014, **W**). DEC-011 not established as applicable (§9). |
| Supported failure behaviour | No AI substitute for any decision (**C**: AIB-001); otherwise **G** |
| Dependencies / decisions | DEC-005 (N-01); DR-13; OQ-005; DEC-101 |

### 5.10 REL-074 and REL-075 — Provider service management

| Field | Content |
|---|---|
| Rel. status | **W**. ARC-005: REL-074 BC-10.05 → XC-03; REL-075 BC-10.05 → XC-04; DEPENDS_ON_EXTERNAL; no information concept; MEDIUM. Identifiers unchanged. |
| Nature | **W — modelled capability dependency; system exchange not evidenced.** Not verified system integrations. |
| Evidenced activity | PRC-19 is human service management by STK-014 (**W**): S01 review provider service levels and quality; S02 maintain and invoke fallback arrangements; S03 report service issues. Trigger: periodic review or service issue. |
| System exchange | Any system information exchange, trigger, payload or interface: **G** (IQ-04) |
| References | SOL-09; BC-10.05; PRC-19; CTL-030 (BASELINE_MITIGATION; recording GAP); CTL-006 |
| Supported failure behaviour | The process provides for maintaining and invoking provider fallback arrangements (PRC-19.S02, **W**). The specific fallback mechanism, provider coverage and operating conditions remain **G**. |
| Dependencies / decisions | DEP-004 (provider service levels unresolved); DEC-102 (BC-10.05 scope); OQ-007 |

---

## 6. Relationship-Specific Analysis

| REL | Review point | Finding |
|---|---|---|
| REL-011 | Non-clear result → human review; unavailability → pause | Supported (**W**): BR-009, CTL-005, E05/H09. Pause supported by BR-034 and E06; CTL-006 is a BASELINE_MITIGATION from open RSK-010 (C-07, TASM-007). OQ-104 open (N-02). **The baseline does not establish whether screening may start before, after or alongside identity verification** (TOQ-012). |
| REL-014 | Potential match → human disposition; unavailability → pause | Supported: AIB-003 (**C**), BR-012, CTL-008, E07 (**W**). Q-03 open. Same ordering gap as REL-011. |
| REL-017 | Escalation hold; REL-016 discrepancy | Hold supported (**W**: BR-013, CTL-009). **Release condition not established** (TOQ-005), so the hold is shown with no exit. The discrepancy is confined to the OPS-002 handoff (C-01). |
| REL-037 / REL-038 | After release only; not replaced; ordering and partial completion | Supported: AIB-002, AIB-005 (**C**); CTL-015, PRC-11.S01–S04 (**W**); CON-002 (**C**); E14 (**W**). Ordering, partial completion and recovery **G**. N-07 preserved. |
| REL-076 | Reporting; XC-06 unknowns | XC-06 **G** (OQ-006, DEP-005); accountability split **D** (DEC-104); semantics **G** |
| REL-077 | Consent dependency; control gap | Modelled dependency only. Semantics, trigger, direction, outcome, control, audit and failure behaviour are all **G** (QR-11, N-16). Not an AIB-008 matter. |
| REL-078 | Evidence retention, distinct from audit retention | INF unnamed (**G**); candidates INF-04 and INF-08 (**P**); periods **G** (OQ-011). Audit-record retention is separate and **G**. |
| REL-079 | Authority; DEC-005 | One-way dependency; semantics **G**; matrix content **D** |
| REL-074 / REL-075 | Provider service management | W — modelled capability dependency; system exchange not evidenced. Human activity by STK-014 (PRC-19). |

---

## 7. Logical Communication and Interaction Patterns

The baseline supports **interaction categories** only. **It specifies no technical communication style.** Style is a **decision** for a later authorised design step (AUTH-029); the evidence needed for each relationship is listed below.

| REL | Interaction category | Source | Status | Technical style | Evidence needed |
|---|---|---|---|---|---|
| REL-011 | Request / result | PRC-05.S01–S03 | **W** | **D/G** | DEP-004, OQ-007, OQ-008, OQ-009 |
| REL-014 | Request / result (with potential matches) | PRC-07.S01–S02 | **W** | **D/G** | ASM-006, DEP-004, OQ-008 |
| REL-017 | Escalation handoff, one-way. Return: **G** | PRC-07.S05; BR-013 | **W** handoff; **G** return | **D/G** | STK-008 intake; TOQ-005 |
| REL-037 | Establishment request / result | PRC-11.S02–S04 | **W** | **D/G** | DEP-003, ASM-003 |
| REL-038 | Establishment request / result | PRC-11.S02–S03 | **W** | **D/G** | DEP-003, ASM-004 |
| REL-076 | Governance reporting dependency | PRC-16; ARC-005 | **W** relationship; content **G** | **D/G** | OQ-006, DEP-005 |
| REL-077 | Modelled consent/privacy dependency; **no interaction category evidenced** | ARC-005 only | **W** dependency; category **G** | **D/G** | STK-012 requirements; OQ-002 |
| REL-078 | Modelled retention dependency; **no interaction category evidenced** | ARC-005 only | **W** dependency; category **G** | **D/G** | OQ-011, CON-009 |
| REL-079 | Authority dependency; validation exchange **P** | ARC-005; PRC-10.S02 | **W** / **P** | **D/G** | STK-011; DEC-005 |
| REL-074 / REL-075 | Human provider service-management activity (PRC-19); system exchange **G** | PRC-19 | **W** activity; **G** exchange | Possibly none (**G**) | DEP-004 |

**Ordering across relationships (G):**
- REL-011 vs REL-014 is not established (PRC-07 precondition; TOQ-012).
- REL-037 vs REL-038 is not established.

Style selection also depends on DEC-008 and DEC-011.

---

## 8. Information Exchanged and Data Dependencies

| INF | Concept | REL | Information direction | Evidence | Sensitivity (ARC-005 hypothesis, unvalidated) |
|---|---|---|---|---|---|
| INF-02 | Customer Profile Information | REL-011, REL-014 (request inputs), REL-038 | Input to request steps PRC-05.S01 and PRC-07.S01; out to XC-02 via REL-038 (OPS-002 handoff) | OPS-002 | Personal |
| INF-06 | Validation Result | REL-011 | INF-06 is identified as a candidate request input in PRC-05.S01; external transmission is not confirmed by the available baseline. | PRC-05.S01 inputs | Internal |
| INF-07 | Identity Verification Result | REL-011 | In from XC-03 | PRC-05.S02 | Sensitive personal |
| INF-09 | Screening Result and Alert | REL-014 | In from XC-04 | PRC-07.S02 | Confidential control |
| INF-10 | Alert Disposition Record | REL-017 | Out to XC-05 | OPS-002 handoff from PRC-07.S05 | Confidential control |
| INF-13 | Onboarding Decision Record | REL-037 (gate input) | Used at the gate and as a PRC-11.S02 input; external transmission **G** | PRC-11.S01–S02 | Confidential control |
| INF-14 | Account Activation Record | REL-037 | Produced on establishment and activation; ARC-005 associates it with REL-037 | PRC-11.S03–S04; OPS-002 handoff | Internal |
| INF-21 | AI Performance Assessment | REL-076 | Associated by ARC-005; direction **G** | ARC-005 | Internal |
| INF-03 | Consent and Disclosure Record | REL-077 | **G** | ARC-005 names the concept only | Personal |
| INF-22 | Approval Matrix | REL-079 | **G** | ARC-005 names the concept only | Internal |
| — | REL-078 information concept: **unnamed in the working baseline (G)**. Candidates only: **INF-04 (P)** and **INF-08 (P)**. Neither is assigned to REL-078 as an established relationship. | REL-078 | **G** (not inferred) | ARC-005 names no concept; PRC-06.S02 notes that retention requirements apply | INF-04 Sensitive personal; INF-08 Confidential control (hypotheses; candidates only) |
| — | None named | REL-074, REL-075 | System exchange not evidenced (**G**) | ARC-005 names no concept; PRC-19 describes human activity | — |

**Retention distinction.** LBB-12 audit-record retention has no modelled relationship (**G**). It is separate from REL-078 evidence retention.

**Open data dependencies**

| ID | Dependency |
|---|---|
| DEP-001 | Policy content, including INF-22 |
| DEP-003 | Core banking and CRM interfaces |
| DEP-004 | Provider capabilities |
| DEP-005 | AI governance framework |
| DEP-008 | Channels (not in this inventory) |
| DEC-011 | Residency (applicability per relationship in §9) |
| OQ-011 | Retention |
| N-16 | Methodology-version and consent recording gaps |

---

## 9. Security, Privacy and Governance Controls

| REL | AIB | CTL | Least privilege / no AI write | Consent / privacy | Retention (OQ-011) | Audit recording (per IP-6) | Human accountability |
|---|---|---|---|---|---|---|---|
| REL-011 | AIB-005, AIB-004 | CTL-005, CTL-006 | Workflow-initiated (PRC-05.S01) | INF-07 sensitive (hypothesis) | **G** | Result recorded (PRC-05.S03, **W**). **Review-outcome audit path GAP** (CTL-005). CTL-006 GAP. | H09 / STK-005 (**W**) |
| REL-014 | AIB-003, AIB-005 | CTL-006, CTL-008 | Workflow-initiated (PRC-07.S01) | — | **G** | Disposition via REL-065 (**W**) | DR-03 / STK-008 (**C/W**) |
| REL-017 | AIB-003 | CTL-009 | Human-initiated (DR-04) | Disclosure to applicant **G** | **G** | Escalation decision via REL-066 (**W**) | DR-04 / STK-008 (**C/W**) |
| REL-037 | AIB-002, AIB-005 | CTL-015, CTL-032 | **No AI path (C)** | — | **G** | Release via REL-071; activation recorded (PRC-11.S04) (**W**) | DR-02 standing authorisation (**W**) |
| REL-038 | AIB-002, AIB-005 | CTL-015, CTL-032 | **No AI path (C)** | INF-02 personal | **G** | Release via REL-071 (**W**) | DR-02 (**W**) |
| REL-076 | AIB-007, AIB-009 | CTL-024, CTL-026 | — | — | **G** | Review via REL-072 (**W**); AI contributions per AIB-007 (**C**) | DR-12 / STK-010 (**W**) |
| REL-077 | (AIB-008 is **not** a consent control) | **None** | — | **Consent control gap (QR-11, N-16)** | **G** | **G** | **G** |
| REL-078 | — | **None** | — | — | **G** (OQ-011) | **G**. Distinct from LBB-12 audit-record retention (also **G**). | — |
| REL-079 | AIB-001 | CTL-014 | — | — | — | Matrix approval via REL-069 (**W**) | DR-13 / STK-002 (**W**); **D**: DEC-005 |
| REL-074 / REL-075 | — | CTL-030 | — | — | — | CTL-030 GAP | STK-014 (**W**) |

**DEC-011 residency applicability (TC-06).** DEC-011 itself is unresolved, and no location is inferred.

| REL | Associated information (ARC-005 hypothesis, unvalidated) | DEC-011 applicability |
|---|---|---|
| REL-011 | INF-02 Personal (request input); INF-07 Sensitive personal (result) | **D — applicable.** Personal information is involved, so the processing location must be determined. |
| REL-014 | INF-02 Personal (request input); INF-09 Confidential control | **D — applicable** (personal request input) |
| REL-017 | INF-10 Confidential control | **Conditional/G.** The hypothesis does not establish whether escalation content includes personal data. |
| REL-037 | INF-14 Internal. PRC-11.S02 inputs include INF-02, but its routing to XC-01 is **G**. | **Conditional/G** |
| REL-038 | INF-02 Personal | **D — applicable** |
| REL-074 / REL-075 | No concept named; no system exchange evidenced | **Not established as applicable** |
| REL-076 | INF-21 Internal | **Not established as applicable** |
| REL-077 | INF-03 Personal (associated concept); exchange existence and direction **G** | **D — applicable to INF-03.** Whether an exchange occurs is **G**. |
| REL-078 | Unnamed; P candidates INF-04 (Sensitive personal), INF-08 | **Conditional/G** |
| REL-079 | INF-22 Internal | **Not established as applicable** |

**Notes**
- TDEC-008's proposed paths (DR-06, DR-07, DR-10, DR-11) involve no REL in this inventory.
- Audit coverage is incomplete at CTL-005, CTL-006, CTL-030, REL-077 and REL-078.
- **No regulatory compliance is claimed.** OQ-002 and OQ-017 are unresolved.

---

## 10. Failure Handling and Operational Resilience

No retry, timeout, compensation, rollback, RTO, RPO, availability or service-level target is defined. All are **G** (OQ-008, OQ-009, TDEC-002).

| IF | Scenario | REL | Confirmed / working behaviour | Proposed (P) | Unknown (G) |
|---|---|---|---|---|---|
| IF-01 | IDV or screening provider unavailable | REL-011, REL-014 | Affected applications held; no check skipped; never approved without the check (**W**: E06, BR-034; CTL-006 is a BASELINE_MITIGATION derived from open RSK-010). Conditional human review when a manual alternative is used (E06). The process provides for maintaining and invoking provider fallback arrangements (PRC-19.S02, **W**). The specific fallback mechanism, provider coverage and operating conditions remain **G**. | Visibility of held applications in the LBB-07 queue | In-flight handling (TOQ-003); resumption; recovery |
| IF-02 | Failed, inconclusive or referred verification | REL-011 | Human review of every non-clear result (**W**: BR-009, CTL-005, E05, H09) | — | Permitted conclusions (TOQ-006); referral destination (OQ-104); audit path (CTL-005 GAP) |
| IF-03 | Screening potential match | REL-014 | Human disposition of every match; held at VS-04 (**C**: AIB-003; **W**: BR-012, CTL-008, E07) | — | Disposition categories; DEC-006 |
| IF-04 | Unresolved financial-crime escalation | REL-017 | Held at the verification stage (**W**: BR-013, CTL-009) | — | **Release condition** and outcome return (TOQ-005) |
| IF-05 | Core banking or CRM unavailable | REL-037, REL-038 | No active account outside the workflow (**C/W**: AIB-002, CTL-015). **E14 (W):** held at VS-07, exception work item raised, human resolves (DR-08); authority mismatch N-07. | — | Interface availability (DEP-003); recovery |
| IF-06 | Partial establishment | REL-037, REL-038 | No active account outside the workflow (CTL-015). E14 covers "cannot be established or activated" (**W**). | — | **Ordering, partial completion, reconciliation and recovery: G.** No transaction coordination, rollback, compensation or idempotency is established. |
| IF-07 | Privacy / consent integration failure | REL-077 | **None** | Do not proceed past consent if consent cannot be recorded (derived from REQ-003; needs a decision) | All (QR-11) |
| IF-08 | Retention service unavailable | REL-078 | **None** | — | All (OQ-011) |
| IF-09 | IAM / authority validation unavailable | REL-079 | No AI substitute (**C**: AIB-001); authority from an approved matrix (**W**: CTL-014) | Decision waits | Delegation; behaviour (SAD-003 EG-16) |
| IF-10 | AI governance reporting unavailable | REL-076 | AI fallback independent of reporting (**C**: AIB-009; P4) | Reporting deferred; suspension authority stays internal (DR-12) | XC-06 existence (OQ-006) |
| IF-11 | Audit recording failure for an exchange outcome | All | AI contributions must be recorded (**C**: AIB-007). Decision-right exercises must be recorded (**W**: REQ-036). Gap detection is a BASELINE_MITIGATION with recording GAP (CTL-033). | The consequential step should not complete without its record (needs a decision; **not** a baseline rule) | Behaviour for non-AI and non-decision records |
| IF-12 | Provider service degradation | REL-074, REL-075 | Detection through monitoring (CTL-030 BASELINE_MITIGATION); human review by STK-014 (PRC-19, **W**). The process provides for maintaining and invoking provider fallback arrangements (PRC-19.S02, **W**). The specific fallback mechanism, provider coverage and operating conditions remain **G**. | — | Service levels (DEP-004) |

**Binding principle (C).** Controls are never skipped to keep work flowing (AIB-009 for AI, **C**; E06 "no check is skipped" for providers, **W**; CTL-025).

**IF-05 citation correction (CL-09).** "Held at VS-07" was labelled **P** in the working analysis. OPS-003 E14 `initial_handling` establishes it, so it is now cited as **W**. This is flagged for human confirmation (IQ-09).

---

## 11. Mermaid Architecture Diagrams

**Diagram-specific conventions (TC-01).** All diagrams are logical; none shows a protocol, endpoint or product.

| Diagram | Solid arrow `-->` | Dashed arrow `-.->` | Dashed line, no arrowhead `-.-` | Solid line, no arrowhead `---` | Message arrows `->>` / `-->>` |
|---|---|---|---|---|---|
| 11.1 Enterprise integration context | ARC-005 capability dependency (**W**). Dependency direction, **not** information flow. | Not used | Association of a human activity with a capability (STK-014, PRC-19). Not an interface. | Not used | — |
| 11.2a Identity verification sequence | — | — | — | — | Logical request (`->>`) and result (`-->>`) evidenced by OPS-002 PRC-05 (**W**). Notes carry qualifications. |
| 11.2b Screening sequence | — | — | — | — | Logical request and result evidenced by OPS-002 PRC-07 (**W**) |
| 11.3a Financial-crime escalation | Human decision handover and workflow transition into a held state (**W**); REL-017 escalation handoff (**W**, one-way) | Not used | Annotation linking a node to an open gap (**G**) | Not used | — |
| 11.3b Establishment | Deterministic workflow progression (gate to request) and labelled external interactions REL-037 / REL-038 (**W**) | Progression whose completion condition is unknown (**G**) | Annotation linking a node to a gap or exception note | Not used | — |
| 11.4 Governance relationships | ARC-005 capability dependency (**W**) | Proposed (**P**) or unmodelled (**G**) relationship, as labelled | Association of a human activity with a capability (STK-014). Not an interface. | Not used | — |
| 11.5 Failure handling | Failure scenario → behaviour established in the baseline (**C/W**) | Failure scenario → no baseline behaviour (**G**) | Annotation adding a proposed (**P**) or unknown (**G**) qualification to a behaviour | Association with a binding constraint (AIB-005) | — |

**Shading and styling.** Node shading in 11.3b, 11.4 and 11.5 marks the evidence class as labelled. XC nodes use neutral styling throughout.

**Validation state.** The diagram source was checked by an in-memory script for node references, participants, classes, subgraph and `alt` balance, quote balance and semicolons in sequence diagrams. **Visual rendering has not been verified.**

### 11.1 Enterprise integration context

```mermaid
flowchart LR
  classDef xc fill:#ffffff,stroke:#5a6170,color:#1b1d22
  classDef hum fill:#fff8e6,stroke:#8a6a12,color:#1b1d22
  subgraph SOL["Onboarding solution boundary - logical"]
    L01["LBB-01 Applicant interaction and capture"]
    L05["LBB-05 Verification and screening coordination"]
    L06["LBB-06 Evidence and case assembly"]
    L08["LBB-08 Decision and approval management"]
    L09["LBB-09 Account establishment control"]
    L14["LBB-14 AI oversight and fallback"]
  end
  subgraph ENT["Enterprise capability boundary - modelled capabilities ARC-002"]
    X01["XC-01 Core banking<br/>Constraint: not replaced - C CON-002<br/>System / interface: A/G"]:::xc
    X02["XC-02 CRM / customer master<br/>Constraint: not replaced - C CON-002<br/>System / interface: A/G"]:::xc
    X03["XC-03 Identity verification<br/>Constraint: provider not replaced - C CON-005<br/>System / interface: A/G"]:::xc
    X04["XC-04 Screening<br/>No confirmed non-replacement constraint<br/>System / interface: A/G"]:::xc
    X05["XC-05 Financial-crime investigation<br/>Constraint: outside onboarding scope - C SCP-OUT-011<br/>System / interface: A/G"]:::xc
    X06["XC-06 MRM / AI governance<br/>No confirmed existence - G OQ-006"]:::xc
    X07["XC-07 Data protection and privacy<br/>Modelled capability - existence / interface: G"]:::xc
    X08["XC-08 Identity and access management<br/>Modelled capability - existence / interface: G"]:::xc
    X09["XC-09 Records retention<br/>Modelled capability - existence / interface: G"]:::xc
  end
  H14["STK-014 human provider service management - PRC-19, W<br/>S01 review service levels, S02 maintain and invoke fallback, S03 report issues<br/>Not an interface"]:::hum
  L05 -->|"REL-011 · INF-07 · HIGH · W dependency, request/result evidenced PRC-05"| X03
  L05 -->|"REL-014 · INF-09 · HIGH · W dependency, request/result evidenced PRC-07"| X04
  L05 -->|"REL-074 · MEDIUM · W - modelled capability dependency, system exchange not evidenced"| X03
  L05 -->|"REL-075 · MEDIUM · W - modelled capability dependency, system exchange not evidenced"| X04
  L08 -->|"REL-017 · INF-10 · HIGH"| X05
  L08 -->|"REL-079 · INF-22 · MEDIUM"| X08
  L09 -->|"REL-037 · INF-14 · HIGH"| X01
  L09 -->|"REL-038 · INF-02 · HIGH"| X02
  L14 -->|"REL-076 · INF-21 · HIGH"| X06
  L01 -->|"REL-077 · INF-03 · HIGH · consent/privacy dependency, semantics G"| X07
  L06 -->|"REL-078 · no INF named · MEDIUM"| X09
  H14 -.- X03
  H14 -.- X04
```

The required REL-074 / REL-075 label is "W — modelled capability dependency; system exchange not evidenced". In the diagram source, the semicolon is written as a comma as a syntax precaution.

### 11.2a Logical interaction: identity verification (REL-011)

```mermaid
sequenceDiagram
  participant WF as LBB-11 Orchestration and state
  participant L05 as LBB-05 Verification and screening coordination
  participant X03 as XC-03 Identity verification (A/G)
  participant L06 as LBB-06 Evidence and case assembly
  Note over L05,X03: Interaction category only - request/result (OPS-002 PRC-05). Technical style D/G.
  Note over WF,L05: Order relative to screening (PRC-07) not established - G (PRC-07 precondition, TOQ-012)
  WF->>L05: Validated customer information available (PRC-05 trigger, PRC-04 complete)
  L05->>X03: Verification request - INF-02 (PRC-05.S01) - REL-011
  Note over L05,X03: INF-06 is a candidate request input in PRC-05.S01 - external transmission not confirmed
  X03-->>L05: Result INF-07 (PRC-05.S02), recorded (PRC-05.S03)
  alt Verified
    L05->>WF: Proceed to due diligence (BR-009, PRC-06 trigger)
  else Failed, inconclusive or provider-referred
    L05->>L06: Human review H09 by STK-005 (BR-009, CTL-005, E05) - destination OQ-104 open
  else Provider unavailable
    L05->>WF: Held, no check skipped (E06, BR-034 - W, CTL-006 BASELINE_MITIGATION from open RSK-010)
    Note over L05,WF: Provider fallback - PRC-19.S02 provides for maintaining and invoking fallback arrangements (W). Mechanism, coverage and operating conditions G
  end
```

### 11.2b Logical interaction: screening (REL-014)

```mermaid
sequenceDiagram
  participant WF as LBB-11 Orchestration and state
  participant L05 as LBB-05 Verification and screening coordination
  participant X04 as XC-04 Screening (A/G)
  participant L06 as LBB-06 Evidence and case assembly
  Note over L05,X04: Interaction category only - request/result (OPS-002 PRC-07). Technical style D/G.
  Note over WF,L05: Screening trigger and information G (Q-03). Order relative to PRC-05 not established - G (TOQ-012)
  WF->>L05: Validated customer information available for screening (PRC-07 trigger, PRC-04 complete)
  L05->>X04: Screening request - INF-02 (PRC-07.S01) - REL-014
  X04-->>L05: Results INF-09 incl. potential matches (PRC-07.S02)
  alt Potential match
    L05->>L06: Human disposition DR-03 by STK-008 (AIB-003, BR-012, CTL-008, E07) - held at VS-04 until all dispositioned
  else Provider unavailable
    L05->>WF: Held, no check skipped (E06, BR-034 - W, CTL-006 BASELINE_MITIGATION from open RSK-010)
    Note over L05,WF: Provider fallback - PRC-19.S02 provides for maintaining and invoking fallback arrangements (W). Mechanism, coverage and operating conditions G
  end
  Note over WF: VS-04 exit (ARC-003) needs identity verified AND all alerts dispositioned AND no unresolved escalation - an exit condition, not an ordering
```

### 11.3a Logical interaction: financial-crime escalation hold (REL-017)

```mermaid
flowchart LR
  classDef hold fill:#f8e3dd,stroke:#a4402a,stroke-width:2px,color:#1b1d22
  classDef gap fill:#ffffff,stroke:#6b6f78,stroke-dasharray: 4 3,color:#1b1d22
  REV["LBB-06 reviewer - STK-008<br/>escalation decision DR-04 (PRC-07.S05, human)"] --> L08["LBB-08 Decision and approval management<br/>escalation recorded via REL-066 (CTL-009)"]
  L08 -->|"REL-017 escalation handoff INF-10 (one-way, W)"| X05["XC-05 Financial-crime investigation<br/>Constraint: outside onboarding scope - C SCP-OUT-011<br/>System / interface: A/G"]
  L08 --> HOLD["HELD at verification stage VS-04<br/>BR-013, CTL-009 - W<br/>no transition shown: release condition not established"]:::hold
  X05 -.- G1["Outcome return, callback or status - G (TOQ-005)<br/>XC-05 role at VS-06 - G (TOQ-010)"]:::gap
  HOLD -.- G2["Meaning of resolved - G (TOQ-005)"]:::gap
```

### 11.3b Logical interaction: establishment after release (REL-037, REL-038)

```mermaid
flowchart LR
  classDef det fill:#e8f0fe,stroke:#3b5bdb,color:#1b1d22
  classDef xc fill:#ffffff,stroke:#5a6170,color:#1b1d22
  classDef gap fill:#ffffff,stroke:#6b6f78,stroke-dasharray: 4 3,color:#1b1d22
  GATE["PRC-11.S01 execution gate - deterministic, W<br/>DR-01 approval recorded and every required check and approval complete<br/>DR-02 standing authorisation, CTL-015, AIB-002 C"]:::det
  REQ["PRC-11.S02 establishment of customer and account requested - W<br/>LBB-09 - no AI path, AIB-005 C"]:::det
  GATE --> REQ
  REQ -->|"REL-038 · INF-02 · external interaction"| X02["XC-02 CRM / customer master<br/>Constraint: not replaced - C<br/>System / interface: A/G"]:::xc
  REQ -->|"REL-037 · INF-14 · external interaction"| X01["XC-01 Core banking<br/>Constraint: not replaced - C<br/>System / interface: A/G"]:::xc
  X02 -.- R38["REL-038 result semantics - G"]:::gap
  X01 -.- R37["REL-037 result semantics - G"]:::gap
  ORD["Relative order of REL-037 and REL-038 - G<br/>Whether either branch depends on the other - G<br/>Partial completion and recovery - G<br/>No transaction, rollback, compensation or idempotency established"]:::gap
  REQ -.- ORD
  S34["OPS-002 later steps, W: S03 systems of record establish the customer and the account, S04 controlled activation recorded INF-14<br/>Which external results must be present before S04 - G<br/>Conditional activation - D, DEC-012"]:::det
  REQ -.->|"subsequent process steps - completion condition G"| S34
  E14["OPS-003 E14, W: S03 or S04 does not complete<br/>held at VS-07, exception work item, human resolves DR-08<br/>authority mismatch N-07"]
  S34 -.- E14
```

### 11.4 Logical interaction: governance relationships (REL-076, REL-077, REL-078, REL-079, REL-074/075)

```mermaid
flowchart LR
  classDef xc fill:#ffffff,stroke:#5a6170,color:#1b1d22
  classDef hum fill:#fff8e6,stroke:#8a6a12,color:#1b1d22
  L14["LBB-14 AI oversight and fallback"] -->|"REL-076 · W dependency · INF-21, direction G"| X06["XC-06 MRM / AI governance<br/>No confirmed existence - G"]:::xc
  L01["LBB-01 Applicant interaction and capture<br/>consent recorded internally PRC-01.S02"] -->|"REL-077 · W dependency · INF-03 · direction, trigger, semantics, control, audit, failure G - QR-11, N-16"| X07["XC-07 Data protection and privacy<br/>existence / interface G"]:::xc
  L06["LBB-06 Evidence and case assembly"] -->|"REL-078 · W dependency · INF unnamed G · candidates INF-04, INF-08 P · periods G OQ-011"| X09["XC-09 Records retention<br/>existence / interface G"]:::xc
  L12["LBB-12 Decision and AI audit"] -.->|"audit-record retention - no modelled relationship, G - distinct from REL-078"| X09
  L08["LBB-08 Decision and approval management"] -->|"REL-079 · W dependency · INF-22, direction G"| X08["XC-08 Identity and access management<br/>existence / interface G"]:::xc
  X08 -.->|"validation exchange - P only"| L08
  L05["LBB-05 Verification and screening coordination"] -->|"REL-074 · W - modelled capability dependency, system exchange not evidenced"| X03["XC-03 Identity verification<br/>Constraint: provider not replaced - C<br/>System / interface: A/G"]:::xc
  L05 -->|"REL-075 · W - modelled capability dependency, system exchange not evidenced"| X04["XC-04 Screening<br/>System / interface: A/G"]:::xc
  H14["STK-014 human provider service management - PRC-19, W<br/>CTL-030 BASELINE_MITIGATION, service levels G DEP-004<br/>Provider fallback: PRC-19.S02 W - mechanism, coverage, conditions G"]:::hum
  H14 -.- X03
  H14 -.- X04
```

### 11.5 Failure and governance enforcement

```mermaid
flowchart TB
  classDef w fill:#e2ebf5,stroke:#2f5f8f,color:#1b1d22
  classDef c fill:#e3f2e8,stroke:#2f7d4a,color:#1b1d22
  classDef g fill:#ffffff,stroke:#6b6f78,stroke-dasharray: 4 3,color:#1b1d22
  classDef p fill:#ece4f6,stroke:#6b4a9a,color:#1b1d22
  F1["IF-01 IDV / screening unavailable"] --> R1["Held, no check skipped - E06, BR-034 W<br/>CTL-006 BASELINE_MITIGATION from open RSK-010"]:::w
  R1 -.- G1["Provider fallback: PRC-19.S02 W<br/>mechanism, coverage, operating conditions G"]:::g
  F2["IF-02 Non-clear identity result"] --> R2["Human review H09<br/>BR-009, CTL-005 - W, audit path GAP"]:::w
  F3["IF-03 Potential match"] --> R3["Human disposition DR-03<br/>AIB-003 C, BR-012, CTL-008"]:::c
  F4["IF-04 Escalation unresolved"] --> R4["Held at verification stage<br/>BR-013, CTL-009 - W, release condition G"]:::w
  F5["IF-05 / IF-06 Core or CRM unavailable / partial"] --> R5["No active account outside workflow<br/>AIB-002 C, CTL-015, E14 held at VS-07 - W"]:::c
  R5 -.- G5["Ordering, partial completion, recovery - G"]:::g
  F7["IF-07 Consent integration failure"] -.-> G7["No baseline behaviour - G, QR-11"]:::g
  F8["IF-08 Retention unavailable"] -.-> G8["No baseline behaviour - G, OQ-011"]:::g
  F9["IF-09 Authority validation unavailable"] --> R9["No AI substitute - AIB-001 C"]:::c
  R9 -.- P9["Decision waits - P, delegation G"]:::p
  F10["IF-10 AI governance reporting unavailable"] --> R10["AI fallback independent - AIB-009 C"]:::c
  F11["IF-11 Audit recording failure"] --> R11["AI contributions recorded AIB-007 C, decision rights REQ-036 W"]:::c
  R11 -.- P11["Hold consequential step - P, needs decision, no universal fail-closed rule in baseline"]:::p
  F12["IF-12 Provider service degradation"] --> R12["Detection CTL-030 BASELINE_MITIGATION, STK-014 review PRC-19 - W"]:::w
  R12 -.- G12["Service levels G - DEP-004"]:::g
  NOAI["AIB-005 C: no AI write path to any XC"]:::c
  R5 --- NOAI
```

---

## 12. Traceability Matrix

| REL | Source LBB | Destination XC | Business purpose | SOL / BC / PRC / VS | INF | CTL / AIB | Failure behaviour | Evidence status | Open decision / gap |
|---|---|---|---|---|---|---|---|---|---|
| REL-011 | LBB-05 | XC-03 | Identity verification | SOL-09 / BC-03.01 / PRC-05 / VS-04 | INF-02 in; INF-06 candidate input, transmission not confirmed; INF-07 result | CTL-005, CTL-006 / AIB-005 | Human review of non-clear results; held, no check skipped; fallback per PRC-19.S02 (**W**), mechanism, coverage and conditions **G** | Rel **W**; XC **A/G** (ASM-005); constraint **C** (CON-005) | OQ-007, DEP-004, TOQ-003, TOQ-006, TOQ-012, OQ-104, DEC-011 |
| REL-014 | LBB-05 | XC-04 | Screening | SOL-09 / BC-03.03 / PRC-07 / VS-04 | INF-02 → INF-09 | CTL-006, CTL-008 / AIB-003 | Human disposition; held, no check skipped; fallback per PRC-19.S02 (**W**), mechanism, coverage and conditions **G** | Rel **W**; XC **A/G** (ASM-006) | Q-03, TOQ-012, DEP-004, DEC-006, TOQ-004 |
| REL-017 | LBB-08 | XC-05 | Financial-crime escalation | SOL-12 / BC-03.05 / PRC-07 / VS-04 | INF-10 | CTL-009 / AIB-003 | Held while unresolved; release condition **G** | Rel **W**; XC **A/G**; scope constraint **C** (SCP-OUT-011) | TOQ-005, TOQ-010; C-01 discrepancy |
| REL-037 | LBB-09 | XC-01 | Account establishment and activation | SOL-13 / BC-07.01 / PRC-11 / VS-07 | INF-14 (INF-13 at gate) | CTL-015, CTL-032 / AIB-002, AIB-005 | No activation outside the workflow; E14 held at VS-07, human resolves (N-07) | Rel **W**; constraint **C**; system/interface **A/G** | DEP-003, ASM-003, DEC-012; ordering and partial completion **G** |
| REL-038 | LBB-09 | XC-02 | Customer master creation | SOL-13 / BC-07.01 / PRC-11 / VS-07 | INF-02 | CTL-015, CTL-032 / AIB-002, AIB-005 | As REL-037 | Rel **W**; constraint **C**; system/interface **A/G** | DEP-003, ASM-004; ordering **G** |
| REL-076 | LBB-14 | XC-06 | AI governance reporting dependency | SOL-18 / BC-10.03 / PRC-16 / — | INF-21 (direction **G**) | CTL-024, CTL-026 / AIB-007, AIB-009 | None for reporting; AI fallback independent | Rel **W**; XC **G** | OQ-006, DEP-005, DEC-104, DEC-007 |
| REL-077 | LBB-01 | XC-07 | Modelled consent/privacy dependency | SOL-03 / BC-01.04 / PRC-01 / VS-01–VS-02 | INF-03 (direction **G**) | **none** / — (AIB-008 not applicable) | **G** | Rel **W**; XC **G**; all semantics **G** | QR-11, N-16, DEC-102, ASM-105, ASM-013, TOQ-011, TOQ-012, DEC-011 |
| REL-078 | LBB-06 | XC-09 | Evidence retention dependency | SOL-10 / BC-02.04 / PRC-06 / — | Unnamed (**G**); candidates INF-04, INF-08 (**P**) | none / — | **G** | Rel **W**; XC **G**; semantics **G** | OQ-011, CON-009; LBB-12 audit retention separate (**G**) |
| REL-079 | LBB-08 | XC-08 | Approval authority dependency | SOL-12 / BC-06.02 / PRC-10 / VS-06 | INF-22 (direction **G**) | CTL-014 / AIB-001 | No AI substitute; otherwise **G** | Rel **W** (one-way); XC **G**; validation **P** | DEC-005, OQ-005, DEC-101 |
| REL-074 | LBB-05 | XC-03 | Provider service management (modelled dependency) | SOL-09 / BC-10.05 / PRC-19 / — | None named | CTL-030 / — | Fallback per PRC-19.S02 (**W**); mechanism, coverage and conditions **G** | Rel **W**; human activity **W**; system exchange **G** | DEP-004, DEC-102 |
| REL-075 | LBB-05 | XC-04 | Provider service management (modelled dependency) | SOL-09 / BC-10.05 / PRC-19 / — | None named | CTL-030 / — | Fallback per PRC-19.S02 (**W**); mechanism, coverage and conditions **G** | Rel **W**; human activity **W**; system exchange **G** | DEP-004, DEC-102 |

**Coverage:** 11 of 11 REL identifiers; 10 of 10 relationship groups.

---

## 13. Decisions, Assumptions, Dependencies and Gaps

### 13.1 Carried-forward items

| Item | Type | Integration impact | RELs |
|---|---|---|---|
| OQ-016, OQ-102 | **G** | Existence of systems; current estate | All |
| DEP-003 | **G** | Core banking and CRM interfaces | REL-037, REL-038 |
| DEP-004 | **G** | Provider capabilities, service levels and fallback | REL-011, REL-014, REL-074, REL-075 |
| OQ-007 | **G** | Providers in use | REL-011, REL-014 |
| TOQ-012 | **G** | Order of identity verification and screening (and of consent and pre-qualification) | REL-011, REL-014, REL-077 |
| OQ-104 | **G/D** | Referral destination. HRD-008 required resolution during Task 03 (N-02). | REL-011 |
| DEC-005 | **D** | Approval matrix (INF-22); Task 3 pre-emption (N-01) | REL-079 |
| DEC-011 | **D** | Processing location | REL-011, REL-014, REL-038, REL-077 (**D**); REL-017, REL-037, REL-078 (**Conditional/G**); see §9 |
| OQ-011 | **G** | Retention periods | REL-078; LBB-12 |
| DEC-007 | **D** | AI thresholds and classification | REL-076 |
| OQ-006, DEP-005 | **G** | XC-06 existence and framework | REL-076 |
| DEC-104 | **D** | AI oversight accountability split | REL-076 |
| TOQ-005 | **G** | Escalation release; non-screening fraud route | REL-017 |
| TOQ-010 | **G** | XC-05 role at VS-06 | REL-017 |
| Q-02 | **G** | Exception routes into PRC-09 | REL-037, REL-038 |
| DEP-008, OQ-014 | **G** | Notification channels. Not modelled in ARC-005; not part of this inventory. | — |
| TDEC-008 | **D** | Audit paths for DR-06, DR-07, DR-10, DR-11 (no REL) | — |
| N-16 | **G** | Methodology-version and consent recording | REL-077 |
| QR-11 | **G** | Consent: no control or failure behaviour | REL-077 |

### 13.2 Assumptions

| Assumption | Status |
|---|---|
| ASM-003 (core banking interface) | **A** |
| ASM-004 (CRM) | **A** |
| ASM-005 (IDV providers) | **A** |
| ASM-006 (screening) | **A** |
| ASM-013 (e-consent and e-documents) | **A**, pending confirmation |
| ASM-105 (consent recording) | **A**, pending confirmation |
| TASM-007 (risk mitigations as working-baseline rules) | Relevant to BR-034 / CTL-006 |

### 13.3 Risks

| Risk | Description | RELs |
|---|---|---|
| RSK-008 | Core banking or CRM interfaces cannot support coordination | REL-037, REL-038 |
| RSK-010 | Provider unavailability. **OPEN; the source of CTL-006.** | REL-011, REL-014 |
| RSK-017 | Hosting location | Where DEC-011 applies |
| RSK-006 | Data exposure or over-retention | REL-077, REL-078 |
| RSK-011 | Audit reconstruction | REL-011 (CTL-005 gap) |
| RSK-005 | Design assumptions differ from obligations | REL-077 |
| IRK-01 | Partial establishment leaves XC-01 and XC-02 inconsistent, with no defined recovery | REL-037, REL-038 |
| IRK-02 | Consent changes do not reach the privacy function | REL-077 |
| IRK-03 | XC-06 does not exist, so REL-076 has no counterpart | REL-076 |
| IRK-04 | Evidence and audit records follow different, undefined retention regimes | REL-078 |
| IRK-05 | Treating REL-074 / REL-075 as system interfaces leads to building unneeded integrations | REL-074, REL-075 |
| IRK-06 | Designing an implicit IDV-before-screening gate that the baseline does not establish | REL-011, REL-014 |

---

## 14. Quality and Consistency Review

| Check | Result |
|---|---|
| All 11 REL IDs and 10 groups | **Pass:** §3, §5, §6, §7, §8, §9, §12 and 11.1 list REL-011, 014, 017, 037, 038, 074, 075, 076, 077, 078, 079 |
| Directions | **Pass:** dependency direction from ARC-005; information direction only where OPS-002 evidences it; otherwise **G** (INF-03, INF-21, INF-22, REL-078) |
| No invented systems, interfaces, payloads, protocols or styles | **Pass:** none named; style **D/G** |
| XC status | **Pass:** existence and interface status kept separate from the non-replacement and scope constraints (§3; TC-03) |
| Human decisions and deterministic activation | **Pass** |
| Evidence retention distinct from audit retention | **Pass** (§4 IP-6, §5.8, §8, 11.4) |
| Consent gap | **Pass** (§5.7, §7, §9, IF-07, 11.4) |
| Failure handling evidence-based | **Pass:** C/W, P and G separated. The IF-05 citation correction is flagged (IQ-09). |
| Diagrams consistent with the inventory | **Pass (source level):** in-memory script plus manual cross-read. Rendering not verified. |
| AUTH-029 / AUTH-030 | **Pass:** analysis read-only; this file created under AUTH-030 |

**Issues register (document-local IQ labels; reported, not corrected in the sources)**

| IQ | Issue | Treatment |
|---|---|---|
| IQ-01 | OPS-002 handoff cites REL-016 for XC-05 (C-01). OPS-003 and CTL-009 cite the chain consistently. | Reported; ARC-005 used |
| IQ-02 | CTL-006 is a BASELINE_MITIGATION; BR-034 rests on it (C-07, TASM-007) | **W** with caveat |
| IQ-03 | REL-079 drawn two-way in SAD-003 and in the instruction; ARC-005 is one-way | Dependency **W**; validation **P** |
| IQ-04 | REL-074 / REL-075 are human management activities; earlier analyses could be read as system exchanges | Clarified (F-06, TC-02) |
| IQ-05 | CTL-005 identity-review outcomes have no audit path; not in TDEC-008 | Reported |
| IQ-06 | SAD-003 §10 listed LBB-12 as a REL-078 sender (**P**); ARC-005 supports LBB-06 only | LBB-12 retention kept separate (**G**) |
| IQ-07 | OPS-003 E08 and E14 mark destinations "ESTABLISHED"; the meaning is open (C-06, D-05) | Not relied on |
| IQ-08 | CTL-028 is **PROPOSED** in OPS-007; the earlier IP-6 cited it within a C/W principle | Corrected in IP-6 (F-04) |
| IQ-09 | SAD-003 FS-03 and the earlier IF-05 labelled "hold at VS-07" **P**; OPS-003 E14 establishes it (**W**) | Corrected with citation (CL-09); flagged for human confirmation |
| IQ-10 | Semicolons in sequence-diagram statements (earlier 11.2a / 11.2b) can act as statement separators. Found at source level; not confirmed by rendering. | Removed (CL-12) |
| IQ-11 | Earlier "existence A" for every XC had no ASM basis for XC-05 to XC-09. The TC-03 table now applies: XC-06 to XC-09 **G**; XC-05 **A/G** as instructed, although no ASM covers XC-05. | Made more conservative, never upgraded (CL-13). **Flagged for human confirmation.** |
| IQ-12 | §8 had no row for REL-074 / REL-075 | Row added (CL-15) |

---

## 15. Recommendations for Human Review

1. Commission integration discovery with STK-014, STK-019, STK-008, STK-011, STK-012 and STK-007 to resolve DEP-003, DEP-004, OQ-007 and OQ-016.
2. Answer **TOQ-012**: does screening depend on the identity-verification outcome, and in what order?
3. Decide partial-establishment and recovery behaviour for REL-037 / REL-038 (IF-06), together with DEC-012.
4. Define the escalation release condition (TOQ-005) and any XC-05 outcome return.
5. Decide whether consent needs a control, an audit path and failure behaviour (QR-11), through CLAUDE.md §8.
6. Confirm that REL-074 and REL-075 are management relationships only (IQ-04).
7. Decide whether CTL-005 outcomes need an audit path (IQ-05), alongside TDEC-008.
8. Confirm the IQ-09 citation correction (E14 "held at VS-07") and the IQ-11 XC existence labels.
9. Resolve OQ-104 and DEC-005 before detailed design of REL-011 referrals and REL-079.
10. Record the course roadmap's Task 4 sub-step definitions in a governed source if they are to be relied on.
11. Defer communication-style selection to an authorised design step (§7).

---

## 16. Handover to Task 4.5 — Data Flows

| Item | Content |
|---|---|
| Roadmap wording | Only the title "Task 4.5 — Data Flows" has been supplied. **Its description and expected outputs must be obtained from the roadmap.** They are not in any instruction received or in the repository. |
| Inputs | §8 directions, with **G** where unknown:<br/>• INF-06 is a candidate request input in PRC-05.S01; external transmission not confirmed<br/>• INF-03, INF-21 and INF-22 directions are **G**<br/>• the REL-078 concept is unnamed, with INF-04 and INF-08 as **P** candidates<br/>Also: sensitivity hypotheses; DEC-011 applicability (§9); OQ-011; SAD-006 |
| Open items to carry | IQ-01 to IQ-12; IF-06 to IF-09 and IF-11; IRK-01 to IRK-06; §13.1 |
| Not established | Any physical interface, protocol, payload, timing or ordering |

---

# Part B — Reconciliation Register (F-01 to F-07)

| F | Finding | Affected sections and diagrams | Treatment | Evidence basis | Residual status |
|---|---|---|---|---|---|
| F-01 | Diagram 11.2 implied screening proceeds regardless of the identity outcome | 11.2 → 11.2a / 11.2b; §5.1, §5.2, §6, §7, §12; IRK-06 | REL-011 and REL-014 shown separately. Ordering **G**. VS-04 exit shown as an exit condition, not an ordering. No gate invented. | PRC-07 precondition ("order relative to PRC-05 is not established"); TOQ-012; ARC-003 VS-04 exit criteria; BR-009, CTL-005, E05/H09; AIB-003, BR-012, CTL-008, E07; BR-034, E06, CTL-006 (BASELINE_MITIGATION from RSK-010) | **Addressed.** Ordering stays **G** (TOQ-012); Q-03, OQ-104, TOQ-003 open. |
| F-02 | Diagram 11.3 showed a path out of the escalation hold | 11.3 → 11.3a; §5.3, §6, IF-04, 11.5 | Hold shown as a held state with **no outgoing transition**. No XC-05 outcome message. | BR-013; CTL-009; OPS-002 PRC-07.S05 handoff; ARC-005 REL-017 (one-way) | **Addressed.** Release condition **G** (TOQ-005); TOQ-010 open. |
| F-03 | Diagram 11.3 implied CRM before core banking | 11.3 → 11.3b; §5.4, §5.5, §7, IF-05, IF-06, §12 | Separate branches from PRC-11.S02. Ordering, partial completion and recovery **G**. | AIB-002, AIB-005; CTL-015; PRC-11.S01–S04; CON-002; OPS-003 E14; N-07 | **Addressed.** Ordering and recovery stay **G**. |
| F-04 | IP-6 overstated audit coverage | §4 IP-6; §5.1, §9, IF-11, 11.5; IQ-08 | IP-6 limited to AIB-007, REQ-036 and specific process records. CTL-028 marked PROPOSED. Gaps listed. No fail-closed rule. | AIB-007; REQ-035; REQ-036; CTL-019; CTL-028 (PROPOSED); CTL-005, CTL-006, CTL-030, CTL-033 recording GAPs | **Addressed.** IF-11 proposal remains **P**. |
| F-05 | INF-06 wording inconsistent | §5.1, §8, §12, §16, 11.2a | Standard sentence used throughout | PRC-05.S01 inputs | **Addressed** |
| F-06 | REL-074 / REL-075 shown as possible interfaces | §1, §3, §5.10, §6, §7, §12; 11.1, 11.4; IRK-05 | Kept as **W** DEPENDS_ON_EXTERNAL and labelled modelled dependency. STK-014 PRC-19 activity shown as a separate human node. IDs unchanged. Line treatment corrected by TC-02. | ARC-005 REL-074 / REL-075; PRC-19.S01–S03; CTL-030; DEP-004 | **Addressed.** System exchange stays **G**. |
| F-07 | REL-077 business purpose read as a defined coordination | §5.7, §6, §7, §8, §9, §12; 11.1, 11.4 | Described as a modelled consent/privacy dependency. Direction, trigger, semantics, outcome, control, audit and failure all **G**. AIB-008 excluded. | ARC-005 REL-077; PRC-01.S02; QR-11; N-16 | **Addressed.** All REL-077 semantics stay **G**. |

# Part C — Correction Register (TC-01 to TC-07, final correction and validation)

| TC | Original issue | Sections and diagrams affected | Corrected treatment | Evidence basis | Residual status |
|---|---|---|---|---|---|
| TC-01 | A single global arrow convention, wrong for the sequence, workflow and failure diagrams | §11 preamble; notes on 11.1 and 11.4 | Diagram-specific convention table (§11) | Content of each diagram | Closed |
| TC-02 | REL-074 / REL-075 (**W**) drawn dashed, a style reserved for P / G | 11.1, 11.4, §3, §5.10, §12 | Solid dependency arrows labelled "W — modelled capability dependency; system exchange not evidenced". REL-011 / REL-014 labelled "request/result evidenced". STK-014 as a separate human node. | ARC-005 REL-074 / REL-075; PRC-19.S01–S03; CTL-030; DEP-004 | System exchange **G** |
| TC-03 | "Confirmed" styling on XC-01 to XC-03 could read as confirming the systems exist | 11.1, 11.3a, 11.3b, 11.4, §3 | Neutral `xc` class for all XCs. Constraint and system/interface status on separate lines. §3 sub-table. | CON-002, CON-005, SCP-OUT-011; ASM-003 to ASM-006; OQ-006 | XC-07 to XC-09 change flagged (IQ-11) |
| TC-04 | 11.3b fed XC-01 and XC-02 into a shared "ACT" node, implying a combined completion rule | 11.3b; §5.4, §5.5 | Unordered branches, each ending in "result semantics G". S03–S04 shown separately via a dashed "completion condition G" arrow. DEC-012 **D**. E14 attached as a note. | PRC-11.S01–S04; AIB-002, AIB-005; CTL-015; CON-002; E14; N-07 | Ordering, inter-branch dependency, partial completion and recovery **G** |
| TC-05 | §5.8 named candidate concepts; §8 showed only "unnamed" | §8, §12, 11.4 | REL-078 concept unnamed (**G**); INF-04, INF-08 candidates (**P**), not assigned. LBB-12 audit retention separate. | ARC-005 REL-078; PRC-06.S02 | **G/P**; OQ-011, CON-009 retained |
| TC-06 | §9 showed DEC-011 = **D** for every relationship | §9, §13.1, §5 security rows | Applicability table per relationship (D / Conditional-G / not established) | ARC-005 sensitivity hypotheses (unvalidated); OPS-002 step inputs | DEC-011 unresolved |
| TC-07 | Fallback described inconsistently and partly unqualified | §5.1, §5.2, §5.10, IF-01, IF-12, §12, 11.2a, 11.2b, 11.4, 11.5 | Standard sentence: "The process provides for maintaining and invoking provider fallback arrangements (PRC-19.S02, W). The specific fallback mechanism, provider coverage and operating conditions remain G." | PRC-19.S02; E06; BR-034; CTL-006; DEP-004; TOQ-003 | Mechanism, coverage, conditions, recovery, resumption and in-flight handling **G** |

# Part D — Change Log

| CL | Change | Type |
|---|---|---|
| CL-01 | Diagram 11.2 split into 11.2a (REL-011) and 11.2b (REL-014); ordering notes added | Diagram clarification (F-01); no change to baseline meaning |
| CL-02 | Diagram 11.3 split; 11.3a shows the escalation hold with no exit | Diagram clarification (F-02); removes an unsupported implication |
| CL-03 | 11.3b shows REL-037 and REL-038 as unordered branches | Diagram clarification (F-03); removes an unsupported implication |
| CL-04 | IP-6 rewritten and narrowed; CTL-028 status corrected to PROPOSED | **Correction of overstated meaning** (F-04, IQ-08) |
| CL-05 | INF-06 wording standardised | Editorial (F-05) |
| CL-06 | REL-074 / REL-075 relabelled as modelled dependencies; STK-014 human node added | Clarification (F-06); identifiers and **W** status unchanged |
| CL-07 | REL-077 purpose reworded; REL-077 and REL-078 interaction categories changed from "coordination" to **G** | **Correction of interpretive overreach** (F-07) |
| CL-08 | INF-21 direction changed from "out to XC-06" to **G** | **Correction:** direction not evidenced |
| CL-09 | IF-05 "held at VS-07" cited to OPS-003 E14 (**W**) instead of **P**; E06 fallback invocation (PRC-19.S02) added to IF-01 | **Citation correction from a verified source;** flagged for human confirmation (IQ-09) |
| CL-10 | TOQ-012 and IRK-06 added; VS-04 exit condition stated | Evidence addition (F-01) |
| CL-11 | Source-availability statement added: Task 4.3 Reconciliation Version not available; Task 4.4 working analysis was the session copy | Provenance |
| CL-12 | Semicolons removed from sequence-diagram statements in 11.2a and 11.2b | Syntax correction (IQ-10); rendering not verified |
| CL-13 | XC existence labels: XC-06 to XC-09 **G**; XC-05 **A/G** | More conservative labels (IQ-11); flagged for human confirmation |
| CL-14 | 11.3a XC-05 label aligned to the TC-03 format | Label-only edit |
| CL-15 | §8 row for REL-074 / REL-075 added (IQ-12); IF-12 node added to 11.5 so all twelve IF scenarios appear | Completeness correction |

# Part E — Quality Review Checklist

| # | Check | Result | Evidence and method |
|---|---|---|---|
| 1 | All 11 REL IDs present | **Pass** | Script check of this file plus manual check of §3, §5, §12, 11.1 |
| 2 | All 10 groups present | **Pass** | §5.1 to §5.10 |
| 3 | Inventory, analysis, patterns, information, security, failure, diagrams and traceability agree | **Pass (manual)** | Cross-read per REL. TC-01 to TC-07 applied in every location listed in Part C. |
| 4 | Dependency arrows not presented as information flows | **Pass** | §3 note; §11 conventions; directions in §8 from OPS-002 only |
| 5 | No invented technical style or interface | **Pass** | §7 style **D/G**; no protocol, endpoint or product named |
| 6 | Labels not upgraded or conflated | **Pass, with flagged items** | CL-09 replaces a P with a W citation from OPS-003 E14 (disclosed). CL-13 is more conservative. Both flagged. |
| 7 | F-01 to F-07 and TC-01 to TC-07 addressed or explicitly open | **Pass** | Parts B and C |
| 8 | Governance | **Pass** | Analysis read-only; this file created under AUTH-030 |
| — | Mermaid rendering | **Not verified** | No renderer available; source-level script check only |
| — | Task 4.3 Reconciliation Version consistency | **Not verifiable** | Source not available |

# Part F — Governance Statement

| Item | Position |
|---|---|
| Status | DRAFT repository artefact, created under AUTH-030 (HRD-017), within AUTH-029. Working integration architecture. |
| Formal human approval | Not obtained. Not VALIDATED or APPROVED (README §3). |
| Technology, vendor or protocol selection | None |
| Physical interface or deployment design | Not defined |
| Implementation | Not performed |
| Repository modifications | This file (and its companion SAD-006) was created under AUTH-030. The analysis itself made no other change. |
| Outstanding decisions and information gaps | Explicit (§10, §13, §14, Parts B and C) |

# Task 04.4, Integration Architecture: Working Analysis

## Document control

- Artifact: SOL-004
- Task: Task 04, activity 4.4 (Integration Architecture)
- Version: 0.2
- Status: DRAFT. Working analysis. Ready for human review. Nothing has been approved.
- Approval record: None.
- Date: 2026-11-27
- Change in 0.2 (2026-12-03): section 8 now shows I-4 as an inbound route for IC-06 (client pay codes), per the Task 04.5 review decision (resolves SOL-005 DFF-03). No other change.
- Author: AI-generated draft (Claude Code) for review by the architecture team.
- Inputs: SOL-003 (draft, immediate input), SOL-002 and SOL-001 (draft), BIZ-001 to BIZ-008 and ARC-001 to ARC-007 (working baselines), OPS-002, OPS-003 and OPS-009 (draft, review pending), `Problem statement.md`, the Business Model Canvas blueprint, `product-backlog.md`, epic-01 to epic-06. `tech-stack.md` and `docs/solution-architecture.svg` were treated as context only (DEC-022).

## 1. Executive Summary

This view refines the twelve integration relationships of SOL-003 (I-1 to I-9, IX-01 to IX-03) into a logical integration inventory that states, for each one, what triggers it, what information it carries, what controls it enforces and how it fails, while keeping every protocol, interface and product undecided. The integration architecture is coherent at logical level, but none of its external counterparts is verified: the three critical relationships (I-1, I-2, I-3) cannot move beyond logical design until G-01, G-02, AD-01 and AD-02 are resolved.

Main conclusions [W unless stated]:

- Every relationship except I-8 passes through LBB-16. I-8 has both ends outside the solution boundary and is a boundary observation only (IAF-01).
- The only write to a system of record is I-3, issued by LBB-07 one record at a time after LBB-04 eligibility and LBB-09 approval. No AI path reaches XC-P01, XC-P02, XC-P03 or XC-P04.
- Every failure resolves to a pause, a hold, a visible limitation, a waiting human decision or the manual path. No failure becomes a pass, and no control is skipped. Retry, timeout, recovery and service-level behaviour are not defined anywhere in the baseline (G-04, G-10, DEC-017).
- No communication pattern (synchronous, asynchronous, event, file, batch) is supported by the baseline. Each is recorded as a decision with the evidence needed and the party who holds it.
- Seven matters lack a relationship: user notification, fraud indicators, disputes, tax escalation (SAF-12), the role of XC-P06, a governance relationship with XC-P11 and the location of any AI model used by LBB-12.

The three programme targets remain targets: 65 percent faster activation, 75 percent fewer support touchpoints per 1,000 activations and a 99.8 percent first-time-right rate. Baselines are not agreed (DEC-005).

## 2. Scope, Governance and Sources

### 2.1 Governance and permitted scope

Repository: guided-payroll-activation. Branch: `claude/magical-mayer-itgbof`. Git status at start: one untracked file, the Task 04.4 prompt in `docs/prompts/`; no tracked changes. Permitted scope: read the repository and write this one file. No existing file was changed, no proposed change (PCR, EPC, SPC) was applied, and nothing was committed. [C for the boundary set by the task prompt and CLAUDE.md]

No conflict was found between CLAUDE.md and the prompt. CLAUDE.md names a proposed Google Cloud stack; the prompt forbids technology selection. Both treat the stack as a proposal (DEC-022), so the narrower rule is followed without contradicting CLAUDE.md. CLAUDE.md asks that Mermaid diagrams stay consistent with the SVG; the diagrams here are logical and deliberately do not depict the SVG's physical stack, so no consistency claim is made against it.

### 2.2 Sources

| Source | Use in this view | Status |
| :-- | :-- | :-- |
| CLAUDE.md, README.md, DEC-022 | Governance and style | C |
| `Problem statement.md`, BMC blueprint, backlog, epics | Problem, targets, PA-01 to PA-16 | Verified source; W |
| BIZ-001 to BIZ-008 | CON, OOS, RSK, DEC, DEP, ASM, OQ, AI, AIB | W; AIB "W, binding on approval" |
| ARC-001 to ARC-007 | CAP, VS, VSB-01, BR, CD, PCR-001 to PCR-013 | W |
| OPS-002, OPS-003, OPS-009 | PRC steps and decision points, EXC, Q, A, PCR-014 to PCR-016 | W, draft, review pending |
| SOL-001 | I-1 to I-9, G-01 to G-17, AD-01 to AD-03 | W, draft |
| SOL-002 | XC-P01 to XC-P11, IC-01 to IC-16, IX-01 to IX-03, SG, EAR, EPC | W, draft |
| SOL-003 | LBB, section 9.2, section 10, section 11, FS, Diagram 6, VP, SAF, SPC | W, draft; immediate input |
| `tech-stack.md`, SVG | Context only; not evidence of any interface | Proposal (DEC-022) |

Task 03 Part 2 has not been run, so there is no state model, decision model, requirements catalogue or controls catalogue (G-16). None is invented here.

### 2.3 Status codes and assessment-local references

Status codes follow the prompt: C confirmed, W working baseline, A assumption, G information gap, D decision requiring approval, P proposed interpretation introduced in this analysis (local, never promoted). AIB-001 to AIB-012 are "W, binding on approval"; AIB-005 and AIB-006 remain pending security confirmation (PCR-013).

References from SOL-001 to SOL-003 (I, IX, XC-P, AR, IC, SG, EAR, EPC, G, AD, LBB, LL, VP, FS, SAF, SPC) are assessment-local. This view adds two assessment-local prefixes. They are not repository IDs and must not be copied into a register without review.

| Prefix | Meaning | Range |
| :-- | :-- | :-- |
| IAF | Integration architecture finding or discrepancy | IAF-01 to IAF-10 |
| IPC | Proposed change raised here, recorded in this document only | IPC-01 to IPC-08 |

## 3. Integration Context and Boundaries

### 3.1 Zones

The zones are those of SOL-003 section 4.2, unchanged.

| Zone | Contents | Integration role | Status |
| :-- | :-- | :-- | :-- |
| Client users and source data | STK-001, STK-002, STK-005, STK-006, STK-003; XC-P05; XC-P06 | XC-P05 supplies untrusted source data (I-4); XC-P06 role as a source unknown | XC-P05 A (ASM-004); XC-P06 G |
| Solution boundary | LBB-01 to LBB-16 | LBB-16 mediates every external exchange | W; placement D (AD-01) |
| Payroll provider environment | XC-P01, XC-P02, XC-P03, XC-P04, XC-P07, XC-P08 | Validation and dry run (I-1, I-2), commit (I-3), reference reads (I-5, I-6), hand-off boundary (I-8) | W for existence of XC-P01 to XC-P04; XC-P07, XC-P08 A; details G (G-01, G-02, G-11) |
| Enterprise functions | XC-P10, XC-P11, approval authority, record-keeping facility, measurement sources | Identity (IX-02), approval (IX-01), evidence (IX-03), measurement (I-9); XC-P11 has no relationship | G-13, G-15; D (DEC-007, DEC-008, DEC-023) |
| External providers | XC-P09 | Verification or statutory data (I-7) | G, may not exist (G-12, DEC-004) |

### 3.2 Integration points

| LBB | Integration point | External counterpart | Reference |
| :-- | :-- | :-- | :-- |
| LBB-02 | Receives source input | XC-P05 | I-4 |
| LBB-03 | Reads pay-code and hierarchy references | XC-P07, XC-P08 | I-5, I-6 |
| LBB-05 | Requests validation, dry run and verification | XC-P03, XC-P09 | I-1, I-2, I-7 |
| LBB-07 | Issues per-record commit | XC-P01 or XC-P04 | I-3 |
| LBB-09 | Obtains authorised decisions | Approval authority | IX-01 |
| LBB-10 | Receives identity assertion and role attributes | XC-P10 | IX-02 |
| LBB-14 | Supplies evidence | Record-keeping facility | IX-03 |
| LBB-15 | Receives measurement inputs | Measurement sources | I-9 |
| LBB-16 | Mediates all of the above | All | All except I-8 (IAF-01) |
| None | Boundary observation | XC-P01 to XC-P02 | I-8 |

LBB-11 and LBB-12 have no external integration point in the baseline. LBB-12 interacts only with LBB-11 (SOL-003 section 8.2). See section 6.13 for the AI model location gap.

### 3.3 Evidence caution

A logical relationship records a need, not a deployed interface. None of XC-P01 to XC-P11, the approval authority, the record-keeping facility or the measurement sources has a verified interface, owner or endpoint in the baseline. Their existence and interfaces remain A or G unless a source says otherwise. The non-replacement and non-redesign constraints hold: XC-P02 and XC-P03 are not redesigned (OOS-002) and XC-P06 is not replaced (OOS-003). [C]

## 4. Integration Principles and Evidence Rules

Principles carried from SOL-003 section 3.3 and the binding rules, applied to integration [W unless stated]:

1. Single mediation: every exchange with an external capability passes through LBB-16, which is a logical responsibility, not a platform or middleware product (OOS-014).
2. Single write path: I-3 is the only write to a system of record. It is issued by LBB-07 per record, after LBB-04 eligibility and LBB-09 approval (BR-001, BR-003, BR-008, AIB-007).
3. Untrusted inbound: source data and AI output are untrusted until deterministic checks pass (SG-08). Reference data from I-5 and I-6 is treated as authoritative only for the purpose it serves; its authority depends on ASM-005 and ASM-010.
4. Limitation is never a pass: a check that cannot be evaluated is a visible limitation (EXC-09).
5. Fail safe: an unavailable external capability pauses or holds the affected work. Controls are never skipped to keep throughput.
6. AI independence: no stage waits on AI; AI unavailability triggers the manual path (CON-006, AIB-012). No AI integration path reaches XC-P01 to XC-P04.
7. Record isolation: a failing record is isolated and others continue (CON-003, BR-002); corrected records are revalidated on their own (BR-005).
8. No historical data in any direction (CON-007, OOS-001). No jurisdiction or compliance assumed (CON-005, DEC-001, OQ-002). No fixed error-rate threshold (CON-008).
9. Logical only: interaction categories are named; communication styles, payloads, timing and volumes are not.

Evidence rules: every material statement carries a status code and a source. Where the baseline is silent, the statement is G or P with the reason. A, G, D and P are never promoted.

## 5. Integration Inventory

Each relationship is recorded against the thirteen attributes required by the prompt. "Named" IC concepts come from SOL-002; anything else is marked unnamed. Directions match SOL-003 section 10.

### 5.1 I-1 Statutory and configuration validation

| Attribute | Content |
| :-- | :-- |
| 1 Reference, status | I-1, LBB-05 to XC-P03 via LBB-16. W need; XC-P03 W for existence; engine identity and authority G-02, D (DEC-015) |
| 2 Purpose | Obtain authoritative findings on data and configuration before commit. CAP-019, CAP-035 to CAP-038, CAP-026 (revalidation). VS-03, and VS-05 through the revalidation loop |
| 3 Source, destination | Request LBB-05 to XC-P03; findings XC-P03 to LBB-05. Both directions supported by SOL-003 |
| 4 Trigger | PRC-03 S2 to S6; revalidation of a corrected record from PRC-05 S8 to PRC-03 S1. PRC-03 S1 is human-triggered with deterministic execution (SAF-05) [W] |
| 5 Information | Out: IC-01 to IC-05 for candidate records, shaped by IC-09 and IC-10 [W for IC-01 to IC-05; P for the role of IC-09, IC-10]. Back: IC-11 findings per record and field, with limitations [W]. Field-level content G (G-05, DEC-009) |
| 6 Interaction | Request and result |
| 7 Outcome, consumer | Findings to LBB-04 for severity and eligibility, held in LBB-13, shown through LBB-01, routed by LBB-06 to LBB-08 |
| 8 Controls | CON-002, CON-005, BR-001, SG-08, AIB-011, EXC-09. XC-P03 not replaced (OOS-002) [C] |
| 9 Security | IC-01 to IC-05 leave the boundary; minimisation to what the check needs is P (CON-004, SG-02). Classification unvalidated. Engine location and residency G (G-03) |
| 10 Failure | FS-01: engine unavailable or rule not evaluable gives a limitation, never a pass; record not eligible for that check (EXC-09) [W] |
| 11 Gaps | Engine identity and interface (G-02); completeness signal for a result (P need, G content); retry, timeout, ordering, volume (G-04, G-10, DEC-017); escalation of unresolved tax findings (Q-03) |
| 12 Dependencies | DEP-001, DEP-008; DEC-015, DEC-001; validate engine identity with statutory engine owners |
| 13 AD-01 | Logically the same in both options. Under option A, XC-P01 may already reach XC-P03, so I-1 may be realised through XC-P01 (G-01, G-02); under option B, LBB-16 reaches XC-P03 by a route not yet known [P] |

### 5.2 I-2 Non-committing dry run

| Attribute | Content |
| :-- | :-- |
| 1 Reference, status | I-2, LBB-05 to XC-P03 via LBB-16. W need; dry-run support A (ASM-006, DEP-004); scope D (DEC-016) |
| 2 Purpose | Show what activation would do without a live effect. CAP-021; VS-03; supports BO-004 per SOL-003 |
| 3 Source, destination | Request LBB-05 to XC-P03; results and limitations back |
| 4 Trigger | PRC-03 S9, human-triggered with deterministic execution (SAF-05). Repeat for corrected records D (Q-07) |
| 5 Information | Out: candidate records (IC-01 to IC-05 as mapped) [W]. Back: IC-11 dry-run results with limitations [W]. What the dry run must reproduce D (DEC-016) |
| 6 Interaction | Request and result, non-committing |
| 7 Outcome, consumer | Results to LBB-05 and LBB-13; reviewed by a person at PRC-03 S10; gate at PRC-03 D2 if required (Q-06) |
| 8 Controls | BR-006 no live effect; CON-002; EXC-10; SG-08 |
| 9 Security | As I-1. Assurance that the dry run has no live effect must come from XC-P03 owners (G-02) |
| 10 Failure | FS-02: partial or unavailable dry run shows limitations; whether activation may proceed is D (DEC-006, DEC-016, Q-06) [W, D] |
| 11 Gaps | Dry-run capability itself (ASM-006); scope (DEC-016); gate status (Q-06, SAF-09); proof of no live effect; timing and volume (G-04) |
| 12 Dependencies | DEP-004, DEP-001; DEC-015, DEC-016, DEC-006; Q-06, Q-07 |
| 13 AD-01 | As I-1 |

### 5.3 I-3 Per-record activation commit

| Attribute | Content |
| :-- | :-- |
| 1 Reference, status | I-3, LBB-07 to XC-P01 or XC-P04 via LBB-16. W need; per-record commit and safe repeat G-01; system of record D (AD-02) |
| 2 Purpose | Activate each eligible, approved record exactly once. CAP-023, CAP-024; VS-04 |
| 3 Source, destination | Commit LBB-07 to XC-P01 or XC-P04; outcome back. Whether XC-P04 is a direct target G (IAF-03, DEP-005) |
| 4 Trigger | PRC-04 S4, after PRC-04 S2 and D1 approval; recovery at PRC-04 S7 and D3 |
| 5 Information | Out: the eligible profile, an unnamed concept drawing on mapped IC-01 to IC-05 and IC-09 [P]; eligibility (IC-11) and approval (IC-14) are preconditions checked by LBB-07, whether they are transmitted is G. Back: IC-12 per-record outcome [W] |
| 6 Interaction | Commit and outcome, once per record |
| 7 Outcome, consumer | IC-12 to LBB-06 (progress, routing), LBB-13 (status), LBB-14 (evidence), LBB-15 (reporting) |
| 8 Controls | BR-001, BR-003, BR-008, CON-002, CON-003, AIB-007; human approval through LBB-09 (DEC-007) |
| 9 Security | The only write to a system of record; least privilege for the commit path is P (SG-02). Evidence on each commit (IC-12 with approval reference, SOL-003 section 11) |
| 10 Failure | FS-05 isolate one failed record (EXC-12); FS-03 commit unavailable: pause, keep eligibility and approvals; FS-04 unknown or partial outcome: hold for safe-retry check (EXC-14, PRC-04 D3); FS-12 interrupted processing: keep completed outcomes, resume or abandon D (DEC-011, Q-02) [W, D] |
| 11 Gaps | Safe repeat and duplicate detection (G-01); recovery owner (Q-05); retry policy (DEC-017); how an unknown outcome is confirmed (G-01); outcome content (G); ordering, volume, concurrency (G-04) |
| 12 Dependencies | DEP-005; AD-01, AD-02, DEC-017, DEC-011; validate with XC-P01 owner (STK-004 per G-01) |
| 13 AD-01 | Option A: commit is local to XC-P01 and LBB-16 involvement becomes internal. Option B: an external exchange per record through LBB-16, with a risk of two systems of record if AD-02 is not settled (EAR-03) |

### 5.4 I-4 Source data intake

| Attribute | Content |
| :-- | :-- |
| 1 Reference, status | I-4, XC-P05 to LBB-02 via LBB-16. W need; source A (ASM-004); input methods D (DEC-009); formats G (G-05, OOS-013) |
| 2 Purpose | Admit external payroll exports for a batch. CAP-011; VS-01 |
| 3 Source, destination | XC-P05 to LBB-02. Who initiates (user supplies input, or solution obtains it) G |
| 4 Trigger | PRC-01 S3, a human step by STK-001 or STK-002 |
| 5 Information | IC-01 to IC-07 as admitted [W]. Required fields D (DEC-009, DEC-012). No historical payroll data (CON-007) [C] |
| 6 Interaction | Inbound intake of source input |
| 7 Outcome, consumer | LBB-02 inspects structure (PRC-01 S4, D1), creates IC-08 and IC-09, hands records to LBB-13 |
| 8 Controls | SG-08, CON-001, CON-004, CON-007, OOS-001 |
| 9 Security | Entire sensitive record set enters here; classification unvalidated; handling of rejected input and its retention G (DEC-008) |
| 10 Failure | FS-06: unreadable input gives a specific file-level reason; no record processing (EXC-01) [W] |
| 11 Gaps | Methods, formats, size limits (G-05, G-04); whether XC-P06 is a direct source (IAF-10); delivery surface (DEC-003, G-06) |
| 12 Dependencies | DEP-006; ASM-004; DEC-009, DEC-012, DEC-003 |
| 13 AD-01 | No logical difference; the intake surface may differ (DEC-003) |

### 5.5 I-5 Pay-code catalogue

| Attribute | Content |
| :-- | :-- |
| 1 Reference, status | I-5, XC-P07 to LBB-03 via LBB-16. A (ASM-010, DEP-002); owner and existence G-11 |
| 2 Purpose | Map client pay codes to authoritative payroll pay codes. CAP-014; VS-02 |
| 3 Source, destination | XC-P07 to LBB-03; read only |
| 4 Trigger | PRC-02 S4 |
| 5 Information | IC-06 pay-code reference [W, A] |
| 6 Interaction | Read of reference data |
| 7 Outcome, consumer | LBB-03 maps recognised codes; unknown codes go to manual resolution (PRC-02 S6) or, if enabled, a masked catalogue extract goes to LBB-11 for AI-002 |
| 8 Controls | BR-004, AIB-005, AIB-009 |
| 9 Security | Low sensitivity expected but unvalidated; masked use by LBB-11 only |
| 10 Failure | FS-07: catalogue unavailable leaves pay codes unresolved and visible, never guessed (EXC-03, BR-004) [W] |
| 11 Gaps | Owner and existence (G-11); currency of the reference used (P need, G content); timing (G) |
| 12 Dependencies | DEP-002; ASM-010; DEC-012 |
| 13 AD-01 | Option A may reuse a catalogue already held by XC-P01 (G-01, G-11) [P]; option B reads it externally |

### 5.6 I-6 Entity hierarchy

| Attribute | Content |
| :-- | :-- |
| 1 Reference, status | I-6, XC-P08 to LBB-03 via LBB-16. A (ASM-005, DEP-003); D (DEC-013); G-11 |
| 2 Purpose | Resolve entity hierarchy, inheritance and effective values. CAP-016; CAP-017 jurisdiction "I-6 or G" per SOL-003 section 14; VS-02 |
| 3 Source, destination | XC-P08 to LBB-03; read only |
| 4 Trigger | PRC-02 S7; PRC-02 S8 if jurisdiction comes from the hierarchy (G, IAF-09) |
| 5 Information | IC-07 entity data and hierarchy [W, A] |
| 6 Interaction | Read of reference data |
| 7 Outcome, consumer | LBB-03 assigns entities and effective values with source linkage (IC-10) |
| 8 Controls | BR-004, SG-07; AI-005 inference of hierarchy stays rejected [W] |
| 9 Security | Organisational structure; classification unvalidated |
| 10 Failure | FS-07: hierarchy unavailable leaves assignments unresolved and visible (EXC-04, BR-004) [W] |
| 11 Gaps | Authoritative source (DEC-013, G-11); jurisdiction reference source (G-03, IAF-09); RSK-009 mitigation depends on it |
| 12 Dependencies | DEP-003; ASM-005; DEC-013, DEC-001 |
| 13 AD-01 | As I-5 |

### 5.7 I-7 Verification or statutory-data providers

| Attribute | Content |
| :-- | :-- |
| 1 Reference, status | I-7, LBB-05 to XC-P09 via LBB-16. G (G-12): provider may not exist; D (DEC-004, DEP-006) |
| 2 Purpose | Verify banking details or obtain statutory data if a governed provider exists. CAP-038; VS-03 |
| 3 Source, destination | Request LBB-05 to XC-P09; result back [P for the return path, implied by "banking or statutory data"] |
| 4 Trigger | PRC-03 S6, if any. A trigger for statutory data is not recorded (G, IAF-08) |
| 5 Information | IC-04 banking data [W]; statutory data is an unnamed concept [G]; result folds into IC-11 [P] |
| 6 Interaction | Request and result |
| 7 Outcome, consumer | LBB-05 then LBB-04 |
| 8 Controls | SG-12 governed before use; CON-004; BR-009 |
| 9 Security | Banking data leaving the provider environment to a third party is the highest exposure in the inventory [P]; governance by XC-P11 owners (G-15) |
| 10 Failure | Absent or unavailable: limitation (SOL-003 section 10) [W]. Whether a missing verification blocks eligibility is D (DEC-006, DEC-004) |
| 11 Gaps | Existence, identity, governance, residency (G-12, G-03, G-15) |
| 12 Dependencies | DEP-006, DEP-009; DEC-004 |
| 13 AD-01 | No logical difference |

### 5.8 I-8 Hand-off to first live payroll

| Attribute | Content |
| :-- | :-- |
| 1 Reference, status | I-8, XC-P01 to XC-P02. Boundary only; in scope D (DEC-021, Q-04); XC-P02 not redesigned (OOS-002) [C] |
| 2 Purpose | Mark where activation ends and the first live payroll begins. VSB-01; no CAP |
| 3 Source, destination | XC-P01 to XC-P02. Both are outside the solution boundary, so LBB-16 does not mediate it (IAF-01) |
| 4 Trigger | After PRC-06 S8 per SOL-003; any trigger beyond that G |
| 5 Information | Activated cohort, an unnamed concept [G] |
| 6 Interaction | Boundary hand-off |
| 7 Outcome, consumer | XC-P02; the solution may only report cohort readiness through LBB-15 [P] |
| 8 Controls | OOS-002, CON-007 |
| 9 Security | Not assessed; outside the boundary |
| 10 Failure | Not designed (SOL-003 section 10) |
| 11 Gaps | Whether in scope (DEC-021); whether unresolved records may proceed (Q-04) |
| 12 Dependencies | DEC-021, Q-04 |
| 13 AD-01 | Internal to the provider environment in both options |

### 5.9 I-9 Outcome measurement

| Attribute | Content |
| :-- | :-- |
| 1 Reference, status | I-9, measurement sources to LBB-15 via LBB-16. D (DEC-023); baselines not agreed (DEC-005); sources A (ASM-011) and not an XC-P (IAF-05) |
| 2 Purpose | Measure outcomes against the three targets, if in scope. CAP-030 (provisional); VS-06 |
| 3 Source, destination | Sources to LBB-15 |
| 4 Trigger | PRC-06 S7, itself conditional on DEC-023 (SAF-10, SPC-06) |
| 5 Information | Operational and support data, unnamed [G]; produces IC-16 [D] |
| 6 Interaction | Measurement intake |
| 7 Outcome, consumer | IC-16 to STK-004 and STK-003 |
| 8 Controls | OOS-018 no analytics product; CON-004 if support data holds personal data [P] |
| 9 Security | Support case data may contain personal data; classification unvalidated |
| 10 Failure | Unavailable: measures not reported; activation unaffected [W] |
| 11 Gaps | Sources, owners, cohorts, windows (DEC-005, DEP-007) |
| 12 Dependencies | DEP-007; ASM-011; DEC-023, DEC-005 |
| 13 AD-01 | Option A may draw on XC-P01 records; option B must obtain them externally [P] |

### 5.10 IX-01 Approval authority

| Attribute | Content |
| :-- | :-- |
| 1 Reference, status | IX-01, LBB-09 to approval authority via LBB-16. D (DEC-007, Q-01); G-07; approval authority not an XC-P (IAF-05) |
| 2 Purpose | Make reserved decisions authorised and attributable. CAP-031, CAP-032; CAP-015 gate (SAF-03, SPC-01) |
| 3 Source, destination | LBB-09 to the authority; decision and deciding person back. SOL-003 lists LBB-09 as sender; the decision flows the other way (IAF-07) |
| 4 Trigger | PRC-02 S10 and D3; PRC-03 D2 if reserved; PRC-04 S2 and D1; PRC-05 S6 and D3 |
| 5 Information | Back: IC-14 approvals with the deciding person [W, proposed PCR-010]. Out: the item to be decided, unnamed [G] |
| 6 Interaction | Authority check and decision capture |
| 7 Outcome, consumer | IC-14 to LBB-07 (pre-commit check), LBB-08 (bulk and sensitive fixes), LBB-14 (evidence) |
| 8 Controls | SG-03, AIB-007, AIB-008; no default approval [W] |
| 9 Security | Decider identity relies on IX-02; non-repudiation not claimed [P] |
| 10 Failure | FS-11: unavailable or undefined authority, decision waits; records eligible, not activated (EXC-18, EXC-19) [W] |
| 11 Gaps | Authority model, delegation, separation of duties (DEC-007, Q-01, G-07); whether the authority is a person in LBB-01 or an enterprise function (G) |
| 12 Dependencies | DEP-008 for policy owner availability [P]; DEC-007, PCR-010, PCR-012 |
| 13 AD-01 | Option A reuses XC-P01 approvals if they exist (G-01, G-07); option B relies on an external authority through LBB-16 |

### 5.11 IX-02 Identity provider

| Attribute | Content |
| :-- | :-- |
| 1 Reference, status | IX-02, XC-P10 to LBB-10 via LBB-16. G (G-13) |
| 2 Purpose | Authenticate users and supply role attributes. CAP-033; all VS |
| 3 Source, destination | XC-P10 to LBB-10 |
| 4 Trigger | Every user interaction (SOL-003 section 10); PRC-06 S5, D1 for detail access |
| 5 Information | Identity and role attributes, unnamed [G] |
| 6 Interaction | Identity assertion |
| 7 Outcome, consumer | LBB-10 access decisions for LBB-01; attribution for LBB-09 and LBB-14 |
| 8 Controls | SG-01, SG-02, BR-009, CON-004 |
| 9 Security | No anonymous path; tenant isolation G-14; role model G |
| 10 Failure | Unavailable: no access, no anonymous path [W]. Effect on work already in progress G |
| 11 Gaps | Identity source (G-13); role model; tenancy (G-14) |
| 12 Dependencies | DEP-009; PCR-010 |
| 13 AD-01 | Option A reuses XC-P01 roles; option B uses XC-P10 through LBB-16 |

### 5.12 IX-03 Record-keeping or audit facility

| Attribute | Content |
| :-- | :-- |
| 1 Reference, status | IX-03, LBB-14 to record-keeping facility via LBB-16. Facility may not exist (G-09); scope and retention D (DEC-008); not an XC-P (IAF-05) |
| 2 Purpose | Retain evidence beyond the solution if required. CAP-029, CAP-034; VS-06 and throughout (A-06) |
| 3 Source, destination | LBB-14 to the facility |
| 4 Trigger | SOL-003 says "every recorded event". That describes recording in LBB-14; when evidence is supplied to the facility is G (IAF-04) |
| 5 Information | IC-15 [W]; scope D (DEC-008) |
| 6 Interaction | Evidence recording |
| 7 Outcome, consumer | The facility; reviewers (STK-006) per DEC-008 |
| 8 Controls | SG-09, SG-10, AIB-008, AIB-010, OOS-016, OOS-017 |
| 9 Security | IC-15 inherits the highest sensitivity it references (SOL-002); retention periods not set (OOS-017) |
| 10 Failure | FS-14 and SAF-08 propose holding an action whose evidence cannot be recorded; the baseline does not confirm this (SPC-05) [P via SOL-003] |
| 11 Gaps | Existence, events, viewing rights, retention, export (G-09, DEC-008) |
| 12 Dependencies | DEP-009; DEC-008 |
| 13 AD-01 | Option A may use XC-P01 audit facilities if any (G-01); option B holds evidence in the solution and may supply it to IX-03 |

LBB-14 activation history and any enterprise record-keeping and retention capability are separate. LBB-14 is not described as immutable (OOS-016), and no retention period is set (OOS-017). [C]

## 6. Relationship-Specific Analysis

### 6.1 I-1

Findings return per record and field (PRC-03 S8), so a finding on one record cannot change another record's status (BR-002). An unavailable engine and a rule that cannot be evaluated produce the same outcome: a visible limitation and a record that is not eligible for that check (FS-01, EXC-09). The engine that is authoritative is unknown (G-02, DEC-015), so I-1 may resolve to more than one counterpart; this view keeps one relationship and records the plurality as G. Whether a result is complete enough to treat absent findings as "no findings" is not defined; the safe reading, until decided, is that an incomplete result is a limitation [P].

### 6.2 I-2

The dry run must have no live effect (BR-006). Partial or unavailable results show limitations (FS-02, EXC-10). Whether activation may proceed after a limited dry run is D (DEC-006, DEC-016, Q-06). SAF-09 applies: OPS-002 places the dry-run gate (PRC-03 D2) on the main path while Q-06 leaves it open, so I-2 is shown as conditional in every diagram here. Whether a corrected record repeats the dry run is Q-07.

### 6.3 I-3

LBB-07 commits once per eligible record, checking immediately before commit that eligibility is current and approval is recorded (SOL-003 section 7.5). One failure is isolated (FS-05, EXC-12). An unavailable commit pauses (FS-03). An unknown or partial outcome holds the record for a safe-retry check by a person (FS-04, EXC-14, PRC-04 D3), because assuming success or failure would risk a duplicate or a lost activation (BR-008). Interrupted processing keeps completed outcomes (FS-12); resume or abandon is D (DEC-011, Q-02). Safe repeat depends on XC-P01 (G-01); retry policy and the recovery owner are open (DEC-017, Q-05).

### 6.4 I-4

Everything arriving through I-4 is untrusted (SG-08). LBB-02 separates file problems from record problems: an unreadable input yields a specific file-level reason and no record processing (FS-06, EXC-01). Inputs that carry prior pay runs or year-to-date balances are out of scope (CON-007, OOS-001); how such content is detected and rejected is G.

### 6.5 I-5 and I-6

Both are authoritative reads. When either source is unavailable, affected mappings and assignments stay unresolved and visible, never guessed (FS-07, EXC-03, EXC-04, BR-004). AI-005 inference of hierarchy stays rejected; AI-002 may suggest pay codes only through LBB-11 and only as advice. Authority depends on ASM-005 and ASM-010; if either fails, the relationship has no counterpart and the affected capability needs a manual source, which the baseline does not describe (G-11).

### 6.6 I-7

I-7 is used only if a provider exists and is governed before use (SG-12, DEC-004). Otherwise the check is a limitation. No provider is assumed.

### 6.7 I-8

Boundary only, not designed (OOS-002, DEC-021). It is retained in the inventory so that the boundary stays visible, not because the solution integrates with XC-P02.

### 6.8 I-9

Optional. Its unavailability never affects activation (DEC-023). The measurement sources are not identified; they are not XC-P capabilities and may be manual records (ASM-011).

### 6.9 IX-01

There is no default approval. When the authority is unavailable or undefined, the decision waits and the records stay eligible but not activated (FS-11, EXC-18, EXC-19). No approval matrix, delegation rule or separation-of-duties rule is assumed (DEC-007, Q-01).

### 6.10 IX-02

No access without authentication and no anonymous path. The identity source and role model are not assumed (G-13, G-14).

### 6.11 IX-03

FS-14 and SAF-08 propose that an action whose evidence cannot be recorded is held. The baseline does not confirm this (SPC-05). This view keeps it as P and distinguishes two cases: failure to record in LBB-14 (FS-14 applies, as proposed) and failure to supply evidence to IX-03 while LBB-14 holds it (behaviour G, DEC-008).

### 6.12 Unmodelled routes (SAF-12)

| Route | Basis | Status | Evidence needed |
| :-- | :-- | :-- | :-- |
| User notification when a batch needs attention | PA-09 progress implies a need; LBB-06 attention states | G; channel unknown | Product owner: whether notification is required and to whom |
| Suspected fraud or risk indicators | EXC-22, Q-09 | G (G-17) | Owner of risk investigation |
| Disputes | EXC-23, Q-10 | G (G-17) | Dispute owner and escalation |
| Unresolved tax finding escalation | Q-03 | G; depends on DEC-001 | Jurisdiction, then compliance owner |

No relationship ID is created for these. IPC-05 proposes that reviewers decide whether each becomes a relationship.

### 6.13 Other boundary questions

XC-P06 Client HRIS: the baseline names it only as not to be replaced (OOS-003). Whether it is a direct source, or only an upstream origin of XC-P05 exports, is G. I-4 stays XC-P05 to LBB-02 (IPC-08).

XC-P11 governance functions: SOL-003 shows XC-P11 supplying policy to LBB-10 (Diagram 1) and its catalogue entry for LBB-10 reads "XC-P10, XC-P11 via LBB-16 (IX-02)", but IX-02 is identity only. Masking policy (SG-06, AIB-006) and AI governance (SG-12) need an owner (G-15). Whether this is an integration relationship or an organisational approval is G (IAF-02, IPC-01).

AI model provider: LBB-12 is reached only through LBB-11. The baseline does not say where any model runs. If it runs outside the solution boundary, an exchange would cross the boundary on a path that LBB-16 does not mediate, which conflicts with LBB-16's stated responsibility and with SG-12 [G, IAF-06]. Governance needed before any such use: AIB-001 justification and DEC-014, masking and minimisation before any model call (AIB-005, AIB-006, pending PCR-013), processing location (G-03, DEC-001), provider governance (SG-12, G-15) and recording of each suggestion (AIB-010). No relationship from LBB-12 to any XC-P is introduced (IPC-02).

## 7. Logical Communication and Interaction Patterns

The baseline supports interaction categories only. It does not support any choice of synchronous or asynchronous exchange, API, event, batch, queue or file transfer. "Asynchronous processing" in CAP-022 and epic-04 describes the user's experience of batch processing, not an integration protocol. [W]

| Ref | Interaction category | Initiator | Pattern status | Evidence needed and from whom |
| :-- | :-- | :-- | :-- | :-- |
| I-1 | Request and result | LBB-05 | G | What XC-P03 offers and permits: statutory engine owners (G-02) |
| I-2 | Request and result, non-committing | LBB-05 | G | Dry-run capability and proof of no live effect: statutory engine owners (G-02, ASM-006) |
| I-3 | Commit and outcome, per record | LBB-07 | G; D (AD-01, AD-02) | Per-record commit, safe repeat, outcome confirmation: XC-P01 owner (G-01, DEP-005) |
| I-4 | Inbound intake | User step; mechanism G | D (DEC-009, DEC-003) | Supported input methods: product owner and clients (G-05) |
| I-5 | Read of reference data | LBB-03 | G | Catalogue owner and access (G-11) |
| I-6 | Read of reference data | LBB-03 | G | Hierarchy owner and access (G-11, DEC-013) |
| I-7 | Request and result | LBB-05 | G; D (DEC-004) | Whether a provider exists (G-12) |
| I-8 | Boundary hand-off | XC-P01 | Not designed | Only if DEC-021 brings it in scope |
| I-9 | Measurement intake | G | D (DEC-023) | Sources and owners (DEC-005, DEP-007) |
| IX-01 | Authority check and decision capture | LBB-09 | D (DEC-007) | Authority model: STK-003 or the accountable owner (G-07) |
| IX-02 | Identity assertion | User sign-in | G | Identity provider (G-13) |
| IX-03 | Evidence recording | LBB-14 | D (DEC-008) | Facility existence and scope (G-09, G-15) |

Logical expectations that hold whatever pattern is chosen [W]: a result must identify the record and field it concerns (I-1, I-2); an outcome must identify the record it concerns and be distinguishable from "no outcome received" (I-3); unavailability must be reported explicitly, never silently (LBB-16 responsibility). These are needs, not interface specifications.

## 8. Information Exchanged and Data Dependencies

| IC | Concept | Relationships | Direction | Status |
| :-- | :-- | :-- | :-- | :-- |
| IC-01 | Employee identity data | I-4 in; I-1, I-2, I-3 out | In and out | W; classification unvalidated |
| IC-02 | Compensation data | I-4 in; I-1, I-2 out | In and out | W |
| IC-03 | Tax withholding data | I-4 in; I-1, I-2 out | In and out | W |
| IC-04 | Banking data | I-4 in; I-1, I-7 out | In and out | W; I-7 G |
| IC-05 | Benefit data | I-4 in; I-1 out | In and out | W |
| IC-06 | Pay-code reference | I-5 in; I-4 in for client pay codes | In | A (ASM-010); I-4 route W |
| IC-07 | Entity data and hierarchy | I-6 in (and I-4 for client entities) | In | A (ASM-005) |
| IC-11 | Findings; dry-run results with limitations | I-1, I-2 in; I-7 result [P] | In | W |
| IC-12 | Per-record activation outcome | I-3 in | In | W |
| IC-14 | Approvals with deciding person | IX-01 | In | Proposed (PCR-010) |
| IC-15 | Activation history, AI suggestions, decisions | IX-03 out | Out | W; scope D (DEC-008) |
| IC-16 | Outcome measures | Produced from I-9 inputs | Internal | D (DEC-023) |

IC-08, IC-09, IC-10 and IC-13 stay internal; IC-09 and IC-10 shape what leaves through I-1 to I-3 [P].

Unnamed concepts, recorded as G for Task 04.5: the eligible profile (I-3), the activated cohort (I-8), operational and support data (I-9), the decision request (IX-01), identity and role attributes (IX-02), statutory data from providers (I-7).

Not resolved here and carried to Task 04.5: payload content, data ownership (EPC-05), classification, residency (G-03, DEC-001), retention (DEC-008, OOS-017), and the system of record (AD-02). No historical payroll data moves in any direction (CON-007). [C, G, D]

## 9. Security, Privacy and Governance Controls

### 9.1 Control mapping

| Ref | SG | AIB | BR | CON, OOS | Access and approval |
| :-- | :-- | :-- | :-- | :-- | :-- |
| I-1 | SG-02, SG-08 | AIB-011 | BR-001 | CON-002, CON-004, CON-005, OOS-002 | Deterministic; no human approval in the exchange |
| I-2 | SG-08 | AIB-011 | BR-006 | CON-002, OOS-002 | Gate D (Q-06) |
| I-3 | SG-02, SG-03 | AIB-007 | BR-001, BR-002, BR-003, BR-008 | CON-002, CON-003 | LBB-09 approval before commit (DEC-007) |
| I-4 | SG-08 | None | None specific | CON-001, CON-004, CON-007, OOS-001, OOS-013 | User role per DEC-007 |
| I-5 | SG-07 | AIB-005, AIB-009 | BR-004 | None specific | Read only |
| I-6 | SG-07 | AIB-009 | BR-004 | None specific | Read only; AI-005 rejected |
| I-7 | SG-12 | None | BR-009 | CON-004, OOS-010 | Provider governed before use (DEC-004) |
| I-8 | None | None | None | OOS-002 | Not designed |
| I-9 | None | None | None | OOS-018 | Per DEC-023 |
| IX-01 | SG-03 | AIB-007, AIB-008 | None | None specific | Authority D (DEC-007) |
| IX-02 | SG-01, SG-02 | None | BR-009 | CON-004 | Precondition for all access |
| IX-03 | SG-09, SG-10, SG-12 | AIB-008, AIB-010 | None | OOS-016, OOS-017 | Viewing rights D (DEC-008) |

### 9.2 Cross-cutting concerns

Least privilege: each relationship should carry only what its purpose needs, and only LBB-07 may write (SG-02, AIB-007) [W need, P for per-relationship minimisation]. No AI writes to systems of record: LBB-11 and LBB-12 have no integration edge; accepted suggestions re-enter LBB-04 and LBB-05 as data (AIB-004). Masking before any model call: LBB-11 with policy from LBB-10 (SG-06, AIB-006, pending PCR-013); the policy owner is G-15. Tenant isolation: required by inference for any relationship carrying client data, but no requirement exists (G-14). Data residency and AI processing location: unknown (G-03, DEC-001); I-1, I-2, I-7 and any model use are most affected. Retention: not set (DEC-008, OOS-017). Audit scope: DEC-008, G-09. Human accountability: every reserved decision records the deciding person (SG-03, AIB-008). Data classifications are unvalidated. No regulatory or statutory compliance is claimed.

## 10. Failure Handling and Operational Resilience

| Case | Ref | C or W behaviour | P behaviour introduced or carried | Unknown |
| :-- | :-- | :-- | :-- | :-- |
| Statutory engine unavailable | I-1 | Limitation, never a pass; record not eligible for that check (FS-01, EXC-09) | Incomplete result treated as limitation (6.1) | Re-run trigger, escalation (Q-03) |
| Dry run partial or unavailable | I-2 | Limitations shown (FS-02, EXC-10) | None | Whether activation proceeds (DEC-006, DEC-016, Q-06) |
| Commit unavailable | I-3 | Pause; keep eligibility and approvals (FS-03) | None | Retry (DEC-017), recovery owner (Q-05) |
| Commit outcome unknown or partial | I-3 | Hold for safe-retry check; never assume success or failure (FS-04, EXC-14, PRC-04 D3) | None | Safe repeat support (G-01) |
| Single-record commit failure | I-3 | Isolate; others continue (FS-05, EXC-12, CON-003, BR-002) | None | Failure reasons returned (G) |
| Processing interrupted | I-3 | Keep completed outcomes (FS-12) | None | Resume or abandon (DEC-011, Q-02) |
| Source unreadable | I-4 | File-level reason (FS-06, EXC-01) | None | Format rules (G-05) |
| Reference source unavailable | I-5, I-6 | Unresolved and visible (FS-07, EXC-03, EXC-04) | None | Currency of reference (G) |
| Provider absent or unavailable | I-7 | Limitation (SOL-003 section 10) | None | Blocking effect (DEC-006) |
| Approval authority unavailable | IX-01 | Decision waits; no default (FS-11) | None | Delegation (DEC-007) |
| Identity provider unavailable | IX-02 | No access; no anonymous path | None | Effect on in-progress work (G) |
| Record-keeping or audit failure | IX-03 | None confirmed | Hold the action (FS-14, SAF-08, SPC-05); IX-03 export failure G (6.11) | DEC-008 |
| Measurement source unavailable | I-9 | Measures not reported; activation unaffected | None | Sources (DEC-005) |
| AI service unavailable | None; via LBB-11 | Manual path; no stage waits (FS-08, CON-006, AIB-012) | None | Model location (IAF-06) |

No retry count, timeout, compensation, rollback, recovery time, recovery point, availability or service-level target is set (G-04, G-10, DEC-017). Rollback of a committed activation is not described anywhere in the baseline and is not introduced here [G].

## 11. Integration Architecture Diagrams

All diagrams use Mermaid 8.8.0 compatible syntax: `graph` and `sequenceDiagram`, quoted labels, `classDef` and `class` statements, no `:::` shorthand, no bidirectional edges. Boxes are logical responsibilities and modelled capabilities, never systems, APIs, queues or products. Dashed borders mark assumed or unverified capabilities, consistent with SOL-003 Diagram 6.

### 11.1 Diagram 1: Integration context

```mermaid
graph LR
    %% SOL-004 Diagram 1. DRAFT. Logical only. Solid border = existence W, dashed = A or G.
    classDef sol fill:#e8f0fe,stroke:#1a56db
    classDef conf fill:#ffffff,stroke:#1a56db
    classDef unv fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef gap fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    subgraph SOL [Solution boundary - inside XC-P01 or separate service, AD-01 open]
        B02["LBB-02 Intake"]
        B03["LBB-03 Mapping and context"]
        B05["LBB-05 Validation and simulation"]
        B07["LBB-07 Per-record commit"]
        B09["LBB-09 Approval enforcement"]
        B10["LBB-10 Access and data protection"]
        B11["LBB-11 AI mediation"]
        B12["LBB-12 Optional AI - suggests only"]
        B14["LBB-14 History and evidence"]
        B15["LBB-15 Reporting and measurement"]
        B16["LBB-16 Integration coordination"]
    end
    subgraph PRV [Payroll provider environment]
        P01["XC-P01 Payroll management system - W, G-01"]
        P04["XC-P04 Payroll data model - W, DEP-005"]
        P02["XC-P02 Payroll engine - not redesigned OOS-002"]
        P03["XC-P03 Statutory engines - not redesigned, G-02"]
        P07["XC-P07 Pay-code catalogue - A ASM-010"]
        P08["XC-P08 Entity hierarchy - A ASM-005"]
    end
    subgraph CLI [Client sources]
        P05["XC-P05 Client source systems - A ASM-004"]
        P06["XC-P06 Client HRIS - not replaced, source role G"]
    end
    subgraph ENT [Enterprise functions]
        P10["XC-P10 Identity provider - G-13"]
        P11["XC-P11 Governance functions - G-15, no relationship ID"]
        APR["Approval authority - D DEC-007"]
        REC["Record-keeping facility - D DEC-008"]
        MSR["Measurement sources - D DEC-023"]
    end
    P09["XC-P09 Providers - G-12, may not exist"]
    GAI["AI model location - G, IAF-06"]
    GRT["Notification, fraud, dispute, escalation routes - G, SAF-12"]
    P05 -->|"I-4 untrusted"| B16
    P06 -.->|"source role G"| P05
    B16 --> B02
    P07 -->|"I-5"| B16
    P08 -->|"I-6"| B16
    B16 --> B03
    B05 --> B16
    B16 -->|"I-1 validation"| P03
    B16 -.->|"I-2 dry run, no live effect"| P03
    B16 -.->|"I-7 if a provider exists"| P09
    B07 --> B16
    B16 -->|"I-3 per-record commit"| P01
    P01 --- P04
    P01 -.->|"I-8 boundary only, DEC-021"| P02
    B09 --> B16
    B16 -->|"IX-01"| APR
    P10 -->|"IX-02"| B16
    B16 --> B10
    B14 --> B16
    B16 -.->|"IX-03 if facility exists"| REC
    MSR -.->|"I-9 if DEC-023"| B16
    B16 -.-> B15
    P11 -.->|"policy, no relationship ID"| B10
    B10 -->|"masking policy"| B11
    B11 -.->|"masked input"| B12
    B12 -.->|"suggestion"| B11
    class B02,B03,B05,B07,B09,B10,B11,B12,B14,B15,B16 sol
    class P01,P04,P02,P03 conf
    class P05,P06,P07,P08,P09,P10,P11,APR,REC,MSR unv
    class GAI,GRT gap
```

GAI and GRT are deliberately unconnected: they are gaps, not relationships. LBB-12 connects only to LBB-11. No AI node has an edge to LBB-16 or to any XC-P. Under AD-01 option A, the exchanges between LBB-16 and XC-P01 become internal to XC-P01.

### 11.2 Diagram 2a: I-1 validation interaction

```mermaid
sequenceDiagram
    participant L06 as LBB-06 Orchestration
    participant L05 as LBB-05 Validation
    participant L16 as LBB-16 Integration
    participant P03 as XC-P03 Statutory engines
    participant L04 as LBB-04 Rules
    L06->>L05: Validate candidate records, PRC-03 S2 to S6
    L05->>L16: Request findings for candidates, IC-01 to IC-05
    L16->>P03: Validation request, I-1
    alt Result received
        P03-->>L16: Findings per record and field, IC-11
        L16-->>L05: Findings, untrusted until checked SG-08
    else Engine unavailable or rule not evaluable
        L16-->>L05: Explicit unavailability
        Note over L05: Limitation recorded, never a pass EXC-09
    end
    L05->>L04: Findings and limitations
    L04-->>L06: Severity and eligibility per record, policy DEC-006
    Note over L04,L06: Record with a limitation is not eligible for that check
```

### 11.3 Diagram 2b: I-2 dry run interaction

```mermaid
sequenceDiagram
    participant U as STK-001 Payroll administrator
    participant L05 as LBB-05 Validation
    participant L16 as LBB-16 Integration
    participant P03 as XC-P03 Statutory engines
    participant L09 as LBB-09 Approval
    U->>L05: Start dry run, PRC-03 S9
    L05->>L16: Non-committing request, I-2
    L16->>P03: Dry run, no live effect BR-006
    alt Complete result
        P03-->>L16: Results, IC-11
    else Partial or unavailable
        P03-->>L16: Partial results or no result
        Note over L16: Limitations made visible FS-02
    end
    L16-->>L05: Results with limitations
    L05-->>U: Review results, PRC-03 S10
    opt Dry-run gate if required, Q-06 and SAF-09
        U->>L09: Gate decision, PRC-03 D2
        Note over L09: Proceeding after limitations is D, DEC-006 DEC-016
    end
```

### 11.4 Diagram 2c: I-3 per-record commit interaction

```mermaid
sequenceDiagram
    participant L06 as LBB-06 Orchestration
    participant L07 as LBB-07 Commit
    participant L04 as LBB-04 Rules
    participant L09 as LBB-09 Approval
    participant L16 as LBB-16 Integration
    participant P01 as XC-P01 or XC-P04
    participant O as STK-005 Operations user
    L06->>L07: Next eligible record, PRC-04 S4
    L07->>L04: Confirm eligibility is current
    L07->>L09: Confirm approval recorded
    alt Not eligible or not approved
        Note over L07: Record not committed, others continue
    else Eligible and approved
        L07->>L16: Commit one record, I-3
        L16->>P01: Commit
        alt Success
            P01-->>L16: Outcome, IC-12
            L16-->>L07: Activated
        else Record rejected
            P01-->>L16: Failure for this record
            L16-->>L07: Isolate record FS-05 EXC-12
        else Commit unavailable
            L16-->>L07: Unavailable
            Note over L07: Pause, keep eligibility and approvals FS-03
        else Outcome unknown or partial
            L16-->>L07: No confirmed outcome
            Note over L07: Hold record FS-04 EXC-14
            L07->>O: Safe-retry check, PRC-04 D3, G-01
        end
    end
    L07-->>L06: Per-record status, BR-002
```

### 11.5 Diagram 2d: IX-01 approval interaction

```mermaid
sequenceDiagram
    participant L06 as LBB-06 Orchestration
    participant L09 as LBB-09 Approval
    participant L16 as LBB-16 Integration
    participant A as Approval authority DEC-007
    participant L14 as LBB-14 History
    L06->>L09: Reserved decision needed
    Note over L09: PRC-02 D3, PRC-03 D2 if reserved, PRC-04 D1, PRC-05 D3
    L09->>L16: Request decision, IX-01
    L16->>A: Item for decision, content G
    alt Authority available and defined
        A-->>L16: Decision with deciding person, IC-14
        L16-->>L09: Decision
        L09->>L14: Record decision and decider, AIB-008
        L09-->>L06: Approved or not approved EXC-19
    else Authority unavailable or undefined
        L16-->>L09: Unavailable
        Note over L09,L06: Decision waits, no default approval FS-11 EXC-18
    end
```

### 11.6 Diagram 3: Failure and governance enforcement

```mermaid
graph TD
    %% SOL-004 Diagram 3. DRAFT. No retry, timeout or service target implied G-04 G-10 DEC-017.
    classDef hold fill:#fff4e5,stroke:#b7791f
    classDef hum fill:#e6f4ea,stroke:#137333
    classDef gap fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    F1["I-1 engine unavailable or not evaluable"] --> LIM["Limitation, never a pass - EXC-09"]
    F2["I-2 dry run partial or unavailable"] --> LIM
    F7["I-7 provider absent or unavailable"] --> LIM
    F5["I-5 I-6 reference unavailable"] --> UNR["Unresolved and visible - BR-004"]
    F4["I-4 input unreadable"] --> FIL["File-level reason - EXC-01"]
    F3["I-3 commit unavailable"] --> PAU["Pause, keep eligibility and approvals - FS-03"]
    F6["I-3 outcome unknown or partial"] --> HLD["Hold record - FS-04"]
    F8["I-3 one record rejected"] --> ISO["Isolate record, others continue - BR-002"]
    F9["Processing interrupted"] --> KEP["Keep completed outcomes - FS-12"]
    F10["IX-01 authority unavailable"] --> WAI["Decision waits, no default - FS-11"]
    F11["IX-02 identity unavailable"] --> NOA["No access, no anonymous path"]
    F12["LBB-14 or IX-03 recording fails"] --> P14["Hold action - proposed only SAF-08 SPC-05"]
    F13["AI unavailable via LBB-11"] --> MAN["Manual path, no stage waits - AIB-012"]
    F14["I-9 source unavailable"] --> NMS["Measures not reported, activation unaffected"]
    LIM --> NEL["Record not eligible for that check"]
    NEL --> HRV["Human review - STK-001"]
    UNR --> HRV
    FIL --> HRV
    ISO --> REM["VS-05 remediation, single-record revalidation BR-005"]
    HLD --> SRC["Safe-retry check STK-005 - PRC-04 D3"]
    PAU --> SRC
    KEP --> RES["Resume or abandon - D DEC-011 Q-02"]
    LIM --> GD["Proceed after limitation - D DEC-006 DEC-016 Q-06"]
    SRC --> G01["Safe repeat support - G-01"]
    SRC --> G17["Retry and recovery policy - D DEC-017 Q-05"]
    MAN --> HRV
    class LIM,UNR,FIL,PAU,HLD,ISO,KEP,WAI,NOA,NEL hold
    class HRV,SRC,MAN,REM hum
    class P14,GD,G01,G17,RES gap
```

### 11.7 Rendering status

The diagrams were checked by reading only, against Mermaid 8.8.0 syntax. They were not rendered. Points checked: diagram types `graph` and `sequenceDiagram`; subgraphs with bracketed titles; quoted node and edge labels; `classDef` and `class` statements; no `:::` shorthand; no bidirectional edges; no semicolons in sequence messages; `alt`, `else`, `opt` and `Note over` blocks closed.

## 12. Traceability Matrix

| Ref | Source | Destination | Purpose | CAP / VS / PRC | IC | Controls | Failure | Evidence status | Open |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| I-1 | LBB-05 | XC-P03 | Statutory and configuration validation | CAP-019, CAP-035 to CAP-038, CAP-026 / VS-03, VS-05 / PRC-03 S2 to S6 | IC-01 to IC-05, IC-11 | BR-001, SG-08, AIB-011 | FS-01, EXC-09 | W; engine G | DEC-015, G-02, DEP-001 |
| I-2 | LBB-05 | XC-P03 | Non-committing dry run | CAP-021 / VS-03 / PRC-03 S9, S10, D2 | IC-01 to IC-05, IC-11 | BR-006, SG-08, AIB-011 | FS-02, EXC-10 | A (ASM-006) | DEC-016, Q-06, Q-07, DEP-004 |
| I-3 | LBB-07 | XC-P01 or XC-P04 | Per-record commit | CAP-023, CAP-024 / VS-04 / PRC-04 S4, S7, D3 | IC-12; profile unnamed | BR-001, BR-003, BR-008, SG-03, AIB-007 | FS-03, FS-04, FS-05, FS-12, EXC-12, EXC-14 | W; G-01 | AD-01, AD-02, DEC-017, DEC-011, Q-02, Q-05 |
| I-4 | XC-P05 | LBB-02 | Source intake | CAP-011 / VS-01 / PRC-01 S3 | IC-01 to IC-07 | SG-08 | FS-06, EXC-01 | A (ASM-004) | DEC-009, G-05, DEP-006 |
| I-5 | XC-P07 | LBB-03 | Pay-code reference | CAP-014 / VS-02 / PRC-02 S4 | IC-06 | BR-004, SG-07, AIB-009 | FS-07, EXC-03 | A (ASM-010) | G-11, DEP-002 |
| I-6 | XC-P08 | LBB-03 | Entity hierarchy | CAP-016, CAP-017 / VS-02 / PRC-02 S7 | IC-07 | BR-004, SG-07, AIB-009 | FS-07, EXC-04 | A (ASM-005) | DEC-013, G-11, DEP-003 |
| I-7 | LBB-05 | XC-P09 | Verification or statutory data | CAP-038 / VS-03 / PRC-03 S6 | IC-04; statutory data unnamed | BR-009, SG-12 | Limitation | G (G-12) | DEC-004, DEP-006 |
| I-8 | XC-P01 | XC-P02 | Hand-off boundary | VSB-01 / after PRC-06 S8 | Cohort unnamed | None | Not designed | D | DEC-021, Q-04 |
| I-9 | Measurement sources | LBB-15 | Outcome measurement | CAP-030 / VS-06 / PRC-06 S7 | IC-16 | None | Measures not reported | D | DEC-023, DEC-005, ASM-011, DEP-007 |
| IX-01 | LBB-09 | Approval authority | Approval authority | CAP-031, CAP-032, CAP-015 gate / VS-02 to VS-05 / PRC-02 D3, PRC-03 D2, PRC-04 D1, PRC-05 D3 | IC-14 | SG-03, AIB-007, AIB-008 | FS-11, EXC-18, EXC-19 | D | DEC-007, Q-01, G-07 |
| IX-02 | XC-P10 | LBB-10 | Identity | CAP-033 / all VS / every interaction | Attributes unnamed | SG-01, SG-02, BR-009 | No access | G (G-13) | G-13, G-14 |
| IX-03 | LBB-14 | Record-keeping facility | Evidence | CAP-029, CAP-034 / VS-06 / PRC-06 S3, S4 | IC-15 | SG-09, SG-10, AIB-008, AIB-010 | FS-14 proposed | D | DEC-008, G-09, SPC-05 |

## 13. Decisions, Assumptions, Dependencies and Gaps

### 13.1 Decisions requiring approval [D]

| Decision | Integration effect |
| :-- | :-- |
| AD-01 | Whether I-3 and parts of I-5, I-6, IX-01 to IX-03 are internal to XC-P01 or external |
| AD-02 | Single system of record for I-3; risk of two copies (EAR-03) |
| DEC-001 | Residency and statutory scope for I-1, I-2, I-7 and any model use |
| DEC-004 | Whether I-7 exists |
| DEC-005 | I-9 baselines |
| DEC-006 | Blocking effect of limitations from I-1, I-2, I-7 |
| DEC-007, Q-01 | IX-01 authority model |
| DEC-008 | IX-03 scope, viewing, retention, export; FS-14 policy |
| DEC-009 | I-4 input methods |
| DEC-011, Q-02 | Resume or abandon after I-3 interruption |
| DEC-013 | I-6 source |
| DEC-014 | Whether LBB-12 exists and where any model runs |
| DEC-015, DEC-016 | I-1 and I-2 engine and dry-run scope |
| DEC-017, Q-05 | I-3 retry, recovery and recovery owner |
| DEC-021, Q-04 | I-8 scope; cohorts with unresolved records |
| DEC-023 | I-9 scope |
| Q-03 | Tax finding escalation route |
| Q-06, Q-07 | I-2 gate and repeat for corrections |
| Q-08 | Not-applicable fields affect I-1 findings |
| Q-09, Q-10 | Fraud and dispute routes |

### 13.2 Assumptions [A]

ASM-004 (I-4 exports), ASM-005 (I-6 source exists), ASM-006 (I-2 dry run possible), ASM-010 (I-5 catalogue exists), ASM-011 (I-9 measurable from records). Role assignments A-02 to A-06 support routing and recovery (A-04 for STK-005 recovery).

### 13.3 Dependencies

| DEP | Statement | Relationships |
| :-- | :-- | :-- |
| DEP-001 | Authoritative validation rules and statutory engine identified | I-1 |
| DEP-002 | Authoritative pay-code catalogue and mapping rules identified | I-5 |
| DEP-003 | Authoritative entity hierarchy source identified | I-6 |
| DEP-004 | Statutory engine supports non-committing execution | I-2 |
| DEP-005 | Access to the existing payroll activation workflow and data model | I-3; AD-01 |
| DEP-006 | Source-system, statutory-data or verification providers identified | I-4, I-7 |
| DEP-007 | Support and implementation case data available for the KPI-002 baseline | I-9 |
| DEP-008 | Payroll or compliance owner available to define blocking policy and rules | I-1, I-2 policy; IX-01 [P] |
| DEP-009 | Approved privacy and security controls for activation data | All, chiefly IX-02, IX-03, I-7, LBB-11 |

### 13.4 Information gaps [G]

| Gap | Integration effect |
| :-- | :-- |
| G-01 | I-3 per-record commit, safe repeat, outcome confirmation; option A extensibility |
| G-02 | I-1, I-2 engine identity and dry-run support |
| G-03 | Residency and processing location for I-1, I-2, I-7, model use |
| G-04 | Volumes, batch size, concurrency for every relationship |
| G-05 | I-4 formats and required fields |
| G-07 | IX-01 authority and separation of duties |
| G-09 | IX-03 events, rights, retention, export |
| G-10 | Availability, recovery and response targets |
| G-11 | I-5, I-6 owners and existence |
| G-12 | I-7 providers |
| G-13 | IX-02 identity provider |
| G-14 | Tenant isolation across all client data exchanges |
| G-15 | XC-P11 owners; masking and AI governance |
| G-16 | State model for held, paused and uncertain records |
| G-17 | Fraud and dispute routes |

Not specified anywhere and listed as gaps for every relationship: payload content, endpoints, ownership of the counterpart, service levels, retry, timeout, ordering, idempotency mechanism and recovery.

### 13.5 Carried findings and proposed changes

Carried from SOL-003: PCR-013 (AIB-005, AIB-006 pending), SAF-08 (FS-14 not confirmed), SAF-09 (dry-run gate), SAF-12 (unmodelled routes).

Integration findings, assessment-local:

| IAF | Finding | Sources |
| :-- | :-- | :-- |
| IAF-01 | I-8 has both ends outside the boundary, so "all relationships pass through LBB-16" does not hold for it | SOL-003 section 10, Diagram 6 |
| IAF-02 | LBB-10 catalogue cites "XC-P11 via LBB-16 (IX-02)", but IX-02 is identity; XC-P11 has no relationship ID | SOL-003 section 5.2, Diagram 1 |
| IAF-03 | I-3 destination is "XC-P01 or XC-P04", while Diagram 6 draws I-3 to XC-P01 only | SOL-003 section 10, Diagram 6 |
| IAF-04 | IX-03 trigger "every recorded event" describes recording in LBB-14, not supply to the facility | SOL-003 section 10 |
| IAF-05 | Approval authority, record-keeping facility and measurement sources are not XC-P capabilities and are unverified | SOL-002, SOL-003 |
| IAF-06 | Any model outside the boundary would be reached by LBB-12 without LBB-16 mediation | SOL-003 sections 5.2, 8.2; SG-12 |
| IAF-07 | IX-01 lists LBB-09 as sender, but the decision flows from the authority | SOL-003 section 10 |
| IAF-08 | I-7 trigger covers banking (PRC-03 S6) only; no trigger is recorded for statutory data | SOL-003 section 10 |
| IAF-09 | CAP-017 jurisdiction source is "I-6 or G"; no relationship covers jurisdiction reference data | SOL-003 section 14 |
| IAF-10 | XC-P06 role as a source is unknown | SOL-002, OOS-003 |

Proposed changes, recorded here only and not applied:

| IPC | Proposed change | Rationale |
| :-- | :-- | :-- |
| IPC-01 | Decide whether XC-P11 needs a governance relationship for masking and AI policy, and correct the LBB-10 reference | IAF-02, G-15 |
| IPC-02 | Under DEC-014, decide where any model runs; if outside the boundary, decide how the crossing is governed with LBB-11 as sole mediator and without an LBB-12 to XC-P edge | IAF-06, SG-12 |
| IPC-03 | Describe I-8 as a boundary observation outside LBB-16 | IAF-01 |
| IPC-04 | Separate the LBB-14 recording trigger from the IX-03 supply trigger | IAF-04 |
| IPC-05 | Decide whether notification, fraud, dispute and tax escalation each need a relationship | SAF-12, G-17 |
| IPC-06 | Confirm whether XC-P04 is a direct commit target | IAF-03, DEP-005, AD-02 |
| IPC-07 | Identify the jurisdiction reference source for CAP-017 | IAF-09, G-03 |
| IPC-08 | Confirm with clients whether XC-P06 is a direct source | IAF-10 |

## 14. Quality and Consistency Review

| Check | Result |
| :-- | :-- |
| All twelve relationships present with exact references and SOL-003 directions | Yes; IX-01 return direction noted (IAF-07) |
| Every source and destination traces to an LBB or XC-P, or is an explicit gap | Yes; approval authority, record-keeping facility and measurement sources marked (IAF-05) |
| Triggers and information only where supported | Yes; unsupported items marked G |
| Communication patterns logical, not technical | Yes; section 7 |
| XC-P status A or G where appropriate; non-replacement intact | Yes; XC-P02, XC-P03 not redesigned, XC-P06 not replaced |
| Human decisions, deterministic eligibility, per-record activation intact | Yes |
| No AI integration path to a system of record | Yes; LBB-12 connects only to LBB-11 |
| Limitation never a pass; no control skipped | Yes; section 10 and Diagram 3 |
| Activation history and enterprise retention not conflated | Yes; section 5.12 and 6.11 |
| Missing payload, endpoint, ownership, service-level, retry, timeout, recovery details listed | Yes; section 13.4 |
| Diagram and inventory identifiers consistent | Yes, checked by reading |
| Only SOL-004 created; nothing committed | Yes |

## 15. Recommendations for Human Review

Highest priority first:

1. Close G-01 with the XC-P01 owner (per-record commit, safe repeat, outcome confirmation) and decide AD-01 and AD-02; I-3 cannot be refined without them.
2. Close G-02 with statutory engine owners and decide DEC-015 and DEC-016; I-1 and I-2 depend on them.
3. Decide DEC-007 and Q-01 so that IX-01 has an authority model.
4. Name governance owners (G-15), confirm AIB-005 and AIB-006 (PCR-013) and decide IPC-01 and IPC-02, including where any model runs (DEC-014, G-03).
5. Decide DEC-006 so the blocking effect of limitations from I-1, I-2 and I-7 is known.
6. Decide DEC-017, Q-05, DEC-011 and Q-02 for recovery and interruption handling.
7. Decide SPC-05 under DEC-008 and IPC-04 for evidence recording behaviour.
8. Confirm the reference sources (G-11, IPC-07) and the input methods (DEC-009, G-05).
9. Decide IPC-05 for the SAF-12 routes, and DEC-004, DEC-021 and DEC-023 for I-7, I-8 and I-9.
10. Obtain volume and service expectations (G-04, G-10) before any pattern or resilience choice.

## 16. Handover to Task 04.5

The Task 4 learning guide names activity 4.5 Data Flows: trace important information flows, identifying origin, destination, purpose, transformation or validation needs, dependencies and relevant security considerations. Expected output: Logical Data Flow Models.

| Item | Content |
| :-- | :-- |
| Carry forward | The integration inventory in section 5; relationship-level IC concepts in section 8; the traceability matrix in section 12 |
| Unnamed concepts to resolve | Eligible profile, activated cohort, operational and support data, decision request, identity and role attributes, statutory data |
| Not resolved by Task 04.4 | Payload content, data ownership, classification, residency, retention |
| Gaps and decisions | Sections 13.1 to 13.5, chiefly AD-02, DEC-001, DEC-008, G-03, G-09, G-14 |

## 17. Validation Notes

What was checked:

- SOL-003 was read in full. Relationship references, directions, triggers and failure behaviour were taken from its sections 9.2, 10, 11, 12 and Diagram 6.
- DEC-001 to DEC-023, DEP-001 to DEP-009 and the relevant ASM statements were checked against BIZ-005; Q-01 to Q-10 against OPS-009; G-01 to G-17 against SOL-001; XC-P01 to XC-P11, IC-14 to IC-16, IX-01 to IX-03 and SG-12 against SOL-002.
- No technology, vendor, product, protocol, API style, interface, payload, retention period, jurisdiction, volume or service target is named or implied.
- AI is described only as suggesting. No relationship gives AI a path to validation, approval, commit or a system of record.
- Target metrics are stated as targets with baselines not agreed.
- Only this file was created. No existing file was changed. Nothing was committed.

What was not fully checked:

- OPS-002 and OPS-003 were used through SOL-003 rather than reread line by line; PRC step and EXC references follow SOL-003.
- ARC artifacts, BIZ-001 to BIZ-004 and BIZ-006 to BIZ-008 were used through SOL-001 to SOL-003.
- The six Mermaid diagrams were checked by reading only and were not rendered.

## Task 04.4, Integration Architecture

- Status: Working integration architecture analysis.
- Authorisation: Task 04 working analysis under CLAUDE.md and DEC-022; no separate authorisation record exists.
- Formal human approval: Not obtained.
- Technology, vendor and protocol selection: None.
- Physical interface and deployment design: Not defined.
- Implementation: Not performed.
- Repository modifications: One new file, SOL-004. No existing file changed.
- Outstanding decisions and information gaps: Explicitly identified.

The central design principle is:

Business Capability → Logical Building Block → Integration Relationship → Information Exchanged → Control Enforcement → Failure Handling → Evidence Status

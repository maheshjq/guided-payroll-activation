# Task 04.6, Architecture Diagrams: Working Analysis

## Document control

- Artifact: SOL-006
- Task: Task 04, activity 4.6 (Architecture Diagrams)
- Version: 0.1
- Status: DRAFT. Working analysis. Ready for human review. Nothing has been approved.
- Approval record: None.
- Date: 2026-12-03
- Author: AI-generated draft (Claude Code) for review by the architecture team.
- Inputs: SOL-005 version 0.2 (immediate input), SOL-004 version 0.2, SOL-003 version 0.2, SOL-002 and SOL-001 (unreviewed drafts), BIZ-003, BIZ-005, BIZ-007, ARC-002, ARC-006, ARC-007, OPS-002, OPS-003, OPS-009, the Task 4 learning guide. `tech-stack.md` and `docs/solution-architecture.svg` were not used as a basis for any diagram (DEC-022, prompt rule 6).

## 1. Executive Summary

This pack presents the Task 04.1 to 04.5 architecture as eight logical diagrams, split into fifteen Mermaid views where one view would hide relationships, with every node and edge labelled by its source identifier and evidence status. The diagrams agree with each other and with SOL-003 to SOL-005 on building blocks, information concepts, relationships and controls, but they show, rather than settle, the open placement (AD-01), system of record (AD-02), approval authority (DEC-007), recording and retention (DEC-008) and jurisdiction (DEC-001) decisions.

Main conclusions [W unless stated]:

- The structural rules hold across every view: one write path (LBB-07 through LBB-16, I-3), one AI mediator (LBB-11, the only block LBB-12 touches), deterministic validity decisions in LL-04 and XC-P03, and every reserved human decision enforced by LBB-09.
- Unresolved matters are drawn as unresolved: DF-C1 to DF-C6 and the SOL-004 section 6.12 routes are unconnected gap nodes; I-2, I-7, I-9, IX-01 and IX-03 are dotted; I-8 is a boundary observation; the safe-retry check has no outgoing outcome; and the dry run is not drawn for corrected records (Q-07).
- Six diagram-level findings (DGF-01 to DGF-06) and five proposed changes (DGC-01 to DGC-05) are recorded, local to SOL-006. The most material is DGF-01: the SOL-003 layer table gives LL-09 an interaction with LL-05 that the building block catalogue does not support.
- Validation was source-level only. A render with Mermaid 8.8.0 through npx was attempted but denied by the session permission system and was not worked around (section 7.2).

The three programme targets remain targets: 65 percent faster activation, 75 percent fewer support touchpoints per 1,000 activations and a 99.8 percent first-time-right rate. Baselines are not agreed (DEC-005).

## 2. Sources Inspected and Limitations

### 2.1 Governance and permitted scope

Repository: guided-payroll-activation. Branch: `claude/magical-mayer-itgbof`. Git status at start: clean. Permitted scope: read the repository and write this one file. No existing file was changed, no proposed change was applied, and nothing was committed. [C for the boundary set by the task prompt and CLAUDE.md]

CLAUDE.md asks that Mermaid diagrams stay consistent with the SVG. The diagrams here are logical and do not depict the physical stack in the SVG, so no consistency claim is made against it, as in SOL-005. This follows the prompt's narrower rule without contradicting CLAUDE.md, because both describe the stack as a proposal (DEC-022, C).

### 2.2 Source register

| Source | Version | Sections and IDs used | Inspection status |
| :-- | :-- | :-- | :-- |
| Task 04.6 prompt | Undated | All | Read in full |
| Task 4 learning guide, `docs/learning/Task4_part4_...` | Undated | Section 6, activities 4.6 and 4.7 | Activity text read |
| SOL-003 | 0.2 | Sections 1 to 12, 16 to 20 | Read; diagrams in section 13 and traceability in sections 14, 15 not reread |
| SOL-004 | 0.2 | Sections 2.3, 3, 4, 6, 7, 8, 11.1, 13 to 17 | Read; inventory detail in section 5 used through sections 3, 6 and SOL-003 section 10 |
| SOL-005 | 0.2 | Sections 1 to 4.1, 4.5, 5, 6, 7.2, 11 to 16 | Read; sections 4.2 to 4.4, 7.3 to 10 not reread |
| SOL-002 | 0.1 | Sections 1.1 to 1.3, 3, 4.2, 7, 8, 9, 10 | Read |
| SOL-001 | 0.1 | G-01 to G-17, AD-01 to AD-03 | Used through SOL-002 to SOL-005 |
| BIZ-005 | Working baseline | CON-001 to CON-008, DEC-001, DEC-006 to DEC-008, DEC-015 to DEC-017, DEC-021 to DEC-023 | Statements and statuses extracted |
| BIZ-007 | Working baseline | AIB-001 to AIB-012 | Rule text read |
| BIZ-003 | Working baseline | STK-001 to STK-012 names | Names read |
| ARC-002, ARC-006, ARC-007 | Working baseline | VS-01 to VS-06, VSB-01, loop; BR-001 to BR-009; PCR-001 to PCR-013 | Read |
| OPS-002, OPS-003, OPS-009 | DRAFT | PRC names; EXC-01 to EXC-23 names; Q-01 to Q-10; PCR-014 to PCR-016 | Names, questions and proposed changes read; steps used through SOL-003 and SOL-005 |
| Problem statement, blueprint, backlog, epics | Verified source or working baseline | Target metrics, scope | Used through SOL-001 to SOL-005 |

### 2.3 Limitations

1. Task 03 Part 2 has not been run. There is no OPS-001 and no OPS-004 to OPS-008, so there is no state model, decision model, requirements catalogue or controls catalogue (G-16). None is reconstructed; status behaviour is drawn only where SOL-003 states it.
2. SOL-001 and SOL-002 remain unreviewed drafts. SOL-003 to SOL-005 version 0.2 are accepted working drafts. None is formally approved.
3. OPS-002 step detail was used through SOL-003 section 7 and SOL-005 sections 4 and 6, not reread line by line.
4. `docs/learning/Task_4_9_Architecture_Diagrams_Learning_Guide_and_Complete_Prompt.docx.md` exists but is not named by the prompt and was not used.
5. The rendering result and its limits are in section 7.

### 2.4 Evidence codes, notation and local references

| Code | Meaning |
| :-- | :-- |
| C | Confirmed: a recorded human decision or binding constraint (CON, OOS, DEC-022, the Task 04.5 review decisions) |
| W | Working baseline: Task 01 to Task 03 Part 1 artifacts or SOL-001 to SOL-005, proposed |
| A | Assumption: ASM-001 to ASM-014, A-01 to A-07, the AD-02 working assumption |
| G | Information gap |
| D | Decision requiring approval: DEC, Q-01 to Q-10, AD-01 to AD-03 |
| P | Proposed interpretation introduced in an analysis only |

AIB-001 to AIB-012 are "W, binding on approval"; AIB-005 and AIB-006 remain pending security confirmation (PCR-013). A, G, D and P are never promoted.

Shared visual notation, used in every view:

| Element | Meaning |
| :-- | :-- |
| Black thick border, white fill | C |
| Blue solid border | W |
| Grey dashed border | A |
| Red dashed border | G |
| Amber dashed border | D |
| Purple dotted border | P |
| Solid arrow | Evidenced information flow or exchange, or an evidenced process handoff in Diagram 3 |
| Dotted arrow | Conditional, candidate or decision-dependent flow; never established |
| Thick line or thick arrow | Modelled dependency (one item must precede or rely on another); not an information exchange |
| Plain or dotted line without arrowhead | Association: realises, enforced by, or an unresolved relationship labelled G |
| Unconnected node | Gap or excluded item, deliberately not connected |
| Rectangle | Building block, layer, step or capability |
| Rhombus | Deterministic decision |
| Hexagon | Reserved human decision |
| Rounded node | Optional AI advisory step |
| Stadium node | Alternative outcome or exception |

Every view repeats the legend for the evidence codes. Arrows show no ordering, concurrency, transactionality or guarantee beyond what the cited step states (SOL-005 section 2.4 rule).

Local references introduced here. They are local to SOL-006, are not repository IDs and must not be copied into a register without review.

| Prefix | Meaning | Range |
| :-- | :-- | :-- |
| DGF | Diagram consistency finding | DGF-01 to DGF-06 |
| DGC | Proposed change raised here, recorded in this document only | DGC-01 to DGC-05 |

## 3. Architecture Diagram Pack

### 3.1 Diagram 1: Overall Enterprise Architecture

Title: Overall Enterprise Architecture. Purpose: show the enterprise context of the solution, its logical layers, the external capabilities it depends on, and the governance boundaries it must respect. Viewpoint: enterprise context (business and application context, logical).

```mermaid
graph TB
    %% SOL-006 Diagram 1. DRAFT. Logical only. No technology, product or deployment implied.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    subgraph USR [Client users and reviewers]
        U01["STK-001 Client payroll administrator - W"]
        U02["STK-002 Implementation specialist - W"]
        U06["STK-006 Authorized payroll or compliance reviewer - W"]
    end
    subgraph CLS [Client source data - outside the boundary]
        P05["XC-P05 Client source systems, external payroll exports - A ASM-004"]
        P06["XC-P06 Client HRIS - not replaced OOS-003, source role G IAF-10"]
    end
    subgraph SOL [Solution boundary - placement D, AD-01]
        L01["LL-01 Experience and interaction"]
        L02["LL-02 Batch intake and preparation"]
        L03["LL-03 Mapping and context resolution"]
        L04["LL-04 Validation, rules and simulation - only internal validity authority"]
        L05["LL-05 Optional AI suggestion and explanation - advisory only, detachable, D DEC-014, no external relationship"]
        L06["LL-06 Workflow and batch orchestration - holds the single write path"]
        L07["LL-07 Human review, approval and remediation - authority D DEC-007"]
        L08["LL-08 Information, history and evidence - placement D AD-02"]
        L09["LL-09 Integration and external coordination - mediates every exchange except I-8"]
        L10["LL-10 Audit, monitoring and governance - cross-cutting"]
    end
    subgraph PPE [Payroll provider environment]
        P01["XC-P01 Payroll management system - W, details G-01"]
        P04["XC-P04 Payroll data model - W, access DEP-005"]
        P03["XC-P03 Statutory engines - not redesigned OOS-002, statutory rules stay here AIB-011"]
        P02["XC-P02 Payroll engine - not redesigned OOS-002"]
        P07["XC-P07 Pay-code catalogue - A ASM-010"]
        P08["XC-P08 Entity hierarchy source - A ASM-005"]
    end
    subgraph ENT [Enterprise functions - not verified]
        P10["XC-P10 Identity provider - G-13"]
        P11["XC-P11 Data protection, security and AI governance functions - G-15, no relationship ID"]
        APA["Approval authority - not an XC-P, D DEC-007"]
        RKF["Record-keeping facility - not an XC-P, G-09, D DEC-008"]
        MSR["Measurement sources - not an XC-P, A ASM-011, D DEC-023"]
    end
    P09["XC-P09 Verification or statutory-data providers - G-12, may not exist"]
    AD01{"AD-01 Option A extend the XC-P01 activation workflow, or Option B separate service integrated with XC-P01 - D, not chosen"}
    HIST["Historical payroll data - excluded CON-007, OOS-001, no flow in any direction"]
    GRT["Notification, fraud, dispute and tax escalation routes - G, SAF-12"]
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    U01 -->|"guided interaction"| L01
    U02 -->|"guided interaction"| L01
    U06 -->|"history review, PRC-06 S4"| L01
    P05 -->|"I-4 source data, untrusted"| L09
    P07 -->|"I-5 pay-code reference"| L09
    P08 -->|"I-6 entity hierarchy"| L09
    L09 -->|"I-1 validation request"| P03
    P03 -->|"I-1 findings"| L09
    L09 -.->|"I-2 dry run, conditional Q-06"| P03
    P03 -.->|"I-2 results with limitations"| L09
    L09 -->|"I-3 per-record commit"| P01
    P01 -->|"I-3 outcome"| L09
    L09 -.->|"I-3 if XC-P04 is a direct target, IPC-06"| P04
    L09 -.->|"I-7 only if a provider exists"| P09
    P01 -.->|"I-8 boundary only, DEC-021"| P02
    P10 -->|"IX-02 identity"| L09
    APA -.->|"IX-01 decision, no default approval"| L09
    L09 -.->|"IX-03 evidence supply, trigger G"| RKF
    MSR -.->|"I-9 optional, DEC-023"| L09
    P01 ===|"data model dependency, DEP-005"| P04
    P01 -.-|"placement open"| AD01
    class U01,U02,U06,L01,L02,L03,L04,L06,L07,L08,L09,L10,P01,P04,K2 stW
    class P02,P03,P06,HIST,K1 stC
    class P05,P07,P08,MSR,K3 stA
    class P09,P10,P11,RKF,GRT,K4 stG
    class L05,APA,AD01,K5 stD
    class K6 stP
```

Legend: the shared notation in section 2.4 applies. XC-P02, XC-P03 and XC-P06 carry the confirmed non-replacement constraints (OOS-002, AIB-011, OOS-003); XC-P06 is shown unconnected because its role as a source is G (DF-C5). AD-01 is drawn as an open decision attached to XC-P01: under option A, the LL-09 to XC-P01 exchanges become internal to XC-P01; under option B, they cross a boundary. XC-P11 has no relationship ID (IAF-02) and is not connected here; Diagram 5c shows its unresolved association with LBB-10. HIST and GRT are deliberately unconnected. The layer-to-layer interactions are in Diagram 2 and Diagram 4.

### 3.2 Diagram 2: Layered Solution Architecture

Title: Layered Solution Architecture. Purpose: place LBB-01 to LBB-16 in the logical layers LL-01 to LL-10 with their responsibilities, and show the cross-cutting capabilities. Viewpoint: logical solution structure (layers and building blocks). Layers are logical groupings unless SOL-003 marks them distinct; no layer is a tier, service or deployment unit.

```mermaid
graph TB
    %% SOL-006 Diagram 2. DRAFT. Logical layers from SOL-003 section 6. Not deployment tiers.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    subgraph Z01 [LL-01 Experience and interaction - grouping, surface D DEC-003]
        B01["LBB-01 Guided activation experience - presents batches, mappings, findings, approvals, remediation and outcomes, marks AI suggestions as suggestions - W"]
    end
    subgraph Z02 [LL-02 Batch intake and preparation - grouping]
        B02["LBB-02 Batch intake and inspection - accepts input, inspects structure, file-level reasons, captures activation context - W"]
    end
    subgraph Z03 [LL-03 Mapping and context resolution - grouping]
        B03["LBB-03 Mapping and context resolution - deterministic field and pay-code mapping, hierarchy, jurisdiction from authoritative source, surfaces ambiguity - W"]
    end
    subgraph Z04 [LL-04 Validation, rules and simulation - distinct, only internal validity authority]
        B04["LBB-04 Business rule and policy evaluation - severity, eligibility, isolation versus stop, bulk-fix field eligibility, staleness - W, policies D DEC-006"]
        B05["LBB-05 Validation and simulation coordination - authoritative findings, non-committing dry run, limitations, corrected records only - W, dry run A ASM-006"]
    end
    subgraph Z05 [LL-05 Optional AI suggestion and explanation - distinct, detachable AIB-012]
        B11["LBB-11 AI advisory mediation - masks inputs, marks outputs as suggestions, records them, manual fallback - W, AIB-005 and AIB-006 pending PCR-013"]
        B12["LBB-12 Optional AI suggestion - AI-001 to AI-004 suggestions only - D DEC-014, detachable"]
    end
    subgraph Z06 [LL-06 Workflow and batch orchestration - distinct, holds the single write path]
        B06["LBB-06 Workflow and batch orchestration - lifecycle, stage transitions, routing, revalidation loop, attention states, produces IC-08 - W, state model G-16"]
        B07["LBB-07 Activation commit coordination - confirms eligibility and approval, commits once per record, isolates failures - W, safe repeat G-01"]
    end
    subgraph Z07 [LL-07 Human review, approval and remediation - grouping, authority D DEC-007]
        B08["LBB-08 Remediation management - diagnosis, single-record correction, bulk-fix preview, submits corrected records - W"]
        B09["LBB-09 Approval and authority enforcement - reserved human decisions, records the deciding person - proposed PCR-010, D DEC-007"]
    end
    subgraph Z08 [LL-08 Information, history and evidence - grouping, placement D AD-02]
        B13["LBB-13 Batch working state and information management - holds IC-08 to IC-13 until commit with source linkage - W need, placement D AD-02"]
        B14["LBB-14 Activation history and evidence - records changes, decisions, AI suggestions and outcomes, not described as immutable OOS-016 - W, scope D DEC-008"]
    end
    subgraph Z09 [LL-09 Integration and external coordination - distinct responsibility, no product]
        B16["LBB-16 Integration coordination - mediates I-1 to I-7, I-9, IX-01 to IX-03, never converts a failure into a pass - W need, interfaces A or G"]
    end
    subgraph Z10 [LL-10 Audit, monitoring and governance - cross-cutting grouping]
        B10["LBB-10 Access and data protection control - authentication through IX-02, role-based visibility, retention once decided, masking policy - proposed PCR-010, D DEC-008"]
        B15["LBB-15 Outcome reporting and measurement - summaries, reason and next action per record, measurement only if DEC-023 - W, CAP-030 D"]
    end
    subgraph XCUT [Cross-cutting capabilities]
        X1["Approval and authority - D DEC-007, Q-01"]
        X2["Access and data protection - CON-004 C, rules D DEC-008, owners G-15"]
        X3["AI advisory mediation - W, binding on approval"]
        X4["History and evidence - W, scope D DEC-008"]
    end
    MON["Operational monitoring of processing health - not modelled, G-10"]
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    X1 -.-|"realised by"| B09
    X2 -.-|"realised by"| B10
    X3 -.-|"realised by"| B11
    X4 -.-|"realised by"| B14
    B11 ---|"only interaction of LBB-12"| B12
    class B01,B02,B03,B04,B05,B06,B07,B08,B11,B13,B14,B15,B16,X3,X4,K2 stW
    class B09,B10,B12,X1,X2,K5 stD
    class MON,K4 stG
    class K1 stC
    class K3 stA
    class K6 stP
```

Legend: the shared notation applies. LBB-09 and LBB-10 are amber because their capabilities CAP-008 and CAP-009 are proposed (PCR-010) and their authority and retention models are open; LBB-12 is amber because adoption is DEC-014. LBB-15 measurement is pending DEC-023 within an otherwise W block. LBB-01, LBB-13 and LBB-16 are SOL-003 interpretations that reviewers may merge (SOL-003 section 18). MON is unconnected: monitoring scope is a gap (G-10, TC-10).

### 3.3 Diagram 3: Business Process and Decision Architecture

Title: Business Process and Decision Architecture. Purpose: show the six stages and processes, the revalidation loop, the VSB-01 boundary, the split between deterministic controls, reserved human decisions and optional AI advice, and the alternative outcomes. Viewpoint: business process and decision.

```mermaid
graph TD
    %% SOL-006 Diagram 3. DRAFT. Process handoffs from ARC-002, OPS-002, SOL-003 section 7. No state model, G-16.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    V1["VS-01 Prepare batch - PRC-01 - deterministic S1, S3, S4, S6, human S2, S5"]
    F1{"PRC-01 D1 Input usable - deterministic"}
    E01(["EXC-01 Unreadable input - file-level reason, no record processing - W"])
    V2["VS-02 Map and resolve - PRC-02 - deterministic S1, S4, S7, S8, human review S3, S6, S9"]
    A2("Optional AI advice - AI-001 at S2, AI-002 at S5, through LBB-11 only - D DEC-014")
    H1{{"PRC-02 D3 Mapping release - reserved human decision, authority D DEC-007"}}
    V3["VS-03 Validate and simulate - PRC-03 - deterministic S1 to S9, S11 through XC-P03, human review S10"]
    R1{"PRC-03 D1 Severity and eligibility - deterministic, LBB-04, BR-001"}
    H2{{"PRC-03 D2 Dry-run gate - conditional, D DEC-006, DEC-016, Q-06"}}
    V4["VS-04 Process activation - PRC-04"]
    H3{{"PRC-04 D1 Activation approval gate - reserved human decision, D DEC-007, no default approval"}}
    C1["PRC-04 S4 Per-record commit - deterministic, LBB-07, I-3, once per eligible record"]
    R2{"PRC-04 D2 Batch-stop condition - deterministic LBB-04, conditions D DEC-006, no fixed threshold CON-008"}
    H4{{"PRC-04 D3 Safe-retry check - person STK-005 A-04, outcome held until confirmed, DEC-017"}}
    V5["VS-05 Remediate exceptions - PRC-05 - human S1, S4, S5, deterministic S7, S8"]
    A5("Optional AI advice - AI-003 explanation at S2, AI-004 draft at S3, through LBB-11 only - D DEC-014")
    H5{{"PRC-05 D3 Sensitive change or bulk-fix authorisation - reserved human decision, D DEC-007"}}
    V6["VS-06 Review outcome - PRC-06"]
    VSB["VSB-01 Hand-off to first live payroll - boundary only, not a stage, D DEC-021"]
    E12(["EXC-12 Record isolated and routed to remediation - W"])
    E16(["EXC-16, EXC-21 Record unresolved and visible - W, go-live with it D Q-04"])
    E13(["EXC-13 Batch stopped, reason and scope reported - W, conditions D DEC-006"])
    E19(["EXC-19 Activation approval not given - records eligible, not activated - D DEC-007"])
    E20(["EXC-20 Batch abandoned or not resumed - any incomplete batch, a person decides - D DEC-011, Q-02"])
    Q07["Q-07 Does a corrected record repeat the dry run - D, not drawn"]
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    V1 --> F1
    F1 -->|"not usable"| E01
    F1 -->|"usable, PRC-01 D2 continue"| V2
    A2 -.->|"suggestion only, a person accepts, edits or rejects"| V2
    V2 --> H1
    H1 -->|"released"| V3
    V3 --> R1
    R1 -->|"records with findings"| V5
    R1 -->|"eligible records, where no gate is required"| V4
    R1 -.->|"eligible records, if a gate is required"| H2
    H2 -.->|"gate decision given"| V4
    H2 -.->|"records wait or go to remediation, TV-14"| V5
    V4 --> H3
    H3 -->|"approved"| C1
    H3 -.->|"not given"| E19
    C1 -->|"record fails"| E12
    E12 --> V5
    C1 -->|"outcome unknown or partial, EXC-14"| H4
    C1 -->|"S5 evaluate"| R2
    R2 -.->|"stop condition met"| E13
    C1 -->|"per-record outcomes"| V6
    A5 -.->|"explanation or draft only"| V5
    H5 -.-|"required for sensitive change or bulk fix"| V5
    V5 -->|"corrected records only, BR-005, PRC-05 S8 to PRC-03 S1"| V3
    V5 -.->|"revalidation still fails or unresolved"| E16
    E16 --> V6
    V6 -.->|"boundary only"| VSB
    class V1,V2,V3,V4,V5,V6,F1,R1,C1,H1,H3,H5,E01,E12,E16,K2 stW
    class H2,R2,H4,E13,E19,E20,A2,A5,VSB,Q07,K5 stD
    class K1 stC
    class K3 stA
    class K4 stG
    class K6 stP
```

Legend: the shared notation applies; shapes carry the performer type and fills carry evidence status. The reserved decisions H1, H3 and H5 are W as process steps, with their authority D (DEC-007). The dry-run gate H2 is conditional: OPS-002 places it on the main path while Q-06 leaves it open (SAF-09), so both routes are drawn and neither is preferred. H4 has no outgoing edge: no outcome is drawn after an unknown commit. E20 and Q-07 are unconnected because the baseline gives no sequence for them. The revalidation loop carries corrected records only; completed records are not reprocessed (BR-005).

### 3.4 Diagram 4: Application and Component Architecture

Title: Application and Component Architecture. Purpose: show the logical building blocks, their relationships and their traceability to AR-01 to AR-11. Viewpoint: logical application components. A building block is an architecture abstraction: none implies an application, service, container, database or deployable unit (SOL-003 section 5.1). The view is split in two so that no relationship is omitted.

Diagram 4a: processing chain and integration.

```mermaid
graph LR
    %% SOL-006 Diagram 4a. DRAFT. Relationships from the SOL-003 section 5.2 interactions column. Lines are relationships, not information flows.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    subgraph SOL4 [Solution boundary - placement D, AD-01]
        B01["LBB-01 Guided activation experience - AR-01 to AR-07, AR-09 interaction"]
        B02["LBB-02 Batch intake and inspection - AR-01"]
        B03["LBB-03 Mapping and context resolution - AR-02"]
        B04["LBB-04 Business rule and policy evaluation - AR-02, AR-03, AR-05, AR-06"]
        B05["LBB-05 Validation and simulation coordination - AR-03, AR-04"]
        B06["LBB-06 Workflow and batch orchestration - AR-01, AR-05, AR-06"]
        B07["LBB-07 Activation commit coordination - AR-05"]
        B08["LBB-08 Remediation management - AR-06"]
        B13["LBB-13 Batch working state - AR-01 to AR-06 information"]
        B15["LBB-15 Outcome reporting and measurement - AR-07, AR-08"]
        B16["LBB-16 Integration coordination - AR-01 to AR-10 external exchanges"]
    end
    ALL["LBB-06 and LBB-13 relate to all internal blocks, LBB-14 records from all internal blocks - SOL-003 5.2"]
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    B01 ---|"stage presentation"| B06
    B02 ---|"lifecycle"| B06
    B02 ---|"admitted records"| B13
    B03 ---|"mapping status rules"| B04
    B03 ---|"IC-10"| B13
    B04 ---|"findings to eligibility"| B05
    B04 ---|"eligibility, stop conditions"| B06
    B04 ---|"eligibility before commit"| B07
    B04 ---|"bulk-fix field eligibility"| B08
    B05 ---|"stage coordination"| B06
    B05 ---|"IC-11"| B13
    B06 ---|"activation processing"| B07
    B06 ---|"exception routing"| B08
    B08 ---|"IC-13"| B13
    B15 ---|"summaries"| B13
    B15 ---|"outcome display"| B01
    B02 ---|"I-4"| B16
    B03 ---|"I-5, I-6"| B16
    B05 ---|"I-1, I-2 conditional, I-7 if a provider exists"| B16
    B07 ===|"I-3, the only write to a system of record"| B16
    class B01,B02,B03,B04,B05,B06,B07,B08,B13,B15,B16,ALL,K2 stW
    class K1 stC
    class K3 stA
    class K4 stG
    class K5 stD
    class K6 stP
```

Diagram 4b: control, AI mediation and evidence.

```mermaid
graph LR
    %% SOL-006 Diagram 4b. DRAFT. Relationships from the SOL-003 section 5.2 interactions column.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    subgraph SOL4B [Solution boundary - placement D, AD-01]
        B01["LBB-01 Guided activation experience"]
        B03["LBB-03 Mapping and context resolution - AR-02"]
        B07["LBB-07 Activation commit coordination - AR-05"]
        B08["LBB-08 Remediation management - AR-06"]
        B09["LBB-09 Approval and authority enforcement - AR-09, supports AR-02 release gate"]
        B10["LBB-10 Access and data protection control - AR-10"]
        B11["LBB-11 AI advisory mediation - AR-11 deterministic part"]
        B12["LBB-12 Optional AI suggestion - AR-11 optional part"]
        B14["LBB-14 Activation history and evidence - AR-07"]
        B15["LBB-15 Outcome reporting and measurement - AR-07, AR-08"]
        B16["LBB-16 Integration coordination"]
    end
    NOAI["No relationship from LBB-12 to LBB-04, LBB-05, LBB-07, LBB-09, LBB-13 writes or LBB-16 - W, binding on approval"]
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    B01 ---|"decisions presented"| B09
    B01 ---|"visibility filtered"| B10
    B01 ---|"XC-P10 sign-in"| B16
    B03 ---|"release gate, PRC-02 D3"| B09
    B08 ---|"authorisation, PRC-05 D3"| B09
    B07 ---|"approval checked before commit"| B09
    B07 ---|"outcomes recorded"| B14
    B09 ---|"IC-14 recorded"| B14
    B09 ---|"IX-01"| B16
    B10 ---|"masking policy"| B11
    B10 ---|"reviewer access, retention"| B14
    B10 ---|"IX-02"| B16
    B03 ---|"AI-001, AI-002 requests"| B11
    B08 ---|"AI-003, AI-004 requests"| B11
    B11 ---|"only relationship of LBB-12"| B12
    B11 ---|"suggestion and decision records"| B14
    B14 ---|"IX-03"| B16
    B15 ---|"history for reporting"| B14
    B15 ---|"I-9 sources"| B16
    class B01,B03,B07,B08,B11,B14,B15,B16,NOAI,K2 stW
    class B09,B10,B12,K5 stD
    class K1 stC
    class K3 stA
    class K4 stG
    class K6 stP
```

Legend: the shared notation applies. Lines are relationships recorded in the SOL-003 catalogue, not information flows; Diagram 5 carries the flows. The thick line in 4a marks the single write path. LBB-12 is reached only through LBB-11. AR traceability is in the node labels and in the table below.

| AR | Realising blocks (SOL-003 section 5) |
| :-- | :-- |
| AR-01 | LBB-02, LBB-06; LBB-01, LBB-13, LBB-16 support |
| AR-02 | LBB-03, LBB-04 (status rules); LBB-09 release gate |
| AR-03 | LBB-04, LBB-05 |
| AR-04 | LBB-05 |
| AR-05 | LBB-06, LBB-07, LBB-04 |
| AR-06 | LBB-08, LBB-04, LBB-06 |
| AR-07 | LBB-14, LBB-15 |
| AR-08 | LBB-15 (D, DEC-023) |
| AR-09 | LBB-09 (proposed, PCR-010) |
| AR-10 | LBB-10 (proposed, PCR-010) |
| AR-11 | LBB-11 (deterministic part), LBB-12 (optional part, D DEC-014) |

### 3.5 Diagram 5: Information and Data Flow Architecture

Title: Information and Data Flow Architecture. Purpose: show the SOL-005 logical flows DF-01 to DF-27 with their information concepts and transformation and validation operations, and keep candidate routes visibly unestablished. Viewpoint: information and data flow (logical). Split into four sub-views. External edges marked "via LBB-16" are mediated by LBB-16, which is omitted from 5a and 5b to keep the flows legible; Diagram 6 shows the mediation. No payload, schema, store or owner is implied; an IC name is not a payload.

Information concept key, exact names from SOL-002 section 4.2:

| IC | Name | IC | Name |
| :-- | :-- | :-- | :-- |
| IC-01 | Employee identity data | IC-09 | Activation context |
| IC-02 | Compensation data | IC-10 | Mappings and review decisions, entity and jurisdiction assignments |
| IC-03 | Tax withholding data | IC-11 | Validation findings with severity, and dry-run results with stated limitations |
| IC-04 | Banking data | IC-12 | Per-record activation outcome |
| IC-05 | Benefit data | IC-13 | Remediation items and corrections, including bulk-fix previews |
| IC-06 | Pay-code reference and client pay codes | IC-14 | Approvals and authorizations, with the deciding person |
| IC-07 | Organisational entity data and hierarchy | IC-15 | Activation history, including AI suggestions and the human decision on each |
| IC-08 | Batch and lifecycle status | IC-16 | Outcome measures |

Diagram 5a: intake, mapping, validation and dry run (DF-01 to DF-08, DF-10 to DF-14).

```mermaid
graph LR
    %% SOL-006 Diagram 5a. DRAFT. Flows from SOL-005 section 4.1. Arrows show information direction only.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    P05["XC-P05 Client source systems - A ASM-004"]
    P07["XC-P07 Pay-code catalogue - A ASM-010"]
    P08["XC-P08 Entity hierarchy source - A ASM-005"]
    P03["XC-P03 Statutory engines - not redesigned OOS-002"]
    P09["XC-P09 Providers - G-12, may not exist"]
    U01["STK-001 Client payroll administrator, through LBB-01"]
    subgraph SOL5A [Solution boundary - placement D, AD-01]
        B02["LBB-02 Intake - TV-01 inspect structure"]
        B06["LBB-06 Orchestration - produces IC-08"]
        B13["LBB-13 Working state - holds IC-01 to IC-13 until commit"]
        B03["LBB-03 Mapping - TV-03, TV-05, TV-06, TV-07 deterministic"]
        B09["LBB-09 Approval enforcement - TV-09 release, authority D"]
        B05["LBB-05 Validation and simulation - TV-10, TV-12, TV-13"]
        B04["LBB-04 Rules - TV-11 severity and eligibility, TV-14 routing, TV-15 staleness proposed"]
        B07["LBB-07 Commit coordination, see 5b"]
        B08["LBB-08 Remediation, see 5b"]
        B14["LBB-14 History, see 5c"]
    end
    HIST["Historical payroll data - excluded CON-007, TV-02 rule C, detection mechanism G"]
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    P05 -->|"DF-01 IC-01 to IC-07, untrusted, via LBB-16, I-4"| B02
    U01 -->|"DF-02 IC-09"| B02
    B02 -->|"DF-03 initial inspection result only"| B06
    B06 -->|"DF-03 IC-08"| B13
    B02 -->|"DF-04 inspection result, unnamed G"| U01
    B02 -->|"DF-05 IC-01 to IC-07, IC-09"| B13
    P07 -->|"DF-06 IC-06 reference, via LBB-16, I-5"| B03
    P08 -->|"DF-07 IC-07 hierarchy, via LBB-16, I-6"| B03
    B13 -->|"DF-08 IC-01 to IC-07, IC-09"| B03
    B03 -->|"DF-08 IC-10"| B13
    U01 -->|"DF-10 review decisions, TV-04, TV-08"| B03
    U01 -->|"DF-10 release, decision request unnamed G"| B09
    B09 -->|"DF-10 IC-14"| B14
    B13 -->|"DF-11 IC-01 to IC-05, IC-09, IC-10"| B05
    B05 -->|"DF-11 IC-01 to IC-05, via LBB-16, I-1"| P03
    P03 -->|"DF-11 IC-11 findings"| B05
    B05 -.->|"DF-12 IC-04, I-7, only if a provider exists, no return drawn"| P09
    B05 -.->|"DF-13 candidates, I-2, conditional DEC-016, Q-06"| P03
    P03 -.->|"DF-13 IC-11 dry-run results with limitations"| B05
    B05 -->|"DF-11 IC-11"| B04
    B04 -->|"DF-14 eligible records"| B07
    B04 -->|"DF-14 records with findings"| B08
    class B02,B06,B13,B03,B05,B04,B07,B08,B14,U01,K2 stW
    class P03,HIST,K1 stC
    class P05,P07,P08,K3 stA
    class P09,K4 stG
    class B09,K5 stD
    class K6 stP
```

Diagram 5b: remediation, approval, commit and outcomes (DF-15 to DF-20, DF-27).

```mermaid
graph LR
    %% SOL-006 Diagram 5b. DRAFT. Flows from SOL-005 section 4.1.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    U01["STK-001, STK-002 through LBB-01"]
    APA["Approval authority - not an XC-P, D DEC-007"]
    P01["XC-P01 Payroll management system - system of record A, AD-02 working assumption"]
    P04["XC-P04 Payroll data model - direct target G, IPC-06"]
    P02["XC-P02 Payroll engine - not redesigned OOS-002"]
    STK5["STK-005 Payroll operations user - recovery A-04, Q-05"]
    subgraph SOL5B [Solution boundary - placement D, AD-01]
        B04["LBB-04 Rules - TV-18 field eligibility, TV-24 stop conditions"]
        B05["LBB-05 Validation - corrected records only"]
        B06["LBB-06 Orchestration - TV-21 submit corrected records"]
        B07["LBB-07 Commit coordination - TV-22 check, TV-23 commit"]
        B08["LBB-08 Remediation - TV-16, TV-17, TV-18, TV-20"]
        B09["LBB-09 Approval enforcement - TV-19 authorisation"]
        B13["LBB-13 Working state"]
        B14["LBB-14 History"]
        B15["LBB-15 Reporting - TV-26 summaries"]
    end
    Q07["Q-07 Dry run for corrected records - D, not drawn"]
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    B13 -->|"DF-15 IC-11, failing record data"| B08
    U01 -->|"DF-15 corrections"| B08
    B08 -->|"DF-15 IC-13, corrected IC-01 to IC-05 values"| B13
    B08 -->|"DF-15 authorisation request, sensitive or bulk"| B09
    B09 -->|"DF-15 IC-14"| B14
    B04 -->|"DF-15 bulk-fix field eligibility"| B08
    B06 -->|"DF-16 corrected records only, BR-005"| B05
    B05 -->|"DF-16 IC-11, then I-1 as DF-11"| B06
    APA -.->|"DF-17 IC-14 decision via LBB-16, IX-01, request direction G"| B09
    U01 -.->|"DF-17 decision by an authorised person, G"| B09
    B09 -->|"IC-14 approval reference"| B07
    B04 -->|"IC-11 eligibility"| B07
    B07 -->|"DF-18 eligible profile, unnamed G, content P, via LBB-16, I-3"| P01
    P01 -->|"DF-18 IC-12 outcome"| B07
    B07 -.->|"DF-18 if XC-P04 is a direct target"| P04
    B07 -->|"IC-12"| B13
    B07 -->|"DF-19 IC-12 failure, IC-11 reason"| B08
    B13 -->|"IC-12 for TV-25 safe-retry check"| STK5
    B13 -->|"DF-20 IC-08, IC-12"| B15
    B15 -->|"DF-20 reason and next action, filtered by LBB-10"| U01
    P01 -.->|"DF-27 activated cohort, unnamed G, I-8 boundary only, not via LBB-16"| P02
    class U01,B04,B05,B06,B07,B08,B13,B14,B15,K2 stW
    class P02,K1 stC
    class P01,STK5,K3 stA
    class P04,K4 stG
    class APA,B09,Q07,K5 stD
    class K6 stP
```

Diagram 5c: AI mediation, access, history, retention and measurement (DF-09, DF-21 to DF-26).

```mermaid
graph LR
    %% SOL-006 Diagram 5c. DRAFT. Flows from SOL-005 section 4.1. AI reached only through LBB-11.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    P10["XC-P10 Identity provider - G-13"]
    P11["XC-P11 Governance functions - G-15, no relationship ID"]
    RKF["Record-keeping facility - not an XC-P, G-09"]
    MSR["Measurement sources - not an XC-P, A ASM-011"]
    U06["STK-006 Authorized reviewer, through LBB-01"]
    STK4["STK-004, STK-003 - delivery of measures G, DFF-08"]
    subgraph SOL5C [Solution boundary - placement D, AD-01]
        B03["LBB-03 Mapping - requests AI-001, AI-002"]
        B08["LBB-08 Remediation - requests AI-003, AI-004"]
        B11["LBB-11 AI mediation - TV-31 mask and minimise, TV-32 mark and record"]
        B12["LBB-12 Optional AI suggestion - D DEC-014"]
        B10["LBB-10 Access and data protection - TV-28 visibility, TV-29 retention"]
        RB["Recording blocks LBB-03, LBB-04, LBB-05, LBB-07, LBB-08, LBB-09"]
        B14["LBB-14 History and evidence - TV-27 record"]
        B09["LBB-09 Approval enforcement - attribution"]
        B15["LBB-15 Reporting and measurement - TV-30, D DEC-023"]
    end
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    B03 -->|"DF-09 request, masked subsets of IC-01 to IC-07"| B11
    B08 -->|"DF-09 request, masked subsets of IC-11"| B11
    B11 -.->|"DF-09 masked AI input set, unnamed G, only if adopted"| B12
    B12 -.->|"DF-09 suggestion"| B11
    B11 -->|"DF-09 marked suggestion for human review"| B03
    B11 -->|"DF-09 marked suggestion for human review"| B08
    B11 -->|"DF-21 AI contribution record, part of IC-15"| B14
    B10 -->|"DF-24 masking policy, not an IC, G"| B11
    P11 -.-|"policy origin G, IAF-02"| B10
    RB -->|"DF-21 IC-10 to IC-14"| B14
    B14 -->|"DF-21 IC-15, filtered by LBB-10"| U06
    B14 -.->|"DF-22 IC-15 via LBB-16, IX-03, trigger G IAF-04"| RKF
    P10 -->|"DF-23 identity and role attributes, unnamed G, via LBB-16, IX-02"| B10
    B10 -->|"DF-23 attribution"| B09
    B10 -->|"DF-23 attribution"| B14
    B10 -.-|"DF-25 retention action, not a movement, D DEC-008"| B14
    MSR -.->|"DF-26 operational and support data, unnamed G, via LBB-16, I-9"| B15
    B15 -.->|"DF-26 IC-16, D DEC-023"| STK4
    class B03,B08,B11,RB,B14,U06,K2 stW
    class K1 stC
    class MSR,K3 stA
    class P10,P11,RKF,STK4,K4 stG
    class B12,B10,B09,B15,K5 stD
    class K6 stP
```

Diagram 5d: candidate and unresolved routes (DF-C1 to DF-C6). None is a flow; all are deliberately unconnected.

```mermaid
graph TB
    %% SOL-006 Diagram 5d. DRAFT. Candidate routes from SOL-005 section 4.5. No edges by design.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    subgraph DFC [Candidate and unresolved routes - G, not established]
        C1["DF-C1 User notification when a batch needs attention - channel and recipients G, IPC-05"]
        C2["DF-C2 Suspected fraud or risk indicator in banking details - EXC-22, Q-09, G-17"]
        C3["DF-C3 Dispute of a mapping, assignment, finding or outcome - EXC-23, Q-10, G-17"]
        C4["DF-C4 Escalation of an unresolved tax or withholding finding - Q-03, depends on DEC-001"]
        C5["DF-C5 XC-P06 as a direct source of IC-01 to IC-07 - IAF-10, IPC-08"]
        C6["DF-C6 Masked AI input crossing the boundary to a model outside it - IAF-06, IPC-02, would bypass LBB-16"]
    end
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    class C1,C2,C3,C4,C5,C6,K4 stG
    class K1 stC
    class K2 stW
    class K3 stA
    class K5 stD
    class K6 stP
```

Legend for Diagram 5: the shared notation applies. Every DF in 5a to 5c exists in SOL-005 section 4.1, and every TV-01 to TV-32 appears on the block or edge SOL-005 section 6 assigns it to: TV-02 on HIST, TV-04 and TV-08 on DF-10, TV-25 on the STK-005 edge. DF-12 has no return arrow because the I-7 return path is P (SOL-004 5.7). DF-17 has two dotted sources because the authority is unresolved (G); its request direction is G (IAF-07). Producer evidence follows the Task 04.5 review: LBB-06 produces IC-08 (DFF-01 resolved) and client pay codes in IC-06 arrive through I-4 inside DF-01 (DFF-03 resolved). The eight unnamed concepts remain G and are labelled "unnamed G".

### 3.6 Diagram 6: Enterprise Integration Architecture

Title: Enterprise Integration Architecture. Purpose: show XC-P01 to XC-P11 and the twelve relationships I-1 to I-9 and IX-01 to IX-03, distinguishing evidenced exchanges, candidate exchanges, modelled dependencies and unresolved relationships. Viewpoint: integration (logical). No API, endpoint, protocol, format, timing or product is implied (SOL-004 section 7).

Diagram 6a: integration context.

```mermaid
graph LR
    %% SOL-006 Diagram 6a. DRAFT. Relationships from SOL-004 sections 3, 5, 6. Logical only.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    subgraph CLI [Client sources]
        P05["XC-P05 Client source systems - A ASM-004"]
        P06["XC-P06 Client HRIS - not replaced OOS-003, source role G"]
    end
    subgraph SOL6 [Solution boundary - placement D, AD-01]
        B02["LBB-02 Intake"]
        B03["LBB-03 Mapping"]
        B05["LBB-05 Validation and simulation"]
        B07["LBB-07 Commit coordination"]
        B09["LBB-09 Approval enforcement"]
        B10["LBB-10 Access and data protection"]
        B11["LBB-11 AI mediation"]
        B12["LBB-12 Optional AI - suggests only"]
        B14["LBB-14 History and evidence"]
        B15["LBB-15 Reporting and measurement"]
        B16["LBB-16 Integration coordination - logical responsibility, not a platform OOS-014"]
    end
    subgraph PRV [Payroll provider environment]
        P01["XC-P01 Payroll management system - W, G-01"]
        P04["XC-P04 Payroll data model - W, DEP-005"]
        P03["XC-P03 Statutory engines - not redesigned OOS-002, G-02"]
        P02["XC-P02 Payroll engine - not redesigned OOS-002"]
        P07["XC-P07 Pay-code catalogue - A ASM-010"]
        P08["XC-P08 Entity hierarchy source - A ASM-005"]
    end
    subgraph ENT6 [Enterprise functions]
        P10["XC-P10 Identity provider - G-13"]
        P11["XC-P11 Governance functions - G-15, no relationship ID"]
        APA["Approval authority - D DEC-007"]
        RKF["Record-keeping facility - G-09, D DEC-008"]
        MSR["Measurement sources - A ASM-011, D DEC-023"]
    end
    P09["XC-P09 Providers - G-12, may not exist"]
    GAI["AI model location - G, IAF-06, DF-C6"]
    N1["Unmodelled route - user notification, G"]
    N2["Unmodelled route - suspected fraud or risk indicators, EXC-22, Q-09, G-17"]
    N3["Unmodelled route - disputes, EXC-23, Q-10, G-17"]
    N4["Unmodelled route - unresolved tax finding escalation, Q-03, DEC-001"]
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    P05 -->|"I-4 untrusted input, SG-08"| B16
    P07 -->|"I-5 authoritative read"| B16
    P08 -->|"I-6 authoritative read"| B16
    B16 -->|"I-1 validation request"| P03
    P03 -->|"I-1 findings per record and field"| B16
    B16 -.->|"I-2 conditional, no live effect BR-006"| P03
    P03 -.->|"I-2 results with limitations"| B16
    B16 -->|"I-3 commit, once per eligible record"| P01
    P01 -->|"I-3 outcome, unknown outcome held EXC-14"| B16
    B16 -.->|"I-3 if XC-P04 is a direct target, IPC-06"| P04
    B16 -.->|"I-7 only if a provider exists, no return drawn"| P09
    P01 -.->|"I-8 boundary only, not mediated by LBB-16, not designed"| P02
    MSR -.->|"I-9 optional, never affects activation"| B16
    APA -.->|"IX-01 decision, no default approval, request direction G"| B16
    P10 -->|"IX-02 identity assertion"| B16
    B16 -.->|"IX-03 evidence supply, hold rule P only, trigger G"| RKF
    P01 ===|"modelled dependency, data model DEP-005"| P04
    P06 -.-|"unresolved, IAF-10"| P05
    P11 -.-|"unresolved, IAF-02"| B10
    B16 ---|"I-4"| B02
    B16 ---|"I-5, I-6"| B03
    B16 ---|"I-1, I-2, I-7"| B05
    B16 ---|"I-3"| B07
    B16 ---|"IX-01"| B09
    B16 ---|"IX-02"| B10
    B16 ---|"IX-03"| B14
    B16 ---|"I-9"| B15
    B11 ---|"only relationship of LBB-12, no external relationship"| B12
    class B02,B03,B05,B07,B09,B10,B11,B14,B15,B16,P01,P04,K2 stW
    class P02,P03,P06,K1 stC
    class P05,P07,P08,MSR,K3 stA
    class P09,P10,P11,RKF,GAI,N1,N2,N3,N4,K4 stG
    class APA,B12,K5 stD
    class K6 stP
```

Diagram 6b: modelled dependencies between relationships. Thick arrows mean "must precede or depends on"; they are not information exchanges.

```mermaid
graph LR
    %% SOL-006 Diagram 6b. DRAFT. Dependencies only, from SOL-003 sections 7.1, 7.5 and SOL-004 sections 5, 6.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    X2["IX-02 Identity provider"]
    R4["I-4 Source data intake"]
    R5["I-5 Pay-code catalogue"]
    R6["I-6 Entity hierarchy"]
    R1["I-1 Statutory and configuration validation"]
    R7["I-7 Verification or statutory-data providers - only if a provider exists, no dependency recorded"]
    R2["I-2 Non-committing dry run - conditional"]
    X1["IX-01 Approval authority"]
    R3["I-3 Per-record activation commit"]
    R8["I-8 Hand-off to first live payroll - boundary only"]
    X3["IX-03 Record-keeping facility - supply trigger G, no dependency modelled"]
    R9["I-9 Outcome measurement - independent of activation"]
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    X2 ==>|"authentication precedes every user interaction, including intake"| R4
    R4 ==>|"intake precedes mapping"| R5
    R4 ==>|"intake precedes mapping"| R6
    R5 ==>|"mapping released before validation, PRC-02 D3"| R1
    R6 ==>|"mapping released before validation, PRC-02 D3"| R1
    R1 ==>|"PRC-03 S9 follows S2 to S6"| R2
    R1 ==>|"current eligibility precedes commit, BR-001"| R3
    X1 ==>|"recorded approval precedes commit, A-05"| R3
    R2 -.->|"precedes commit only if a gate is required, Q-06"| R3
    R3 -.->|"precedes hand-off, after PRC-06 S8, scope D DEC-021"| R8
    class X2,R4,R5,R6,R1,R3,K2 stW
    class K1 stC
    class K3 stA
    class R7,X3,K4 stG
    class R2,X1,R8,R9,K5 stD
    class K6 stP
```

Legend for Diagram 6: the shared notation applies. Evidenced exchanges (solid): I-1, I-3, I-4, I-5, I-6, IX-02; their counterparts remain A or G and no interface is verified (SOL-004 section 3.3). Candidate or conditional exchanges (dotted): I-2 (conditional), I-7 (only if a provider exists), I-9 (optional), IX-01 (decision only, no default approval), IX-03 (hold rule P only), and I-3 to XC-P04 (IAF-03). I-8 is a boundary observation outside LBB-16 (IAF-01). Unresolved relationships are undirected dotted lines (XC-P06, XC-P11); unmodelled routes and the AI model location are unconnected (SAF-12, IAF-06). Under AD-01 option A, the LBB-16 to XC-P01 exchanges become internal to XC-P01.

### 3.7 Diagram 7: Security and Governance Architecture

Title: Security and Governance Architecture. Purpose: show the confirmed constraints, binding AI rules, security and governance principles, business rules and human decision rights, the blocks proposed to enforce them, and the unresolved governance decisions. Viewpoint: security and governance. Every enforcing block is a proposed logical enforcement point; no control is implemented or confirmed (SOL-003 section 11, G-15). Split in two.

Diagram 7a: AI boundary, privacy and data protection.

```mermaid
graph LR
    %% SOL-006 Diagram 7a. DRAFT. Lines mean "enforced by" or "interprets"; no control is implemented.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    subgraph CNS [Confirmed constraints - C]
        C04["CON-004 Protect sensitive data, limit access and retention"]
        C05["CON-005 No jurisdiction or regulation assumed"]
        C06["CON-006 AI optional, must not block core activation"]
    end
    subgraph AIBR [AI boundary rules - W, binding on approval]
        A01["AIB-001 Justify AI against the deterministic alternative"]
        A02["AIB-002 AI only suggests, people approve, rules and statutory engines decide validity"]
        A03["AIB-003 Confidence only orders or routes items for review"]
        A04["AIB-004 AI must not bypass rules, validation, authorisation or activation gates"]
        A05["AIB-005 No unrestricted access, inputs limited to need - pending PCR-013"]
        A06["AIB-006 Mask sensitive values before any model call - pending PCR-013"]
        A07["AIB-007 AI cannot approve, activate or commit"]
        A08["AIB-008 Human accountability, deciding person recorded"]
        A09["AIB-009 Ambiguity surfaced, never silently treated as correct"]
        A10["AIB-010 Every AI suggestion and human decision recorded"]
        A11["AIB-011 AI must not determine statutory rules or calculate payroll"]
        A12["AIB-012 Core activation works without AI"]
    end
    I07["SOL-003 structural interpretation - no AI write path to any system of record - W draft, not the AIB-007 text, DFF-07"]
    subgraph SGA [Principles - SOL-002 section 7.2]
        S04["SG-04 AI suggests only"]
        S05["SG-05 AI limits"]
        S06["SG-06 AI data protection - pending PCR-013"]
        S09["SG-09 AI contribution records"]
        S11["SG-11 Resilience and manual fallback"]
        S12["SG-12 Retention and external providers governed before use"]
    end
    subgraph ENF [Proposed logical enforcement - W proposed, not implemented]
        B03["LBB-03 Mapping"]
        B04["LBB-04 Business rules"]
        B05["LBB-05 Validation"]
        B07["LBB-07 Commit - single write path"]
        B09["LBB-09 Approval enforcement"]
        B10["LBB-10 Access and data protection"]
        B11["LBB-11 AI advisory mediation"]
        B12["LBB-12 Optional AI suggestion - D DEC-014"]
        B14["LBB-14 History and evidence"]
        B16["LBB-16 Integration coordination"]
    end
    subgraph UNA [Unresolved governance]
        G15["G-15 Governance owners not named - STK-011, STK-012 proposed, A"]
        PCR13["PCR-013 Set AIB-005, AIB-006 pending external confirmation - D, pending"]
        D01["DEC-001 Jurisdiction - D, residency and AI processing location open"]
    end
    NOAI["No AI edge beyond LBB-11 - W, binding on approval"]
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    A01 -.-|"precondition for adoption"| B12
    A02 -.-|"enforced by"| B11
    A03 -.-|"enforced by"| B11
    A04 -.-|"accepted value revalidated"| B04
    A04 -.-|"accepted value revalidated"| B05
    A05 -.-|"enforced by"| B11
    A06 -.-|"enforced by"| B11
    A07 -.-|"enforced by"| B07
    A07 -.-|"enforced by"| B09
    A08 -.-|"enforced by"| B09
    A09 -.-|"enforced by"| B03
    A10 -.-|"enforced by"| B14
    A11 -.-|"statutory rules stay with XC-P03"| B05
    A12 -.-|"manual fallback"| B11
    I07 -.-|"interprets, broader than"| A07
    S04 -.-|"enforced by"| B11
    S05 -.-|"enforced by"| B03
    S06 -.-|"enforced by"| B11
    S09 -.-|"enforced by"| B14
    S11 -.-|"enforced by"| B11
    S12 -.-|"external provider governance"| B16
    C04 -.-|"enforced by"| B10
    C05 -.-|"no statutory rule held in the solution"| B05
    C06 -.-|"LBB-12 detachable"| B11
    B10 -->|"masking policy, DF-24"| B11
    B11 ---|"only relationship of LBB-12"| B12
    PCR13 -.-|"pending"| A05
    PCR13 -.-|"pending"| A06
    G15 -.-|"no control can be confirmed"| B10
    D01 -.-|"residency, AI processing location"| B11
    class B03,B04,B05,B07,B11,B14,B16,I07,NOAI,K2 stW
    class A01,A02,A03,A04,A07,A08,A09,A10,A11,A12,S04,S05,S09 stW
    class C04,C05,C06,S11,K1 stC
    class G15,K4 stG
    class A05,A06,S06,S12,B09,B10,B12,PCR13,D01,K5 stD
    class K3 stA
    class K6 stP
```

Diagram 7b: business rules, constraints, decision rights and audit.

```mermaid
graph LR
    %% SOL-006 Diagram 7b. DRAFT. Lines mean "enforced by"; no control is implemented.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    subgraph CNS2 [Confirmed constraints - C]
        C01["CON-001, CON-002 Integrity and compliance, validate and simulate before commit"]
        C03["CON-003 Isolate invalid records without losing valid status"]
        C07["CON-007 No historical payroll migration"]
        C08["CON-008 No fixed error-rate threshold without policy"]
        O16["OOS-016 History not described as immutable, OOS-017 no invented retention"]
    end
    subgraph BRS [Business rules - W, proposed ARC-006]
        R01["BR-001 Blocking issue prevents activation"]
        R02["BR-002 One record never hides the status of another"]
        R03["BR-003 Partial commit keeps every control"]
        R04["BR-004 Ambiguity made visible, never guessed"]
        R05["BR-005 Corrections checked again before proceeding"]
        R06["BR-006 Dry run has no live effect"]
        R07["BR-007 Bulk fix scope clear before applied"]
        R08["BR-008 No duplicate activation effects"]
        R09["BR-009 Sensitive details hidden from unauthorised users"]
    end
    subgraph SGB [Principles - SOL-002 section 7.2]
        S01["SG-01 Identity and access - G-13"]
        S02["SG-02 Least privilege"]
        S03["SG-03 Human approval and accountability"]
        S07["SG-07 Ambiguity surfaced"]
        S08["SG-08 Untrusted input"]
        S10["SG-10 Auditability"]
    end
    subgraph HDR [Reserved human decisions - authority D DEC-007, Q-01]
        H1{{"PRC-02 D3 Mapping release"}}
        H2{{"PRC-03 D2 Dry-run gate - conditional Q-06"}}
        H3{{"PRC-04 D1 Activation approval"}}
        H4{{"PRC-05 D3 Sensitive change or bulk-fix authorisation"}}
    end
    subgraph ENF2 [Proposed logical enforcement - W proposed, not implemented]
        B02["LBB-02 Intake"]
        B03["LBB-03 Mapping"]
        B04["LBB-04 Business rules"]
        B05["LBB-05 Validation"]
        B06["LBB-06 Orchestration"]
        B07["LBB-07 Commit"]
        B08["LBB-08 Remediation"]
        B09["LBB-09 Approval enforcement"]
        B10["LBB-10 Access and data protection"]
        B13["LBB-13 Working state"]
        B14["LBB-14 History and evidence - IC-14, IC-15"]
        B16["LBB-16 Integration coordination"]
    end
    subgraph UNB [Unresolved governance]
        D07["DEC-007 Approval authority - D, owner STK-003"]
        D08["DEC-008 Recording, visibility, retention, export - D, owner STK-011 with STK-003"]
        PRV["Privacy - classifications unvalidated, owners G-15, residency DEC-001, G-03"]
        F14["FS-14 hold when evidence cannot be recorded - P, SPC-05"]
    end
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    C01 -.-|"enforced by"| B05
    C01 -.-|"enforced by"| B07
    C03 -.-|"enforced by"| B04
    C03 -.-|"enforced by"| B07
    C03 -.-|"per-record status"| B13
    C07 -.-|"no block accepts prior pay runs, detection G DPC-07"| B02
    C08 -.-|"no default stop threshold"| B04
    O16 -.-|"constrains"| B14
    R01 -.-|"enforced by"| B04
    R01 -.-|"checked before commit"| B07
    R02 -.-|"enforced by"| B13
    R03 -.-|"enforced by"| B07
    R04 -.-|"enforced by"| B03
    R05 -.-|"revalidation loop"| B06
    R05 -.-|"corrected records only"| B05
    R06 -.-|"enforced by"| B05
    R07 -.-|"enforced by"| B08
    R08 -.-|"enforced by"| B07
    R09 -.-|"enforced by"| B10
    S01 -.-|"enforced by"| B10
    S02 -.-|"enforced by"| B10
    S03 -.-|"enforced by"| B09
    S07 -.-|"enforced by"| B03
    S08 -.-|"intake"| B02
    S08 -.-|"every inbound exchange"| B16
    S10 -.-|"enforced by"| B14
    H1 -.-|"enforced by"| B09
    H2 -.-|"enforced by, if required"| B09
    H3 -.-|"enforced by"| B09
    H4 -.-|"enforced by"| B09
    B09 -->|"IC-14 with deciding person, AIB-008"| B14
    D07 -.-|"authority model open"| B09
    D08 -.-|"event scope open"| B14
    D08 -.-|"visibility and retention open"| B10
    PRV -.-|"open"| B10
    F14 -.-|"proposed, not confirmed"| B14
    class B02,B03,B04,B05,B06,B07,B08,B13,B14,B16,R01,R02,R03,R04,R05,R06,R07,R08,R09,S02,S07,S08,S10,H1,H3,H4,K2 stW
    class C01,C03,C07,C08,O16,K1 stC
    class S01,PRV,K4 stG
    class S03,H2,B09,B10,D07,D08,K5 stD
    class F14,K6 stP
    class K3 stA
```

Legend for Diagram 7: the shared notation applies. AIB-007 is drawn with its BIZ-007 text; the broader "no write path to any system of record" is a separate node labelled as the SOL-003 structural interpretation (DFF-07), linked as an interpretation, not as the rule. SG-03 and SG-06 are amber because their models or confirmation are open (DEC-007, PCR-013). No regulatory or statutory compliance is claimed (DEC-001, CON-005). History is not described as immutable (OOS-016).

### 3.8 Diagram 8: Operational Resilience Architecture

Title: Operational Resilience Architecture. Purpose: show the failure scenarios FS-01 to FS-14, their related exceptions, the behaviour the baseline requires, and what remains unresolved. Viewpoint: operational resilience. No retry, rollback, compensation, recovery time, error-rate threshold or service level is set (CON-008, G-04, G-10, DEC-017). Split in two.

Diagram 8a: FS-01 to FS-07.

```mermaid
graph LR
    %% SOL-006 Diagram 8a. DRAFT. From SOL-003 section 12 and SOL-005 section 11. No retry or recovery policy implied.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    F01["FS-01 Statutory engine unavailable or rule not evaluable - EXC-09, DF-11"]
    F02["FS-02 Dry run unavailable or partial - EXC-10, DF-13"]
    F03["FS-03 Commit unavailable - EXC-14, DF-18"]
    F04["FS-04 Commit partly completes or outcome unknown - EXC-14, DF-18"]
    F05["FS-05 One record fails at commit - EXC-12, DF-18, DF-19"]
    F06["FS-06 Source input unreadable - EXC-01, DF-01, DF-04"]
    F07["FS-07 Pay-code catalogue or hierarchy unavailable - EXC-03, EXC-04, DF-06 to DF-08"]
    W01["Limitation, never a pass, record not eligible for that check, LBB-05"]
    W02["Limitations shown, LBB-05, proceeding only if policy permits"]
    W03["Commit paused, eligibility and approvals kept, no control skipped, batch attention-required, LBB-07"]
    W04["Outcome treated as unknown until confirmed, record held for safe-retry check by STK-005, PRC-04 D3"]
    W05["Record isolated, others continue, routed to remediation, LBB-07, LBB-06"]
    W06["File-level reason, no records enter working state, LBB-02"]
    W07["Mappings and assignments left unresolved and visible, not released to validation, LBB-03"]
    O01["Open - re-run trigger G, escalation Q-03"]
    O02["Open - proceed after limited dry run D DEC-006, DEC-016, Q-06, repeat policy G"]
    O03["Open - retry D DEC-017, recovery owner D Q-05"]
    O04["Open - safe repeat G-01, state model G-16, retry D DEC-017"]
    O05["Open - failure reason content G"]
    O06["Open - format rules G-05, retention of rejected input G DPC-06"]
    O07["Open - currency of reference G, SOL-003 retry read is a consideration, not a policy DEC-017"]
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    F01 -->|"required behaviour"| W01
    F02 -->|"required behaviour"| W02
    F03 -->|"required behaviour"| W03
    F04 -->|"required behaviour"| W04
    F05 -->|"required behaviour"| W05
    F06 -->|"required behaviour"| W06
    F07 -->|"required behaviour"| W07
    W01 -.->|"unresolved"| O01
    W02 -.->|"unresolved"| O02
    W03 -.->|"unresolved"| O03
    W04 -.->|"unresolved"| O04
    W05 -.->|"unresolved"| O05
    W06 -.->|"unresolved"| O06
    W07 -.->|"unresolved"| O07
    class F01,F02,F03,F04,F05,F06,F07,W01,W02,W03,W04,W05,W06,W07,K2 stW
    class O01,O05,O06,O07,K4 stG
    class O02,O03,O04,K5 stD
    class K1 stC
    class K3 stA
    class K6 stP
```

Diagram 8b: FS-08 to FS-14 and failure paths without an FS.

```mermaid
graph LR
    %% SOL-006 Diagram 8b. DRAFT. From SOL-003 section 12 and SOL-005 section 11.
    classDef stC fill:#ffffff,stroke:#000000,stroke-width:3px
    classDef stW fill:#e8f0fe,stroke:#1a56db
    classDef stA fill:#f1f3f4,stroke:#5f6368,stroke-dasharray: 5 5
    classDef stG fill:#fdecea,stroke:#b3261e,stroke-dasharray: 5 5
    classDef stD fill:#fff4e5,stroke:#b06000,stroke-dasharray: 2 2
    classDef stP fill:#f3e8fd,stroke:#7b1fa2,stroke-dasharray: 1 3
    F08["FS-08 AI service unavailable - DF-09"]
    F09["FS-09 AI output invalid, uncertain or conflicting - EXC-05, DF-09"]
    F10["FS-10 Business rule evaluation fails - DF-14, no exception type SAF-07"]
    F11["FS-11 Approval authority unavailable or undefined - EXC-18, EXC-19"]
    F12["FS-12 Processing interrupted part-way - EXC-14, EXC-20"]
    F13["FS-13 Condition requires the whole batch to stop - EXC-13"]
    F14["FS-14 Audit or history recording fails - DF-21"]
    W08["Manual path, no stage waits on AI, LBB-11, AIB-012, CON-006"]
    W09["Uncertainty shown, manual review required, never auto-accepted, LBB-11"]
    W10["Treated as not evaluated, record not eligible, by analogy with EXC-09"]
    W11["Decision waits, no default approval, records eligible but not activated, LBB-09"]
    W12["Completed outcomes preserved, per-record status kept, LBB-06, LBB-13"]
    W13["Batch stopped, reason and scope reported, records keep status, LBB-04, LBB-06"]
    P14["Hold the decision or commit whose evidence cannot be recorded - P, SAF-08, not confirmed SPC-05"]
    O08["Open - model location G, IAF-06"]
    O09["Open - evaluation thresholds D DEC-014"]
    O10["Open - exception type G, SPC-04"]
    O11["Open - delegation and authority model D DEC-007"]
    O12["Open - resume or abandon D DEC-011, Q-02, recovery owner D Q-05"]
    O13["Open - stop conditions D DEC-006, no threshold CON-008"]
    O14["Open - IX-03 supply failure behaviour G, DEC-008"]
    N1["Identity provider unavailable - no access, effect on in-progress work G, DF-23"]
    N2["Measurement source unavailable - measures not reported, activation unaffected, DF-26"]
    N3["Provider absent - limitation, blocking effect D DEC-006, DF-12"]
    N4["Rollback of a committed activation - not described anywhere, G"]
    subgraph LEG [Legend - evidence status]
        K1["C Confirmed"]
        K2["W Working baseline"]
        K3["A Assumption"]
        K4["G Information gap"]
        K5["D Decision required"]
        K6["P Proposed interpretation"]
    end
    F08 -->|"required behaviour"| W08
    F09 -->|"required behaviour"| W09
    F10 -->|"required behaviour"| W10
    F11 -->|"required behaviour"| W11
    F12 -->|"required behaviour"| W12
    F13 -->|"required behaviour"| W13
    F14 -.->|"proposed handling"| P14
    W08 -.->|"unresolved"| O08
    W09 -.->|"unresolved"| O09
    W10 -.->|"unresolved"| O10
    W11 -.->|"unresolved"| O11
    W12 -.->|"unresolved"| O12
    W13 -.->|"unresolved"| O13
    P14 -.->|"unresolved"| O14
    class F08,F09,F10,F11,F12,F13,F14,W08,W09,W10,W11,W12,W13,N2,K2 stW
    class O08,O10,O14,N1,N4,K4 stG
    class O09,O11,O12,O13,N3,K5 stD
    class P14,K6 stP
    class K1 stC
    class K3 stA
```

Legend for Diagram 8: the shared notation applies. Solid arrows lead to behaviour the baseline requires (W); FS-14 leads by a dotted arrow to proposed handling (P). FS-10 behaviour is W by analogy with EXC-09 only (SAF-07). N1 to N4 are failure paths without an FS and are unconnected. Controls are never skipped to maintain throughput.

## 4. Diagram-to-Source Traceability Matrix

| Diagram | Primary sources | Identifiers preserved | Status of content |
| :-- | :-- | :-- | :-- |
| 1 Enterprise | SOL-002 1.4, 3.2; SOL-003 4, 6; SOL-004 3 | STK-001, STK-002, STK-006; XC-P01 to XC-P11; LL-01 to LL-10; I-1 to I-9; IX-01 to IX-03; AD-01; OOS-001 to OOS-003; CON-007; AIB-011; DEP-005 | W structure; XC-P A or G; AD-01 D |
| 2 Layered | SOL-003 5.2, 6, 18 | LL-01 to LL-10; LBB-01 to LBB-16; PCR-010, PCR-013; DEC-003, DEC-006, DEC-007, DEC-008, DEC-014, DEC-023; AD-02; G-01, G-10, G-15, G-16 | W proposed; LBB-09, LBB-10, LBB-12 D |
| 3 Process | ARC-002; OPS-002 via SOL-003 7; OPS-003; OPS-009 | VS-01 to VS-06; VSB-01; PRC-01 to PRC-06 steps and D points; EXC-01, EXC-12 to EXC-14, EXC-16, EXC-19 to EXC-21; AI-001 to AI-004; BR-001, BR-005; Q-02, Q-04, Q-06, Q-07; DEC-006, DEC-007, DEC-011, DEC-014, DEC-016, DEC-017, DEC-021; TV-14 | W process; gates D |
| 4 Component | SOL-003 5.1, 5.2, 8.2; SOL-002 3.3 | LBB-01 to LBB-16; AR-01 to AR-11; I-1 to I-7, I-9, IX-01 to IX-03 | W proposed |
| 5 Data flow | SOL-005 3, 4.1, 4.5, 5, 6, 2.4; SOL-002 4.2 | IC-01 to IC-16 exact names; DF-01 to DF-27; DF-C1 to DF-C6; TV-01 to TV-32; IAF-01, IAF-02, IAF-04, IAF-06, IAF-07, IAF-10; DFF-01, DFF-03, DFF-08 | W flows; external A or G; DF-C G |
| 6 Integration | SOL-004 3, 5, 6, 7, 8, 13; SOL-003 7.5, 10 | XC-P01 to XC-P11; I-1 to I-9; IX-01 to IX-03; SAF-12; IAF-01 to IAF-03, IAF-06, IAF-07, IAF-10; IPC-06; EXC-14, EXC-22, EXC-23; Q-03, Q-06, Q-09, Q-10; DEP-005; BR-001, BR-006; A-05 | W need; counterparts A or G |
| 7 Security | BIZ-005; BIZ-007; ARC-006; SOL-002 7; SOL-003 3, 11; SOL-005 14.1 | CON-001 to CON-008; OOS-016, OOS-017; AIB-001 to AIB-012; SG-01 to SG-12; BR-001 to BR-009; PRC-02 D3, PRC-03 D2, PRC-04 D1, PRC-05 D3; DEC-001, DEC-007, DEC-008, DEC-014; G-15; PCR-013; DFF-07; SPC-05; DPC-07 | C, W binding on approval, W proposed, D |
| 8 Resilience | SOL-003 12; SOL-005 11; SOL-004 10 | FS-01 to FS-14; EXC-01, EXC-03 to EXC-05, EXC-09, EXC-10, EXC-12 to EXC-14, EXC-18 to EXC-20; DF references; DEC-006, DEC-007, DEC-011, DEC-014, DEC-016, DEC-017; Q-02, Q-03, Q-05, Q-06; G-01, G-05, G-16; SAF-07, SAF-08; SPC-04, SPC-05; DPC-06 | W required behaviour; FS-14 P; recovery G or D |

Identifier coverage, checked by reading the Mermaid source:

| Set | Where it appears |
| :-- | :-- |
| LL-01 to LL-10 | Diagrams 1 and 2 |
| LBB-01 to LBB-16 | Diagram 2 (all), 4a and 4b (all between them) |
| AR-01 to AR-11 | Diagram 4 labels and table |
| XC-P01 to XC-P11 | Diagrams 1 and 6a (all) |
| I-1 to I-9, IX-01 to IX-03 | Diagrams 1, 6a and 6b (all twelve in each of 6a and 6b) |
| IC-01 to IC-16 | Diagram 5 key and edge labels; IC-02 and IC-03 only within "IC-01 to IC-05" ranges |
| DF-01 to DF-27, DF-C1 to DF-C6 | Diagrams 5a to 5d |
| TV-01 to TV-32 | Diagrams 5a to 5c |
| VS-01 to VS-06, VSB-01, PRC-01 to PRC-06 | Diagram 3 |
| AIB-001 to AIB-012, SG-01 to SG-12, BR-001 to BR-009, CON-001 to CON-008 | Diagrams 7a and 7b (CON-001 and CON-002 share a node) |
| FS-01 to FS-14 | Diagrams 8a and 8b |

## 5. Cross-Diagram Consistency Assessment

| Check | Result |
| :-- | :-- |
| LBB identifiers and responsibilities | Consistent across Diagrams 2, 4, 5, 6 and 7; names and responsibilities follow SOL-003 section 5.2. Short labels in 5 and 6 are abbreviations of the same blocks |
| AR-01 to AR-11 against SOL-003 | Consistent with the AR column of SOL-003 section 5.2, including the splits of AR-01, AR-03, AR-05, AR-07 and AR-11 |
| IC-01 to IC-16 against SOL-005 | Consistent; exact SOL-002 names used in the key (DFF-02 kept open for SOL-004) |
| XC-P01 to XC-P11 | Same names and statuses in Diagrams 1, 5 and 6; XC-P11 has no relationship ID in any view |
| I-1 to I-9, IX-01 to IX-03 against SOL-004 | All twelve present with their qualifications; IX-01 drawn as decision returning to the solution with request direction G (IAF-07), which differs from SOL-004 Diagram 1 (DGF-04) |
| VS, loop and VSB-01 against ARC-002 and OPS-002 | Consistent; loop to VS-03 for corrected records only; VSB-01 boundary only; dry-run gate conditional (SAF-09) |
| AIB, SG, BR and CON governance | Each item is linked to the same enforcing blocks named in SOL-003 sections 3 and 11; AIB-005, AIB-006 and SG-06 pending PCR-013 in every view |
| SOL-005 producer and consumer evidence | LBB-06 produces IC-08 (Diagrams 2, 5a); IC-06 client pay codes arrive inside DF-01 through I-4 (5a); LBB-04 and LBB-07 consume IC-11 (5a, 5b), as SOL-005 section 5 records despite SOL-003 section 9.2 (DFF-04) |
| AI boundary against deterministic processing | LBB-12 has exactly one edge, to LBB-11, in Diagrams 2, 4b, 5c, 6a and 7a; no AI node connects to LBB-04, LBB-05, LBB-07, LBB-09, LBB-16 or any XC-P; AI steps in Diagram 3 reach stages only as suggestions |
| Failure handling against the architecture | Every FS in Diagram 8 names the block that Diagrams 2 and 4 give that responsibility; the unknown-outcome hold in Diagram 3 (H4) and Diagram 8a (W04) have no onward outcome; FS-14 is P in both 7b and 8b |
| Layer interactions | One inconsistency in the source: the SOL-003 section 6 LL-09 interactions include LL-05 and omit LL-07 and LL-08 (DGF-01). Diagrams follow the LBB catalogue |

Diagram-level findings, local to SOL-006. They are reported, not corrected.

| DGF | Finding | Sources |
| :-- | :-- | :-- |
| DGF-01 | SOL-003 section 6 gives LL-09 interactions with "LL-02 to LL-06, LL-10". That range includes LL-05, although LBB-11 and LBB-12 have no LBB-16 interaction, and omits LL-07 (LBB-09 uses IX-01) and LL-08 (LBB-14 uses IX-03) | SOL-003 5.2, 6, 8.2; SOL-004 3.2 |
| DGF-02 | ARC-007 records PCR-006 as PENDING, while BIZ-005 records DEC-022 as DECIDED and SOL-005 section 2.4 records PCR-006 as accepted | ARC-007; BIZ-005; SOL-005 2.4 |
| DGF-03 | The SOL-005 source register lists SOL-003 and SOL-004 as version 0.1; both are now version 0.2 | SOL-005 2.2 |
| DGF-04 | SOL-004 Diagram 1 draws IX-01 from LBB-16 to the approval authority without the decision return noted in IAF-07, and draws the unresolved XC-P06 and XC-P11 relationships as directed arrows | SOL-004 11.1, 13.5 |
| DGF-05 | SOL-004 section 8 still gives IC-06 the short name "Pay-code reference" and its I-4 route status as W, while SOL-005 records the route as C by review decision | SOL-004 8; SOL-005 2.4, 5 |
| DGF-06 | SOL-005 section 5 lists LBB-13 as a consumer of IC-12 and LBB-08 as a consumer of IC-14; SOL-003 section 9.2 does not. This has the same nature as DFF-04 | SOL-003 9.2; SOL-005 5 |

Proposed changes, recorded here only and not applied:

| DGC | Proposed change | Rationale |
| :-- | :-- | :-- |
| DGC-01 | Correct the LL-09 interaction list in SOL-003 section 6 to LL-02, LL-03, LL-04, LL-06, LL-07, LL-08 and LL-10 | DGF-01 |
| DGC-02 | Update the PCR-006 change status in ARC-007 to reflect the Task 04.5 review | DGF-02 |
| DGC-03 | Align SOL-004 Diagram 1 with IAF-07 and draw unresolved relationships without arrowheads | DGF-04 |
| DGC-04 | Align SOL-004 section 8 IC-06 name and route status with SOL-002 and SOL-005 | DGF-05, DFF-02 |
| DGC-05 | Reconcile the SOL-003 section 9.2 consumers of IC-11, IC-12 and IC-14 with SOL-005 section 5 | DGF-06, DFF-04 |

## 6. Carry-Forward Issue Register

None of these items is resolved by assumption. "Effect" names the diagrams that would change when the item is decided or applied.

### 6.1 Open SOL-005 findings

| Item | Status | Effect on diagrams |
| :-- | :-- | :-- |
| DFF-02 IC-06, IC-07 short names in SOL-003, SOL-004 | Open | None in SOL-006, which uses SOL-002 names; DGC-04 |
| DFF-04 SOL-003 9.2 omits LBB-04, LBB-07 as IC-11 consumers | Open | 5a, 5b follow SOL-005; DGC-05 |
| DFF-05 IX-01 triggers; PRC-03 D2 conditional | Open | 3, 7b show PRC-03 D2 as conditional |
| DFF-07 AIB-007 text versus structural interpretation | Open | 7a keeps them as separate nodes |
| DFF-08 IC-16 consumers are stakeholders; delivery not stated | Open | 5c STK4 node G |
| DFF-09 Jurisdiction context treated as part of IC-10 | Open, P | 5a IC-10 edges |
| DFF-10 Dry-run gate position S10 or S11 | Open, no change | 3 places the gate after eligibility without fixing S10 or S11 |
| DFF-11 Banking masking on outbound I-1 not stated | Open | 5a DF-11, 7a CON-004 |
| DFF-12 IX-03 receives events versus IAF-04 separation | Open | 5c, 6a follow the IAF-04 separation |

### 6.2 SOL-003 and SOL-004 findings

SOL-003 records SAF-01 to SAF-12 without a resolution status, and SOL-004 and SOL-005 carry SAF-07, SAF-08, SAF-09 and SAF-12 as open. No source records any SAF or IAF as resolved. Inspection found SAF-01 and SAF-11 still present in the repository.

| Item | Status | Effect on diagrams |
| :-- | :-- | :-- |
| SAF-01 AD-01 to AD-03 have no register entry | Open; BIZ-005 has no AD entry | 1, 2: AD-01, AD-02 drawn as D |
| SAF-02 AR-01 split across LBB-02, LBB-06 | Open | 4 AR table |
| SAF-03 CAP-015 release gate outside AR-09 | Open | 3 H1, 4b, 7b: LBB-09 enforces release |
| SAF-04 No story for AI-003, AI-004 | Open | 3 A5, 5c |
| SAF-05 PRC-03 S1, S9 human-triggered, deterministic execution | Open | 3 V3 label |
| SAF-06 No staleness rule | Open | 5a TV-15 proposed |
| SAF-07 No exception for rule evaluation failure | Open | 8b FS-10 |
| SAF-08 FS-14 hold not in baseline | Open | 7b, 8b P nodes |
| SAF-09 Dry-run gate on main path while Q-06 open | Open | 3 H2 conditional |
| SAF-10 PRC-06 S7 standard step while CAP-030 provisional | Open | 2 LBB-15, 5c TV-30 D |
| SAF-11 `tech-stack.md` and SVG carry EPC-02 to EPC-04 items | Open; labels still present | None: SOL-006 does not use them |
| SAF-12 Notification, fraud, dispute, escalation routes | Open | 1 GRT, 5d, 6a N1 to N4 |
| IAF-01 I-8 outside LBB-16 | Open | 1, 5b, 6a |
| IAF-02 XC-P11 and LBB-10 reference | Open | 5c, 6a undirected G line |
| IAF-03 I-3 to XC-P01 or XC-P04 | Open | 1, 5b, 6a dotted XC-P04 edge |
| IAF-04 IX-03 trigger | Open | 5c, 6a, 6b |
| IAF-05 Approval authority, facility, sources not XC-P | Open | 1, 6a labels |
| IAF-06 Model location outside LBB-16 | Open | 5d DF-C6, 6a GAI |
| IAF-07 IX-01 direction | Open | 1, 5b, 6a decision inbound, request G |
| IAF-08 I-7 trigger for statutory data | Open | 5a DF-12 |
| IAF-09 Jurisdiction reference source | Open | 5a LBB-03 TV-07 |
| IAF-10 XC-P06 source role | Open | 1, 5d, 6a |

### 6.3 Proposed changes not yet applied

| Item | Recorded status | Effect on diagrams |
| :-- | :-- | :-- |
| PCR-001 | APPLIED_OUTSIDE_TASK_02 in ARC-007 | None |
| PCR-002, PCR-003, PCR-005, PCR-007, PCR-008, PCR-009 | PENDING | None identified |
| PCR-004 Hand-off once DEC-021 decided | PENDING | 3 VSB-01, 6a I-8 |
| PCR-006 DEC-022 to DECIDED | PENDING in ARC-007, although DEC-022 is DECIDED (DGF-02) | None; DEC-022 treated as C |
| PCR-010 CAP-008, CAP-009 | PENDING | 2, 4b, 7: LBB-09, LBB-10 proposed |
| PCR-011 Activation context story | PENDING | 5a DF-02 |
| PCR-012 Activation approval story | PENDING | 3 H3 |
| PCR-013 AIB-005, AIB-006 pending | PENDING | 2, 7a |
| PCR-014 VS-03 dry run for corrections | PROPOSED | 3, 5b Q-07 |
| PCR-015 Abandon criterion | PROPOSED | 3 E20 |
| PCR-016 ARC-006 decision table | PROPOSED | None |
| EPC-01 AD items in BIZ-005 | Not applied | 1, 2 |
| EPC-02 to EPC-04 SVG and `tech-stack.md` labels | Not applied | None |
| EPC-05 Data owners and system of record | Not applied | 5 (no owners drawn) |
| SPC-01 AR-09 covers mapping release | Not applied | 3, 4b, 7b |
| SPC-02 Stories for AI-003, AI-004 | Not applied | 3, 5c |
| SPC-03 Staleness definition | Not applied | 5a TV-15 |
| SPC-04 Rule evaluation failure exception | Not applied | 8b FS-10 |
| SPC-05 Evidence-recording hold under DEC-008 | Not applied | 7b, 8b |
| SPC-06 PRC-06 S7 conditional on DEC-023 | Not applied | 2, 5c |
| IPC-01 XC-P11 relationship | Not applied | 5c, 6a |
| IPC-02 Model location | Not applied | 5d, 6a |
| IPC-03 I-8 boundary observation | Not applied in SOL-004 text; drawn so here | 1, 6a |
| IPC-04 Separate LBB-14 recording and IX-03 supply triggers | Not applied | 5c, 6b |
| IPC-05 Relationships for unmodelled routes | Not applied | 5d, 6a |
| IPC-06 XC-P04 as commit target | Not applied | 1, 5b, 6a |
| IPC-07 Jurisdiction reference source | Not applied | 5a |
| IPC-08 XC-P06 as source | Not applied | 1, 5d, 6a |
| DPC-01 IC-08 producer | Applied by review authorisation | 2, 5a show LBB-06 |
| DPC-02 Name the eight unnamed concepts | Not applied | 5 "unnamed G" labels |
| DPC-03 SOL-004 IC-06, IC-07 | I-4 route applied; name alignment open | DGC-04 |
| DPC-04 DEC-022 status | Resolved | None |
| DPC-05 Per-flow minimisation | Not applied | 5a, 7a |
| DPC-06 Rejected input and masked inputs in DEC-008 | Not applied | 8a O06 |
| DPC-07 Detect historical content | Not applied | 5a HIST, 7b |

### 6.4 Structural decisions, decisions and questions

| Item | Status | Effect on diagrams |
| :-- | :-- | :-- |
| AD-01 Placement relative to XC-P01 | D | 1, 2, 4, 5, 6: every boundary; LBB-16 to XC-P01 exchanges may become internal |
| AD-02 Working state and system of record | D; working assumption A (SOL-005 2.4) | 2 LL-08, 5b XC-P01 node |
| AD-03 Stack adoption | D | None; outside the logical views |
| DEC-001 Jurisdiction | OPEN, owner STK-010 | 7a, 7b privacy and residency; 5d DF-C4 |
| DEC-006 Blocking and stop policy | OPEN | 3 R2, H2; 8a, 8b |
| DEC-007 Approval authority | OPEN, owner STK-003 | 3, 5b, 7b, 8b |
| DEC-008 Recording, visibility, retention, export | OPEN | 2, 5c, 7b, 8b |
| DEC-015 Authoritative engine | OPEN | 1, 6a XC-P03 |
| DEC-016 Dry-run scope | OPEN | 3, 5a, 6a, 8a |
| DEC-017 Retry and recovery | OPEN | 3 H4, 8a, 8b |
| DEC-021 Hand-off | OPEN | 3, 5b, 6a, 6b |
| DEC-023 Outcome measurement | OPEN | 2, 5c, 6a |
| Q-01 Approver and separation of duties | Open | 2, 7b |
| Q-02 Resume or abandon | Open | 3 E20, 8b |
| Q-03 Tax finding escalation | Open | 5d, 6a, 8a |
| Q-04 Cohort with unresolved records | Open | 3 E16 |
| Q-05 Recovery owner | Open | 5b, 8a, 8b |
| Q-06 Dry-run gate | Open | 1, 3, 5a, 6a, 6b, 8a |
| Q-07 Dry run on corrections | Open | 3, 5b: not drawn |
| Q-08 Required field not applicable | Open | None directly; affects LBB-04 rules |
| Q-09 Fraud indicators | Open | 5d, 6a |
| Q-10 Disputes | Open | 5d, 6a |

### 6.5 Inconsistencies between the Task 04.5 review and the repository

1. ARC-007 still shows PCR-006 as PENDING, although BIZ-005 records DEC-022 as DECIDED on 2026-12-03 (DGF-02).
2. BIZ-005 records DEC-022 as DECIDED, so no register still shows it as OPEN. The RSK entry that cites DEC-022 as conflicting retains its original wording, which is historical context only.
3. SOL-004 section 8 shows the IC-06 I-4 route as W, while the review records it as C (DGF-05).

### 6.6 Other Task 04.1 to 04.5 gaps

G-01, G-02, G-03, G-04, G-10, G-13, G-15 and G-16 have the widest effect on the diagrams: they hold every external counterpart, every recovery path and every status behaviour at A or G. G-17 holds DF-C2 and DF-C3. The eight unnamed concepts of SOL-005 section 3 remain G.

## 7. Validation Findings

### 7.1 Source-level validation

Every Mermaid block was checked by reading and by a scripted text scan against Mermaid 8.8.0 constraints. Results:

| Check | Result |
| :-- | :-- |
| Syntax subset | `graph` only; no `direction`, no `:::` shorthand, no `&` chaining, no links to subgraph IDs, no `click` |
| Labels | Every node and edge label quoted; no unescaped double quotes inside labels |
| Classes | Every `class` statement names defined nodes; six class definitions per view |
| Missing nodes or identifiers | None found against the coverage table in section 4 |
| Duplicate or inconsistent identifiers | Node IDs unique within each view; subgraph IDs distinct from node IDs |
| Broken references | None: every DF, TV, I, IX, LBB and XC-P reference exists in its source |
| Contradictory arrows | None: IX-01 is inbound in every view; I-8 runs XC-P01 to XC-P02 in every view |
| Unsupported information flows | None drawn as established: DF-C routes unconnected, I-7 return absent, I-8 boundary only, IX-03 hold rule P, LBB-12 only to LBB-11, no default approval, no outcome after H4 or W04, no dry run on corrections |
| Misleading certainty | Proposed enforcement labelled "not implemented"; XC-P counterparts never solid unless the existence is W |
| Legends | Same six codes and same styles in every view |
| Cross-diagram contradictions | None beyond DGF-01 to DGF-06, which are source findings |

### 7.2 Rendering

Rendering was not performed. No Mermaid CLI is installed, and the attempt to run Mermaid CLI 8.8.0 pinned to Mermaid 8.8.0 through npx, from the session scratchpad, was denied by the session permission system. Under prompt rule 5 the block was not worked around. Validation is therefore source-level only, and no claim is made that any diagram renders.

What was run: the fifteen blocks were extracted to the session scratchpad and checked by a Node script for unsupported constructs, subgraph syntax, quoted labels, duplicate node IDs, edges to undefined nodes or to subgraphs, and class statements naming undefined nodes or classes. All fifteen passed. A second script confirmed that every identifier in the coverage table of section 4 occurs in the Mermaid source; IC-02 and IC-03 occur only within "IC-01 to IC-05" ranges and in the key table. A scan of this kind cannot prove that Mermaid 8.8.0 lays out or parses every view, so a render in the target documentation environment remains recommendation 8.

## 8. Handover to Task 04.7, Architecture Review

The Task 4 learning guide, section 6, activity 4.7, states: "Review completeness, consistency, traceability, security, scalability, maintainability, integration and data-flow coverage. Record findings and conditions for approval." Expected output: Architecture Review Report. Nothing further is assumed about its scope.

| Item | Content |
| :-- | :-- |
| Inputs offered | This diagram pack; SOL-001 to SOL-005; the traceability matrix in section 4; the consistency assessment in section 5; the carry-forward register in section 6 |
| Coverage the review can use | Consistency and traceability (sections 4, 5); security (Diagram 7); integration (Diagram 6); data-flow coverage (Diagram 5); resilience (Diagram 8) |
| Not assessable from this pack | Scalability and maintainability: no volumes, service targets or technology are set (G-04, G-10, DEC-022, AD-03) |
| Conditions likely to matter | AD-01, AD-02, DEC-007, DEC-008, DEC-001, G-01, G-02, G-15, G-16 |
| Findings to carry | DGF-01 to DGF-06 and DGC-01 to DGC-05, with the open SAF, IAF and DFF items |

Recommendations for human review, highest priority first:

1. Decide AD-01, or instruct Task 04.7 to review both options; every boundary in the pack depends on it.
2. Decide AD-02 with the XC-P01 owner and close G-01, so that I-3, DF-18 and the recovery paths in Diagram 8 can be refined.
3. Decide DEC-007 and Q-01, so that the reserved decisions in Diagrams 3 and 7b have an authority model.
4. Name the governance owners (G-15), confirm AIB-005 and AIB-006 (PCR-013) and decide DEC-008, so that Diagram 7 controls can move from proposed to confirmed.
5. Decide DEC-006, DEC-016, Q-06 and Q-07, so that the dry-run gate and stop conditions in Diagram 3 stop being conditional.
6. Review DGC-01 to DGC-05 with the owners of SOL-003, SOL-004 and ARC-007.
7. Run Task 03 Part 2 to supply the state model (G-16) that Diagrams 3 and 8 need.
8. Render the pack with a Mermaid 8.8.0 renderer in the target documentation environment before publication.

## 9. Governance Statement

| Item | Status |
| :-- | :-- |
| Status | Task 04.6 working diagram pack, DRAFT |
| Authority | Task 04 working analysis under CLAUDE.md, DEC-022 and the Task 04.6 prompt; no separate authorisation record exists |
| Files created | One: `docs/solution/SOL-006-architecture-diagrams.md` |
| Existing files changed | None |
| Proposed changes applied | None; DGC-01 to DGC-05 are recorded here only |
| Repository identifiers created | None other than SOL-006; DGF and DGC are local |
| Commits, pushes, pull requests | None |
| Formal human approval | Not obtained; nothing has been approved |
| Next step | Stop. Await explicit human approval before Task 04.7 |

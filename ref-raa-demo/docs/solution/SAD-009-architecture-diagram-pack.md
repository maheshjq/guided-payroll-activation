# SAD-009 — Architecture Diagram Pack

| Attribute | Value |
|---|---|
| Document ID | SAD-009 |
| Version | 0.1.0 |
| Status | DRAFT — for human review. Not VALIDATED or APPROVED (README §3). |
| Date | 2026-11-27 |
| Authority | AUTH-029 (Task 04 learning activities). File saved to the repository on the explicit written instruction of the project reviewer in the session on 2026-11-27 ("I authorize saving this output to the repository"). **This authorisation has not yet been recorded in GOV-001** (see the Governance Statement). |
| Source | Task 4.6 working analysis (session, 2026-11-27), produced read-only against `main` at `22b6f3d` |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Proposed reviewers | STK-002, STK-014, STK-008, STK-010, STK-011, STK-012, STK-007 (proposed only; not confirmed) |
| Knowledge classification | Logical architecture diagram pack. No technology, vendor, protocol, database or hosting is selected (AUTH-029). No physical or deployment architecture is defined. |
| Companions | SAD-001 to SAD-008 (all DRAFT; SAD-008 is untracked at the time of writing) |

**Session labels.** "Task 4.6 — Architecture Diagrams" and "Task 4.7 — Architecture Review" are session labels for Task 04 sub-steps. They are not repository task IDs. Their definitions come from the reviewer's instructions, not from a governed source.

**Identifiers.**
- **Document-local labels.** CF-nn (carry-forward findings raised here) and the diagram node keys inside the Mermaid sources are local to this document. They are **not** repository-wide identifiers (README §5, document-local labels).
- **Labels from SAD-008.** LOCAL-DF-nn, LOCAL-TV-nn and LOCAL-Q-nn are SAD-008 document-local labels, cited here by reference. DF-01 means LOCAL-DF-01.
- **Existing baseline IDs:** every other identifier.

**Evidence labels.** **C** = confirmed; **W** = working baseline; **A** = assumption; **G** = information gap; **D** = decision requiring approval; **P** = proposed interpretation (not a baseline class).

---

## 1. Executive Summary

**What this is.** Eight logical architecture diagrams for the AI-native customer onboarding solution, drawn from Tasks 1 to 4.5. They are evidence-traceable.

**What every diagram has in common**
- The same identifiers.
- The same C/W/A/G/D/P styling.
- The same edge rules.

**Edge rules.** These are the most important convention in the pack:

| Edge | Meaning |
|---|---|
| Solid arrow | An evidenced information flow or workflow transition |
| Solid line, no arrowhead | An ARC-005 dependency. It has **no** information direction. |
| Dashed arrow | P, a candidate (G), or a pending decision (D) |
| Dashed line | An association or annotation, never an interface |

**What the pack keeps intact**
- AI is shown as advisory only, with no edge to a decision, the release gate or any external capability.
- Every human decision right is shown.
- The deterministic release gate is shown.
- The escalation hold has no exit.
- Identity verification and screening are unordered, as are the core banking and CRM establishment branches.
- The REL-077, REL-078 and REL-079 dependencies are drawn as dependencies only.

**Validation.** The checks were structural only, run by a script in the session scratchpad.

| Result | Detail |
|---|---|
| Structural errors | None in any of the eight diagrams |
| Identifier coverage | Complete for LBB, SOL, INF, DF, DF-X, DF-U, TV, XC, REL and its groups, VS, AIB, DR, CTL and IF |
| Forbidden-edge patterns | None found |
| Rendering | **Not performed.** No Mermaid renderer or parser was available, and none was installed. |

**New findings while consolidating.** There are 11, CF-01 to CF-11 in §6. The most important:

- **The Task 4.5 finding LOCAL-Q-12 in SAD-008 was wrong.** SAD-002 line 72 *does* state that its arrows show dependency direction (CF-01).
- **SAD-003 §4 and §7.1, and SAD-002 §6,** still contain wording that SAD-005 corrected later: LBB-12 tied to retention, and XC-07 and XC-08 described as interactions (CF-02 to CF-05).
- **The SAD-004 interaction lists are not symmetric.** 12 pairs are recorded in one direction only (CF-07).

---

## 2. Sources Inspected and Limitations

| Source | What was used | Status |
|---|---|---|
| CLAUDE.md; GOV-001 (AUTH-029, AUTH-030, HRD-016, HRD-017) | Governance | Read during the session |
| BIZ-008 AIB-001 to 010; BIZ-005 (targeted) | Constraints, assumptions, decisions | Read during the session |
| ARC-002 (XC), ARC-003 (VS exit criteria), ARC-004 decision rights DR-01 to DR-13 (authority, type, AI role), ARC-005 (full), ARC-007 (SOL) | Business architecture | Partial / full as stated |
| OPS-002 (full structured), OPS-003 (E01 to E20), OPS-004, OPS-005 (selected), OPS-007 (full) | Process, control and exception evidence | As in SAD-008 §2.2 |
| SAD-001 (Task 4.1) | §1 headline and capability table; headings | Partial |
| SAD-002 (Task 4.2) | §1 (including the context diagram), §5, §6, §7 | Partial |
| SAD-003 (Task 4.3) | §1 to §7.2, §8, §9 to §12, §13.1, §14 to §20, corrections table | Mostly read. Diagrams 13.2 to 13.8 **not read**. |
| SAD-004 | Full | Read |
| SAD-005 (Task 4.4) | Including the §11 diagrams and §12 | Read |
| SAD-006, SAD-007 | Full / searched | Read |
| SAD-008 (Task 4.5) | The Task 4.5 report | **Untracked DRAFT** in the working tree at the time of writing (SHA-256 `a244b68d76e840fc06af47b787f7c7d775af45d7dd886bc405307c797fa52ffa`). Not committed, not recorded in GOV-001, not approved. |

**Limitations**
- BIZ-001 to 004, BIZ-006, BIZ-007, ARC-001, ARC-006, OPS-001, OPS-006, OPS-008 and the `validation/` reports were not inspected.
- The "Task 4.3 Working Reconciliation Version" is still unavailable.
- The course roadmap is not in the repository, and the definitions of Task 4.6 and 4.7 come from the reviewer's instructions.
- No prior Task 4 output is treated as approved: SAD-001 to SAD-007 are DRAFT under HRD-017, and SAD-008 is an uncommitted DRAFT.

---

## 3. The Eight Diagrams

### 3.0 Conventions for the whole pack

**Node styling** (`classDef`, the same in every diagram)

| Class | Look | Meaning |
|---|---|---|
| `c` | green | **C**: confirmed, a binding constraint |
| `w` | blue | **W**: working baseline |
| `a` | amber | **A**: assumption. Defined but unused; assumptions are written on the XC labels as "A/G". |
| `g` | white, dashed border | **G**: information gap |
| `d` | orange | **D**: decision requiring approval |
| `p` | purple | **P**: proposed interpretation |
| `lbb` | grey | Logical building block or process element. The LBB grouping is **P**; the SOL anchors are **W**. |
| `xc` | neutral | External capability. Its status is written in the label. |
| `hum` | cream | Human actor or human activity |

**Edge rules.** Each diagram's legend says which of these it uses.

| Edge | Meaning |
|---|---|
| `-->` solid arrow | An evidenced information flow or workflow transition (W or C). It does not set timing, a protocol or a transaction. |
| `---` solid line, no arrowhead | An ARC-005 `DEPENDS_ON_EXTERNAL` dependency (W). **It has no information direction.** |
| `-.->` dashed arrow | A P interaction, a candidate flow (G), or a D path. The label says which. |
| `-.-` dashed line | An undirected association, a P interaction, or an annotation. Not an interface or a flow. |

**Labels.** No label names a technology, protocol, store or schema.

### Diagram 1: Overall Enterprise Architecture

**Purpose.** The enterprise context: actors, the solution boundary, logical layers, external capabilities and governance boundaries.
**Viewpoint.** Enterprise context (business and enterprise).
**Legend.** Dashed arrows: actor interaction (P, SAD-003 §4). Solid lines: ARC-005 dependencies (W). Dashed lines: associations or annotations.
**Note.** No edges are drawn between layers, so no sequence is implied (see Diagrams 2 and 4).

```mermaid
flowchart LR

  classDef c fill:#e3f2e8,stroke:#2f7d4a,color:#1b1d22
  classDef w fill:#e2ebf5,stroke:#2f5f8f,color:#1b1d22
  classDef a fill:#fdf3d8,stroke:#9a7410,color:#1b1d22
  classDef g fill:#ffffff,stroke:#6b6f78,stroke-dasharray: 4 3,color:#1b1d22
  classDef d fill:#fbe3d3,stroke:#b4561f,color:#1b1d22
  classDef p fill:#ece4f6,stroke:#6b4a9a,color:#1b1d22
  classDef xc fill:#ffffff,stroke:#5a6170,color:#1b1d22
  classDef hum fill:#fff8e6,stroke:#8a6a12,color:#1b1d22
  classDef lbb fill:#f1f3f5,stroke:#495057,color:#1b1d22

  subgraph ACT["Business actors - BIZ-003 role archetypes W - owners not confirmed DEC-101"]
    A1["STK-003 Applicant<br/>content untrusted - AIB-008"]
    A2["STK-004 Assisted-channel staff<br/>only if an assisted channel is in scope - D DEC-004"]
    A3["STK-005 / STK-006 Operations"]
    A4["STK-008 Financial-crime reviewers"]
    A5["STK-002 / STK-007 / STK-010 / STK-012 / STK-013<br/>Governance and assurance roles"]
    A6["STK-014 Provider service management<br/>PRC-19 human activity - W"]
  end
  subgraph SB["Onboarding solution boundary - logical, technology-neutral - SOL-01 to SOL-19 W - LBB grouping P"]
    LY1["LY-1 Experience and interaction<br/>LBB-01, LBB-10 - trust boundary"]
    LY2["LY-2 Intake and information processing<br/>LBB-02, LBB-03 - grouping"]
    LY3["LY-3 Business rules and policy evaluation<br/>LBB-04 - single precedence point AIB-006"]
    LY4["LY-4 AI-assisted intelligence<br/>grouping only - LBB-16 P - advisory, not a decision layer"]
    LY5["LY-5 Workflow and orchestration<br/>LBB-11, LBB-07 - progression gating"]
    LY6["LY-6 Human review and decision<br/>LBB-06, LBB-08 - AIB-001, AIB-003"]
    LY7["LY-7 Information and evidence<br/>grouping - LBB-06 evidence part, LBB-11"]
    LY8["LY-8 Enterprise coordination<br/>LBB-05, LBB-09 - grouping - no integration component VP-13"]
    LY9["LY-9 Audit, monitoring and governance<br/>LBB-12, LBB-13, LBB-14, LBB-15"]
  end
  subgraph GOVB["Governance boundaries"]
    GB1["Binding AI and automation boundary<br/>AIB-001 to AIB-010 - C"]
    GB2["Regulator CBSL - STK-020<br/>obligations not identified - G OQ-002, OQ-017<br/>no compliance claimed"]
    GB3["Open governance decisions - D<br/>DEC-005, DEC-007, DEC-011, DEC-102, DEC-103, DEC-104"]
  end
  subgraph ENT["Enterprise capability boundary - XC modelled in ARC-002 - not verified"]
    X01["XC-01 Core banking<br/>not replaced - C CON-002<br/>system and interface A/G"]
    X02["XC-02 CRM / customer master<br/>not replaced - C CON-002<br/>system and interface A/G"]
    X03["XC-03 Identity verification<br/>provider not replaced - C CON-005<br/>system and interface A/G"]
    X04["XC-04 Screening<br/>no confirmed non-replacement constraint<br/>system and interface A/G"]
    X05["XC-05 Financial-crime investigation<br/>outside scope - C SCP-OUT-011<br/>system and interface A/G"]
    X06["XC-06 MRM / AI governance<br/>existence G - OQ-006"]
    X07["XC-07 Data protection and privacy<br/>existence and interface G"]
    X08["XC-08 Identity and access management<br/>existence and interface G"]
    X09["XC-09 Records retention<br/>existence and interface G"]
  end
  A1 -.->|"interacts - P"| LY1
  A2 -.->|"interacts - P, D DEC-004"| LY1
  A3 -.->|"review and decide - P"| LY6
  A3 -.->|"queues - P"| LY5
  A4 -.->|"DR-03, DR-04, DR-05 - P"| LY6
  A5 -.->|"oversight and assurance - P"| LY9
  A5 -.->|"rule governance - P"| LY3
  LY8 ---|"REL-011, REL-074 - via LBB-05 - W dependency"| X03
  LY8 ---|"REL-014, REL-075 - via LBB-05 - W dependency"| X04
  LY8 ---|"REL-037 - via LBB-09 - W dependency"| X01
  LY8 ---|"REL-038 - via LBB-09 - W dependency"| X02
  LY6 ---|"REL-017 - via LBB-08 - W dependency"| X05
  LY6 ---|"REL-079 - via LBB-08 - W dependency"| X08
  LY6 ---|"REL-078 - via LBB-06 - W dependency"| X09
  LY9 ---|"REL-076 - via LBB-14 - W dependency"| X06
  LY1 ---|"REL-077 - via LBB-01 - W dependency"| X07
  A6 -.- X03
  A6 -.- X04
  GB1 -.- SB
  GB2 -.- SB
  GB3 -.- SB
  class A1,A2,A3,A4,A5,A6 hum
  class LY1,LY2,LY3,LY4,LY5,LY6,LY7,LY8,LY9 lbb
  class GB1 c
  class GB2 g
  class GB3 d
  class X01,X02,X03,X04,X05,X06,X07,X08,X09 xc
```

### Diagram 2: Layered Solution Architecture

**Purpose.** The nine logical layers, the 16 LBBs with their responsibilities and SOL anchors, and the cross-cutting concerns.
**Viewpoint.** Logical solution, layered.
**Legend.** Only four layers are distinct responsibilities: LY-1, LY-3, LY-5 and LY-6. LY-7 cannot nest its blocks, because LBB-06 and LBB-11 already sit in other layers, so it is shown as a grouping note. Dashed arrows are P. Dashed lines are annotations.
**Note.** These are layers, not deployment tiers.

```mermaid
flowchart TB

  classDef c fill:#e3f2e8,stroke:#2f7d4a,color:#1b1d22
  classDef w fill:#e2ebf5,stroke:#2f5f8f,color:#1b1d22
  classDef a fill:#fdf3d8,stroke:#9a7410,color:#1b1d22
  classDef g fill:#ffffff,stroke:#6b6f78,stroke-dasharray: 4 3,color:#1b1d22
  classDef d fill:#fbe3d3,stroke:#b4561f,color:#1b1d22
  classDef p fill:#ece4f6,stroke:#6b4a9a,color:#1b1d22
  classDef xc fill:#ffffff,stroke:#5a6170,color:#1b1d22
  classDef hum fill:#fff8e6,stroke:#8a6a12,color:#1b1d22
  classDef lbb fill:#f1f3f5,stroke:#495057,color:#1b1d22

  subgraph LY1["LY-1 Experience and interaction - distinct - trust boundary where AIB-008 starts"]
    L01["LBB-01 Applicant interaction and capture<br/>save and resume, consent recording, guidance, document intake<br/>SOL-01, SOL-03, SOL-04, SOL-05"]
    L10["LBB-10 Customer communication and information requests<br/>approved templates, validated slots<br/>SOL-14"]
  end
  subgraph LY2["LY-2 Intake and information processing - grouping"]
    L02["LBB-02 Document interpretation<br/>advisory extraction with source linkage<br/>SOL-06"]
    L03["LBB-03 Information matching and discrepancy explanation<br/>deterministic matching first<br/>SOL-08"]
  end
  subgraph LY3["LY-3 Business rules and policy evaluation - distinct - AIB-006"]
    L04["LBB-04 Rules and policy evaluation<br/>approved, versioned rules only - rule content G<br/>SOL-02, SOL-07"]
  end
  subgraph LY4["LY-4 AI-assisted intelligence - grouping only - not a decision layer"]
    L16["LBB-16 AI execution boundary - P proposal, no SOL anchor VP-14<br/>untrusted input, least privilege, advisory output only"]
    AIF["AI-001 to AI-009 sit inside LBB-01, 02, 03, 06, 07, 10, 13<br/>each pending - D DEC-007"]
  end
  subgraph LY5["LY-5 Workflow and orchestration - distinct - progression gating"]
    L11["LBB-11 Onboarding orchestration and state<br/>state model G EG-13<br/>SOL-15"]
    L07["LBB-07 Work and exception management<br/>queues, ageing, human-only resolution<br/>SOL-11"]
  end
  subgraph LY6["LY-6 Human review and decision - distinct - AIB-001, AIB-003"]
    L06["LBB-06 Evidence and case assembly<br/>hosts DR-03, DR-06, DR-07, DR-09<br/>SOL-10"]
    L08["LBB-08 Decision and approval management<br/>DR-01, DR-04, DR-05, authority DR-13<br/>SOL-12"]
  end
  subgraph LY8["LY-8 Enterprise coordination - grouping"]
    L05["LBB-05 Verification and screening coordination<br/>SOL-09"]
    L09["LBB-09 Account establishment control - deterministic<br/>SOL-13"]
  end
  subgraph LY9["LY-9 Audit, monitoring and governance - grouping of four blocks"]
    L12["LBB-12 Decision and AI contribution audit<br/>SOL-16"]
    L13["LBB-13 Operational analytics and forecasting<br/>SOL-17"]
    L14["LBB-14 AI oversight and fallback control<br/>SOL-18"]
    L15["LBB-15 Quality assurance<br/>SOL-19"]
  end
  LY7N["LY-7 Information and evidence management - grouping only<br/>LBB-06 evidence part and LBB-11 application information<br/>no separate block"]
  subgraph XCUT["Cross-cutting concerns"]
    CC1["AIB-001 to AIB-010 - C"]
    CC2["Recording - AIB-007 C, REQ-036 W - via LBB-12"]
    CC3["Identity and access - XC-08 existence G - REL-079"]
    CC4["Privacy and residency - CON-009 C, content G, DEC-011 D"]
    CC5["Manual fallback - AIB-009 C, CTL-025"]
  end
  NOAI["No path from LY-4 to LBB-08 decisions, LBB-09 requests or any XC<br/>AIB-001, AIB-002, AIB-005 - C"]
  L16 -.->|"advisory output to requesting block - P"| AIF
  L16 -.->|"records each invocation - P"| L12
  L14 -.->|"suspension DR-12 - P"| L16
  AIF -.- NOAI
  LY7N -.- L06
  LY7N -.- L11
  CC1 -.- LY4
  CC2 -.- L12
  CC5 -.- L14
  class L01,L10,L02,L03,L04,L11,L07,L06,L08,L05,L09,L12,L13,L14,L15 lbb
  class L16,AIF p
  class LY7N lbb
  class CC1,NOAI,CC5 c
  class CC2 w
  class CC3 g
  class CC4 d
```

### Diagram 3: Business Process and Decision Architecture

**Purpose.** VS-01 to VS-08 with the deterministic (DET), AI-advisory, human and human-decision activities, holds and alternative outcomes.
**Viewpoint.** Business process and decision (ARC-003, OPS-002, ARC-004).

**Legend**

| Element | Meaning |
|---|---|
| Solid arrows between stages | The ARC-003 stage sequence and handoffs (W) |
| Dashed arrow | A referral, whose destination is G |
| Nodes inside a stage | Deliberately **not** sequenced, except DR-04 → hold |
| Blue nodes | DET (W) |
| Purple nodes | AI advisory (P function, D: DEC-007) |
| Cream nodes | Human |
| Dashed-border nodes | G |

The three HELD nodes have **no exit edges**.

```mermaid
flowchart LR

  classDef c fill:#e3f2e8,stroke:#2f7d4a,color:#1b1d22
  classDef w fill:#e2ebf5,stroke:#2f5f8f,color:#1b1d22
  classDef a fill:#fdf3d8,stroke:#9a7410,color:#1b1d22
  classDef g fill:#ffffff,stroke:#6b6f78,stroke-dasharray: 4 3,color:#1b1d22
  classDef d fill:#fbe3d3,stroke:#b4561f,color:#1b1d22
  classDef p fill:#ece4f6,stroke:#6b4a9a,color:#1b1d22
  classDef xc fill:#ffffff,stroke:#5a6170,color:#1b1d22
  classDef hum fill:#fff8e6,stroke:#8a6a12,color:#1b1d22
  classDef lbb fill:#f1f3f5,stroke:#495057,color:#1b1d22

  subgraph S1["VS-01 Initiate Application"]
    S1a["DET PRC-01.S02 consents recorded<br/>BR-002 W - no control"]
    S1b["DET PRC-01.S03 pre-qualification<br/>criteria G - DEC-002, DEC-003"]
    S1n["Order of consent and pre-qualification G - TOQ-012"]
  end
  subgraph S2["VS-02 Capture Information and Evidence"]
    S2a["DET PRC-02.S02, S06 completeness and format"]
    S2b["AI advisory AI-002 quality feedback<br/>never declines - D DEC-007"]
    S2c["AI advisory AI-008 guidance - D DEC-007"]
    S2d["HUMAN review of override-flagged documents H10<br/>placement contested - G C-04, N-11"]
  end
  subgraph S3["VS-03 Interpret and Validate Information"]
    S3a["AI advisory AI-001 classify and extract"]
    S3b["DET rule checks - confidence routes only AIB-004"]
    S3c["HUMAN DECISION DR-06 STK-005 critical fields"]
    S3d["DET consistency checks - tolerances G"]
    S3e["AI advisory AI-003 discrepancy explanation"]
    S3f["HUMAN DECISION DR-07 STK-005 material discrepancy"]
  end
  subgraph S4["VS-04 Verify and Assess Customer"]
    S4a["Identity verification - DET request, XC-03 result<br/>HUMAN review of non-clear results STK-005"]
    S4b["Screening - DET request, XC-04 result"]
    S4n["Order of identity verification and screening G - TOQ-012"]
    S4c["AI advisory AI-004 alert evidence<br/>only if DEC-006 permits - D"]
    S4d["HUMAN DECISION DR-03 STK-008<br/>every potential match - AIB-003 C"]
    S4e["HUMAN DECISION DR-04 STK-008 escalate"]
    S4h["HELD - unresolved escalation - BR-013, CTL-009 W<br/>release condition G - TOQ-005"]
    S4p["HELD - provider unavailable - E06, BR-034 W<br/>no check skipped"]
    S4f["DD - DET requirements, HUMAN evidence assembly,<br/>AI advisory AI-007, HUMAN DECISION DR-09 STK-005"]
    S4g["Risk - DET rating, AI advisory AI-005,<br/>HUMAN DECISION DR-05 STK-008 override"]
  end
  subgraph S5["VS-05 Resolve Exceptions and Information Gaps"]
    S5a["DET detect and classify - categories G"]
    S5b["AI advisory AI-006 triage, AI-007 summary"]
    S5c["HUMAN STK-005 information request INF-15<br/>approved template - channel G"]
    S5d["HUMAN DECISION DR-08 STK-005 resolve"]
    S5r["Return to a routing point - criteria G TOQ-001"]
  end
  subgraph S6["VS-06 Decide"]
    S6a["Ready for decision - CTL-012 PROPOSED"]
    S6b["DET eligibility, DET authority from INF-22<br/>matrix content D - DEC-005"]
    S6c["AI advisory AI-007 summary - context only"]
    S6d["HUMAN DECISION DR-01 STK-006<br/>approve, decline or refer - AIB-001 C"]
  end
  subgraph S7["VS-07 Establish and Activate Account"]
    S7a["DET execution gate PRC-11.S01 - DR-02 standing authorisation<br/>no human release step - AIB-002 C, CTL-015"]
    S7b["DET establishment requests REL-037, REL-038<br/>order G - no AI path AIB-005 C"]
    S7h["HELD - E14 establishment or activation failure W<br/>INF-12 raised, DR-08 - N-07 authority mismatch"]
  end
  subgraph S8["VS-08 Confirm and Inform"]
    S8a["DET approved template - CTL-017"]
    S8b["AI advisory AI-008 approved slots only, validated - AIB-010 C"]
    S8c["DET send and record - channel G DEP-008 - E19 on failure"]
  end
  FIN["End - account active and outcome communicated"]
  ALT1["Declined - recorded at VS-06, communicated at VS-08 - W"]
  ALT2["Referred - destination G - OQ-104"]
  ALT3["Withdrawn or lapsed before decision - REQ-034 W<br/>lapse period G TOQ-007 - E15 stage range G QR-07"]
  ALT4["Cannot proceed - pre-qualification not met E13<br/>or required consent not given E18 - W"]
  S1 -->|"stage sequence W"| S2
  S2 -->|"submission"| S3
  S3 -->|"validated - REL-010"| S4
  S4 -->|"VS-04 exit criteria met"| S6
  S6 -->|"DR-01 approve - REL-036"| S7
  S7 -->|"activation recorded - REL-040"| S8
  S8 --> FIN
  S2 -->|"exception after submission E01"| S5
  S3 -->|"exception REL-009"| S5
  S4 -->|"exception PRC-09"| S5
  S6 -->|"exception PRC-09"| S5
  S6 -->|"DR-01 decline - REL-041"| ALT1
  ALT1 --> S8
  S6 -.->|"DR-01 refer"| ALT2
  S1 -->|"not met or not given"| ALT4
  S4e --> S4h
  class S1a,S1b,S2a,S3b,S3d,S6b,S7a,S7b,S8a,S8c,S4b w
  class S2b,S2c,S3a,S3e,S4c,S5b,S6c,S8b p
  class S3c,S3f,S4d,S4e,S4f,S4g,S5d,S6d,S4a,S5c hum
  class S4h,S4p,S7h w
  class S1n,S4n,S2d,S5a,S5r,ALT2,ALT3 g
  class S6a d
  class FIN,ALT1,ALT4 w
```

### Diagram 4: Application and Component Architecture (logical building blocks)

**Purpose.** The 16 LBBs, their SOL anchors, the REL identifiers each one carries, and their interactions.
**Viewpoint.** Logical application. **These are not deployed applications or physical services** (see the NOTE node).

**Legend**
- Dashed lines are the SAD-004 interaction lists. They are **P** and undirected.
- To keep the diagram readable, the interactions with LBB-12 (audit) and LBB-16 (AI boundary) are each collapsed into a P summary node.
- AI advisory functions are listed in Diagram 2.

```mermaid
flowchart LR

  classDef c fill:#e3f2e8,stroke:#2f7d4a,color:#1b1d22
  classDef w fill:#e2ebf5,stroke:#2f5f8f,color:#1b1d22
  classDef a fill:#fdf3d8,stroke:#9a7410,color:#1b1d22
  classDef g fill:#ffffff,stroke:#6b6f78,stroke-dasharray: 4 3,color:#1b1d22
  classDef d fill:#fbe3d3,stroke:#b4561f,color:#1b1d22
  classDef p fill:#ece4f6,stroke:#6b4a9a,color:#1b1d22
  classDef xc fill:#ffffff,stroke:#5a6170,color:#1b1d22
  classDef hum fill:#fff8e6,stroke:#8a6a12,color:#1b1d22
  classDef lbb fill:#f1f3f5,stroke:#495057,color:#1b1d22

  L01["LBB-01 Applicant interaction and capture<br/>SOL-01, SOL-03, SOL-04, SOL-05<br/>ext REL-077"]
  L02["LBB-02 Document interpretation - AI advisory<br/>SOL-06"]
  L03["LBB-03 Matching and discrepancy explanation<br/>SOL-08"]
  L04["LBB-04 Rules and policy evaluation - deterministic<br/>SOL-02, SOL-07"]
  L05["LBB-05 Verification and screening coordination<br/>SOL-09<br/>ext REL-011, REL-014, REL-074, REL-075"]
  L06["LBB-06 Evidence and case assembly - human review<br/>SOL-10<br/>ext REL-078"]
  L07["LBB-07 Work and exception management<br/>SOL-11"]
  L08["LBB-08 Decision and approval management - human<br/>SOL-12<br/>ext REL-017, REL-079"]
  L09["LBB-09 Account establishment control - deterministic<br/>SOL-13<br/>ext REL-037, REL-038"]
  L10["LBB-10 Communication and information requests<br/>SOL-14"]
  L11["LBB-11 Orchestration and state<br/>SOL-15"]
  L12["LBB-12 Decision and AI contribution audit<br/>SOL-16"]
  L13["LBB-13 Operational analytics and forecasting<br/>SOL-17"]
  L14["LBB-14 AI oversight and fallback control<br/>SOL-18<br/>ext REL-076"]
  L15["LBB-15 Quality assurance<br/>SOL-19"]
  L16["LBB-16 AI execution boundary<br/>no SOL anchor - P proposal VP-14"]
  REC["Recording interactions with LBB-12 - SAD-004 P<br/>LBB-02, 03, 06, 08, 09, 13, 14, 15, 16"]
  AIX["AI functions execute through LBB-16 - SAD-004 P<br/>LBB-01, 02, 03, 06, 07, 10, 13 - plus LBB-12, LBB-14"]
  NOTE["Logical building blocks only - not applications, services,<br/>containers, agents or data stores - SAD-003 section 5, VP-03"]
  NOAI["No interaction from LBB-16 to LBB-08 decisions, LBB-09 or any XC<br/>AIB-001, AIB-002, AIB-005 - C"]
  L01 -.- L04
  L01 -.- L11
  L01 -.- L02
  L02 -.- L04
  L02 -.- L07
  L02 -.- L06
  L03 -.- L04
  L03 -.- L06
  L04 -.- L06
  L04 -.- L07
  L04 -.- L08
  L04 -.- L11
  L04 -.- L15
  L05 -.- L11
  L05 -.- L06
  L06 -.- L08
  L06 -.- L07
  L06 -.- L11
  L07 -.- L10
  L07 -.- L11
  L07 -.- L13
  L08 -.- L11
  L09 -.- L11
  L10 -.- L11
  L11 -.- L13
  L11 -.- L14
  L13 -.- L14
  L12 -.- REC
  L16 -.- AIX
  L16 -.- NOAI
  class L01,L02,L03,L04,L05,L06,L07,L08,L09,L10,L11,L12,L13,L14,L15 lbb
  class L16,REC,AIX p
  class NOAI c
  class NOTE g
```

### Diagram 5: Information and Data Flow Architecture

**Purpose.** INF-01 to INF-22, with DF-01 to DF-23, DF-X01 to DF-X11, DF-U01 to DF-U13 and LOCAL-TV-01 to TV-40 cited on the edges.
**Viewpoint.** Logical information (SAD-008, built on OPS-002 and ARC-005).

**Legend**

| Edge | Meaning |
|---|---|
| Solid arrow | An evidenced flow (W): an OPS-002 step input or output, or a handoff |
| Solid line | An ARC-005 dependency. **Information direction G.** |
| Dashed arrow | A candidate (G), P, or D path |
| Dashed line | Link to the unresolved-flow register node |

INF nodes are W concepts. Process, sink and LBB attributions are P. No payload, field, store or owner is shown.

```mermaid
flowchart LR

  classDef c fill:#e3f2e8,stroke:#2f7d4a,color:#1b1d22
  classDef w fill:#e2ebf5,stroke:#2f5f8f,color:#1b1d22
  classDef a fill:#fdf3d8,stroke:#9a7410,color:#1b1d22
  classDef g fill:#ffffff,stroke:#6b6f78,stroke-dasharray: 4 3,color:#1b1d22
  classDef d fill:#fbe3d3,stroke:#b4561f,color:#1b1d22
  classDef p fill:#ece4f6,stroke:#6b4a9a,color:#1b1d22
  classDef xc fill:#ffffff,stroke:#5a6170,color:#1b1d22
  classDef hum fill:#fff8e6,stroke:#8a6a12,color:#1b1d22
  classDef lbb fill:#f1f3f5,stroke:#495057,color:#1b1d22

  APP(["Applicant STK-003 - content untrusted AIB-008"])
  subgraph INT["Solution boundary - internal information concepts INF - ARC-005 W - owners G EG-11"]
    I01["INF-01 Application"]
    I02["INF-02 Customer Profile Information"]
    I03["INF-03 Consent and Disclosure Record"]
    I04["INF-04 Submitted Document"]
    I05["INF-05 Extracted Document Data"]
    I06["INF-06 Validation Result"]
    I07["INF-07 Identity Verification Result"]
    I08["INF-08 Due Diligence File"]
    I09["INF-09 Screening Result and Alert"]
    I10["INF-10 Alert Disposition Record"]
    I11["INF-11 Customer Risk Rating"]
    I12["INF-12 Exception Work Item"]
    I13["INF-13 Onboarding Decision Record"]
    I14["INF-14 Account Activation Record"]
    I15["INF-15 Customer Information Request"]
    I16["INF-16 AI Contribution Record"]
    I17["INF-17 Onboarding Policy Rule Set"]
    I18["INF-18 Operational Performance Measure"]
    I19["INF-19 Application Status"]
    I20["INF-20 Quality Assurance Finding"]
    I21["INF-21 AI Performance Assessment"]
    I22["INF-22 Approval Matrix - content D DEC-005"]
    EV["BC-02.04 evidence management - LBB-06 P"]
    P05["PRC-05 identity verification step - LBB-05 P"]
    P07["PRC-07 screening step - LBB-05 P"]
    P11["PRC-11 establishment step - LBB-09 P"]
    PM["BC-10.05 provider management - LBB-05 P"]
    AIS["AI_ASSISTED steps - 12 in OPS-002"]
    RULES["Rule-evaluation steps - LBB-04 P"]
    RGOV["PRC-15 rule governance - DR-10"]
    AUD["BC-10.02 decision audit records - LBB-12 P"]
    COM["PRC-12 customer communication"]
    MGT["PRC-14 management reporting"]
    FB["PRC-13.S05 manual fallback"]
    P18["PRC-18 audit review STK-006"]
  end
  subgraph EXT["Enterprise capabilities - not verified"]
    X01["XC-01 Core banking"]
    X02["XC-02 CRM / customer master"]
    X03["XC-03 Identity verification"]
    X04["XC-04 Screening"]
    X05["XC-05 Financial-crime investigation"]
    X06["XC-06 MRM / AI governance"]
    X07["XC-07 Data protection and privacy"]
    X08["XC-08 Identity and access management"]
    X09["XC-09 Records retention"]
  end
  GREG["Candidate or unresolved - not established<br/>DF-U02 AI output content has no INF - G<br/>DF-U04 non-screening fraud route - G TOQ-005<br/>DF-U05 XC-05 return - G<br/>DF-U06 consent withdrawal propagation - G TOQ-011<br/>DF-U07 audit-record retention to XC-09 - G<br/>DF-U10 methodology version recording - G N-16<br/>DF-U11 disposal of withdrawn or lapsed data - G TOQ-007<br/>DF-U13 escalation disclosure to applicant - G"]
  APP -->|"DF-01 PRC-01.S01 - TV-02"| I01
  I01 -->|"DF-02 PRC-01.S02 - TV-01"| I03
  I03 -->|"DF-02 REL-004"| EV
  I03 -->|"DF-02 PRC-06.S02 input"| I08
  APP -->|"DF-03 PRC-02.S01 - TV-03, TV-05"| I02
  I02 -->|"DF-03 REL-008 - TV-09"| I06
  I02 -->|"DF-03 PRC-05.S01 input"| P05
  I02 -->|"DF-03 PRC-07.S01 input"| P07
  I02 -->|"DF-03 PRC-11.S02 input"| P11
  APP -->|"DF-04 PRC-02.S04 - TV-04"| I04
  I04 -->|"DF-04 REL-006 - TV-06"| I05
  I04 -->|"DF-04 PRC-06.S02 input"| I08
  I05 -->|"DF-05 REL-007 - TV-07, TV-08"| I06
  I06 -->|"DF-06 REL-010 trigger - TV-10, TV-11"| P05
  I06 -->|"DF-06 REL-009"| I12
  P05 -->|"DF-X01a REL-011 INF-02 request input W"| X03
  P05 -.->|"DF-X01b INF-06 candidate input - transmission G"| X03
  X03 -->|"DF-X01c INF-07 result W"| I07
  P07 -->|"DF-X02 REL-014 INF-02 request input W"| X04
  X04 -->|"DF-X02 INF-09 result W"| I09
  I07 -->|"DF-07 REL-012 - TV-12 to TV-14"| I08
  I08 -->|"DF-08 REL-019 - TV-15 to TV-17"| I11
  I08 -->|"DF-08 REL-064"| AUD
  I08 -->|"DF-08 PRC-10.S04 input"| I13
  I09 -->|"DF-09 REL-015 - TV-18, TV-19"| I10
  I10 -->|"DF-10 REL-018"| I11
  I10 -->|"DF-10 REL-065, REL-066"| AUD
  I10 -->|"DF-10 PRC-10.S04 input"| I13
  I10 -->|"DF-X03 REL-017 one-way W - TV-20"| X05
  I11 -->|"DF-11 REL-020 - loop end G DEC-010"| I08
  I11 -->|"DF-11 REL-025 - TV-21 to TV-23"| I13
  I11 -->|"DF-11 REL-067"| AUD
  I12 -->|"DF-12 REL-068 - TV-24 to TV-26, TV-28"| AUD
  I15 -->|"DF-13 PRC-09.S05 - TV-27 - channel G"| APP
  APP -->|"DF-13 REL-032 response"| I02
  I22 -->|"DF-22 REL-035 - TV-29 to TV-31"| I13
  I22 -->|"DF-22 REL-069"| AUD
  I13 -->|"DF-14 REL-036 approve - TV-32"| P11
  I13 -->|"DF-14 REL-041 decline"| COM
  I13 -->|"DF-14 REL-070"| AUD
  P11 -->|"DF-X04 REL-037 request W - content G LOCAL-Q-01"| X01
  P11 -->|"DF-X05 REL-038 INF-02 W"| X02
  X01 -.->|"result semantics G"| I14
  X02 -.->|"result semantics G"| I14
  I14 -->|"DF-15 REL-040 - TV-33"| COM
  I14 -->|"DF-15 REL-071"| AUD
  I19 -->|"DF-16 REL-043 - TV-34"| COM
  I19 -->|"DF-16 enquiries - channel G"| APP
  I19 -->|"DF-16 REL-044, DF-17 TV-35"| I18
  I18 -->|"DF-17 REL-045, REL-046 - TV-36"| MGT
  RGOV -->|"DF-18 PRC-15.S04 - TV-37"| I17
  I17 -.->|"DF-18 use at rule steps - P"| RULES
  I20 -->|"DF-19 REL-073 - TV-39"| RGOV
  AIS -->|"DF-20 AIB-007 C - step output listed only at PRC-03.S01"| I16
  I16 -->|"DF-20 mastered in BC-10.02"| AUD
  I16 -->|"DF-21 PRC-16.S02 - TV-38"| I21
  I21 -->|"DF-21 REL-072"| AUD
  I21 -->|"DF-21 fallback instruction - no ARC-005 REL"| FB
  AUD -->|"DF-23 PRC-18.S02 - TV-40 - CTL-028 PROPOSED"| P18
  I21 ---|"DF-X06 REL-076 dependency - direction G"| X06
  I03 ---|"DF-X07 REL-077 dependency - direction G"| X07
  EV ---|"DF-X08 REL-078 dependency - no INF named G"| X09
  I22 ---|"DF-X09 REL-079 dependency - direction G"| X08
  PM ---|"DF-X10 REL-074 - system exchange not evidenced"| X03
  PM ---|"DF-X11 REL-075 - system exchange not evidenced"| X04
  I05 -.->|"DF-U01 update of customer records - G RSK-001"| I02
  COM -.->|"DF-U03 message to applicant - no INF, channel G"| APP
  I05 -.->|"DF-U08 DR-06 path - D TDEC-008"| AUD
  I06 -.->|"DF-U08 DR-07 path - D TDEC-008"| AUD
  I17 -.->|"DF-U08 DR-10 path - D TDEC-008"| AUD
  I07 -.->|"DF-U09 review outcome - G CTL-005"| AUD
  X08 -.->|"DF-U12 validation exchange - P only"| I22
  EV -.- GREG
  X05 -.- GREG
  AUD -.- GREG
  class I01,I02,I03,I04,I05,I06,I07,I08,I09,I10,I11,I12,I13,I14,I15,I16,I17,I18,I19,I20,I21,I22 w
  class EV,P05,P07,P11,PM,RULES lbb
  class AIS,RGOV,AUD,COM,MGT,FB,P18 lbb
  class X01,X02,X03,X04,X05,X06,X07,X08,X09 xc
  class APP hum
  class GREG g
```

### Diagram 6: Enterprise Integration Architecture

**Purpose.** XC-01 to XC-09, and all 11 REL IDs across groups G01 to G10.
**Viewpoint.** Integration (SAD-005 and SAD-006).

**Legend.** Each relationship type is drawn differently:

| Relationship type | How it is drawn |
|---|---|
| Modelled dependency (W) | Solid line, no direction |
| Evidenced exchange (W, from OPS-002) | Solid arrow |
| Candidate (G or P) | Dashed arrow |
| Unresolved | Dashed line to a gap node |

**A dependency is never an interface.** No return arrow from XC-05 is drawn. REL-011 and REL-014 are not ordered. REL-037 and REL-038 are not ordered.

```mermaid
flowchart LR

  classDef c fill:#e3f2e8,stroke:#2f7d4a,color:#1b1d22
  classDef w fill:#e2ebf5,stroke:#2f5f8f,color:#1b1d22
  classDef a fill:#fdf3d8,stroke:#9a7410,color:#1b1d22
  classDef g fill:#ffffff,stroke:#6b6f78,stroke-dasharray: 4 3,color:#1b1d22
  classDef d fill:#fbe3d3,stroke:#b4561f,color:#1b1d22
  classDef p fill:#ece4f6,stroke:#6b4a9a,color:#1b1d22
  classDef xc fill:#ffffff,stroke:#5a6170,color:#1b1d22
  classDef hum fill:#fff8e6,stroke:#8a6a12,color:#1b1d22
  classDef lbb fill:#f1f3f5,stroke:#495057,color:#1b1d22

  subgraph SOLB["Onboarding solution boundary - logical"]
    L01["LBB-01 Applicant interaction and capture"]
    L05["LBB-05 Verification and screening coordination<br/>includes BC-10.05 provider management"]
    L06["LBB-06 Evidence and case assembly"]
    L08["LBB-08 Decision and approval management"]
    L09["LBB-09 Account establishment control"]
    L14["LBB-14 AI oversight and fallback"]
  end
  subgraph ENT["Enterprise capability boundary - ARC-002 modelled capabilities"]
    X01["XC-01 Core banking<br/>not replaced - C CON-002<br/>system and interface A/G - ASM-003, DEP-003"]
    X02["XC-02 CRM / customer master<br/>not replaced - C CON-002<br/>system and interface A/G - ASM-004, DEP-003"]
    X03["XC-03 Identity verification<br/>provider not replaced - C CON-005<br/>system and interface A/G - ASM-005, DEP-004"]
    X04["XC-04 Screening<br/>no confirmed non-replacement constraint<br/>system and interface A/G - ASM-006"]
    X05["XC-05 Financial-crime investigation<br/>outside scope - C SCP-OUT-011<br/>system and interface A/G"]
    X06["XC-06 MRM / AI governance<br/>no confirmed existence - G OQ-006"]
    X07["XC-07 Data protection and privacy<br/>existence and interface G"]
    X08["XC-08 Identity and access management<br/>existence and interface G"]
    X09["XC-09 Records retention<br/>existence and interface G"]
  end
  H14["STK-014 human provider service management<br/>PRC-19.S01 to S03 - W - not an interface"]
  L05 ---|"REL-011 G01 - W dependency"| X03
  L05 ---|"REL-074 G10 - W dependency, system exchange not evidenced"| X03
  L05 ---|"REL-014 G02 - W dependency"| X04
  L05 ---|"REL-075 G10 - W dependency, system exchange not evidenced"| X04
  L08 ---|"REL-017 G03 - W dependency"| X05
  L09 ---|"REL-037 G04 - W dependency"| X01
  L09 ---|"REL-038 G05 - W dependency"| X02
  L14 ---|"REL-076 G06 - W dependency"| X06
  L01 ---|"REL-077 G07 - W dependency only"| X07
  L06 ---|"REL-078 G08 - W dependency"| X09
  L08 ---|"REL-079 G09 - W one-way dependency"| X08
  L05 -->|"INF-02 request input - W PRC-05.S01"| X03
  X03 -->|"INF-07 result - W PRC-05.S02"| L05
  L05 -.->|"INF-06 candidate input - transmission G"| X03
  L05 -->|"INF-02 request input - W PRC-07.S01"| X04
  X04 -->|"INF-09 result incl. potential matches - W PRC-07.S02"| L05
  L08 -->|"INF-10 escalation handoff, one-way - W"| X05
  L09 -->|"establishment request - W, content G"| X01
  L09 -->|"INF-02 - W"| X02
  X08 -.->|"validation exchange - P only"| L08
  H14 -.- X03
  H14 -.- X04
  G05["REL-017 return, resolution evidence, release authority - G TOQ-005"]
  G37["REL-037 and REL-038 result semantics, relative order, concurrency,<br/>partial completion and recovery - G - IRK-01"]
  G76["REL-076 INF-21 direction and content - G<br/>what XC-06 does with a report - G"]
  G77["REL-077 INF-03 direction, trigger, semantics, control, audit, failure - G<br/>AIB-008 is not consent - QR-11, IRK-02"]
  G78["REL-078 no INF named - G - INF-04, INF-08 P candidates<br/>periods G OQ-011 - LBB-12 audit retention has no relationship G"]
  G79["REL-079 INF-22 direction - G - DEC-005 D"]
  GFB["Provider fallback - PRC-19.S02 W - mechanism, coverage<br/>and operating conditions G - service levels G DEP-004"]
  GORD["Order of REL-011 and REL-014 - G TOQ-012, IRK-06"]
  X05 -.- G05
  X01 -.- G37
  X02 -.- G37
  X06 -.- G76
  X07 -.- G77
  X09 -.- G78
  X08 -.- G79
  H14 -.- GFB
  L05 -.- GORD
  class L01,L05,L06,L08,L09,L14 lbb
  class X01,X02,X03,X04,X05,X06,X07,X08,X09 xc
  class H14 hum
  class G05,G37,G76,G77,G78,G79,GORD g
  class GFB w
```

**Provider fallback, exact wording.** "The process provides for maintaining and invoking provider fallback arrangements (PRC-19.S02, W). The specific fallback mechanism, provider coverage and operating conditions remain G."

### Diagram 7: Security and Governance Architecture

**Purpose.** AIB-001 to AIB-010, their logical enforcement points, the DR-01 to DR-13 decision rights, all 33 CTLs by status, audit recording and gaps, privacy, and the unresolved governance decisions.
**Viewpoint.** Security and governance.

**Legend**
- Dashed arrows: AIB → enforcement point. The constraint is C, but the mechanism is **P** and **not implemented**.
- Solid arrows: modelled recording (W or C).
- Dashed lines: annotations.
- **No control is shown as implemented.** PROPOSED controls are purple.

```mermaid
flowchart LR

  classDef c fill:#e3f2e8,stroke:#2f7d4a,color:#1b1d22
  classDef w fill:#e2ebf5,stroke:#2f5f8f,color:#1b1d22
  classDef a fill:#fdf3d8,stroke:#9a7410,color:#1b1d22
  classDef g fill:#ffffff,stroke:#6b6f78,stroke-dasharray: 4 3,color:#1b1d22
  classDef d fill:#fbe3d3,stroke:#b4561f,color:#1b1d22
  classDef p fill:#ece4f6,stroke:#6b4a9a,color:#1b1d22
  classDef xc fill:#ffffff,stroke:#5a6170,color:#1b1d22
  classDef hum fill:#fff8e6,stroke:#8a6a12,color:#1b1d22
  classDef lbb fill:#f1f3f5,stroke:#495057,color:#1b1d22

  subgraph AIBS["Binding AI and automation boundaries - C - BIZ-008, HRD-001"]
    B01["AIB-001 AI never makes a final decision"]
    B02["AIB-002 activation only via deterministic, authorised workflow"]
    B03["AIB-003 human disposition and escalation"]
    B04["AIB-004 confidence routes work only"]
    B05["AIB-005 least privilege, no SoR write"]
    B06["AIB-006 rules and policy prevail"]
    B07["AIB-007 every AI contribution recorded"]
    B08["AIB-008 customer content is untrusted data"]
    B09["AIB-009 manual fallback, controls never skipped"]
    B10["AIB-010 approved templates, validated slots"]
  end
  subgraph EPS["Logical enforcement points - mechanism P - SAD-003 section 15 - not implemented"]
    E01["LBB-01 input entry"]
    E04["LBB-04 rule precedence point"]
    E06["LBB-06 alert review workspace"]
    E07["LBB-07 routing"]
    E08["LBB-08 decision capture and authority"]
    E09["LBB-11 release gate and LBB-09 requests"]
    E10["LBB-10 pre-send validation"]
    E12["LBB-12 recording"]
    E14["LBB-14 suspension and fallback"]
    E16["LBB-16 AI execution boundary - P VP-14"]
  end
  subgraph DRS["Human decision rights - ARC-004 proposed authorities W - owners D DEC-101"]
    DRO["Operational - DR-01 STK-006, DR-02 STK-002 standing authorisation,<br/>DR-03, DR-04, DR-05 STK-008,<br/>DR-06, DR-07, DR-08, DR-09 STK-005"]
    DRG["Governance - DR-10 STK-007, DR-11 STK-002,<br/>DR-12 STK-010, DR-13 STK-002"]
  end
  subgraph CTLS["Controls - OPS-007 control requirements - none implemented"]
    CT1["ESTABLISHED_REQUIREMENT - W<br/>CTL-002 to 005, CTL-007 to 011, CTL-013 to 021, CTL-024, CTL-025"]
    CT2["BASELINE_MITIGATION - W with caveat TASM-007<br/>CTL-001, 006, 022, 023, 026, 027, 030, 031, 032, 033"]
    CT3["PROPOSED - not adopted<br/>CTL-012, CTL-028, CTL-029"]
  end
  subgraph AUDS["Audit and recording"]
    AU1["Modelled recording paths REL-064 to REL-072 - W<br/>DR-01, 02, 03, 04, 05, 08, 09, 12, 13"]
    AU2["AI contribution records INF-16 - REL-053 to REL-063<br/>obligation C"]
    AU3["No modelled path - DR-06, DR-07, DR-10, DR-11 - D TDEC-008<br/>recording GAP - CTL-001, 004, 005, 006, 012, 018, 020, 021,<br/>025, 027, 029, 030, 031, 032, 033"]
    AU4["Retrieval for assurance - CTL-028 PROPOSED - PRC-18"]
  end
  subgraph PRIV["Privacy and data protection"]
    PV1["Consent recorded internally PRC-01.S02 - W<br/>no control and no audit path - G QR-11, N-16"]
    PV2["CON-009 follow bank policy - C - policy content G"]
    PV3["Residency DEC-011 - D - retention OQ-011 - G"]
    PV4["XC-07 dependency REL-077 - semantics G"]
  end
  OD["Unresolved governance decisions - D or G<br/>DEC-005 approval matrix, DEC-006 AI in alert review,<br/>DEC-007 AI risk appetite, DEC-011 residency, DEC-102 scope,<br/>DEC-103 rule ownership, DEC-104 AI oversight split,<br/>TDEC-008 audit paths, OQ-002 and OQ-017 obligations<br/>no regulatory compliance claimed"]
  B01 -.->|"P"| E08
  B02 -.->|"P"| E09
  B03 -.->|"P"| E06
  B03 -.->|"P"| E08
  B04 -.->|"P"| E07
  B04 -.->|"P"| E04
  B05 -.->|"P"| E16
  B06 -.->|"P"| E04
  B07 -.->|"P"| E16
  B07 -.->|"P"| E12
  B08 -.->|"P"| E01
  B08 -.->|"P"| E16
  B09 -.->|"P"| E14
  B10 -.->|"P"| E10
  DRO -->|"recorded - W, subset"| AU1
  DRG -->|"DR-12, DR-13 recorded - W"| AU1
  B07 -->|"C"| AU2
  AU3 -.- AU1
  AU4 -.- AU1
  E12 -.- AU2
  PV1 -.- PV4
  OD -.- DRS
  OD -.- CTLS
  OD -.- PRIV
  class B01,B02,B03,B04,B05,B06,B07,B08,B09,B10 c
  class E01,E04,E06,E07,E08,E09,E10,E12,E14 lbb
  class E16 p
  class DRO,DRG w
  class CT1,CT2 w
  class CT3 p
  class AU1 w
  class AU2 c
  class AU3 g
  class AU4 p
  class PV1 g
  class PV2 c
  class PV3 d
  class PV4 g
  class OD d
```

### Diagram 8: Operational Resilience Architecture

**Purpose.** IF-01 to IF-12, with established behaviour, proposed handling and unresolved recovery. Related SAD-003 FS scenarios are included.
**Viewpoint.** Operational resilience.

**Legend**

| Element | Meaning |
|---|---|
| Solid arrow | The scenario leads to behaviour the baseline establishes (C or W) |
| Dashed arrow | The scenario has no baseline behaviour (G) |
| Dashed line | A P or G qualification |
| Green / blue nodes | C / W |
| Purple nodes | P |
| Dashed-border nodes | G |

No retry, rollback, compensation, recovery time or SLA appears anywhere (see the NFR node).

```mermaid
flowchart TB

  classDef c fill:#e3f2e8,stroke:#2f7d4a,color:#1b1d22
  classDef w fill:#e2ebf5,stroke:#2f5f8f,color:#1b1d22
  classDef a fill:#fdf3d8,stroke:#9a7410,color:#1b1d22
  classDef g fill:#ffffff,stroke:#6b6f78,stroke-dasharray: 4 3,color:#1b1d22
  classDef d fill:#fbe3d3,stroke:#b4561f,color:#1b1d22
  classDef p fill:#ece4f6,stroke:#6b4a9a,color:#1b1d22
  classDef xc fill:#ffffff,stroke:#5a6170,color:#1b1d22
  classDef hum fill:#fff8e6,stroke:#8a6a12,color:#1b1d22
  classDef lbb fill:#f1f3f5,stroke:#495057,color:#1b1d22

  subgraph IFS["Integration failure scenarios - SAD-005 section 10"]
    F01["IF-01 IDV or screening provider unavailable"]
    F02["IF-02 Failed, inconclusive or referred verification"]
    F03["IF-03 Screening potential match"]
    F04["IF-04 Unresolved financial-crime escalation"]
    F05["IF-05 Core banking or CRM unavailable"]
    F06["IF-06 Partial establishment"]
    F07["IF-07 Privacy or consent integration failure"]
    F08["IF-08 Retention service unavailable"]
    F09["IF-09 IAM or authority validation unavailable"]
    F10["IF-10 AI governance reporting unavailable"]
    F11["IF-11 Audit recording failure for an exchange outcome"]
    F12["IF-12 Provider service degradation"]
  end
  R01["Affected applications held - no check skipped - never approved without the check<br/>E06, BR-034 W - CTL-006 BASELINE_MITIGATION from open RSK-010"]
  R01F["Provider fallback - PRC-19.S02 W<br/>mechanism, coverage and operating conditions G<br/>in-flight handling G TOQ-003"]
  R02["Human review STK-005 - BR-009, CTL-005, E05 - W"]
  R02G["Permitted conclusions G TOQ-006 - destination G OQ-104<br/>audit path GAP CTL-005"]
  R03["Human disposition DR-03 - held at VS-04 until all dispositioned<br/>AIB-003 C - BR-012, CTL-008, E07 W"]
  R04["Held at verification stage - BR-013, CTL-009 W<br/>no exit shown"]
  R04G["Release condition and outcome return G - TOQ-005"]
  R05["No active account outside the workflow - AIB-002 C, CTL-015<br/>E14 held at VS-07, INF-12 raised, DR-08 - W - IQ-09 flagged, N-07"]
  R06G["Ordering, partial completion, reconciliation and recovery G<br/>no transaction, rollback, compensation or idempotency - IRK-01"]
  R07G["No baseline behaviour - G QR-11"]
  R07P["Do not proceed past consent if it cannot be recorded<br/>P - needs a decision"]
  R08G["No baseline behaviour - G OQ-011"]
  R09["No AI substitute for any decision - AIB-001 C<br/>authority from approved matrix - CTL-014 W"]
  R09P["Decision waits - P - delegation G EG-16"]
  R10["AI fallback independent of reporting - AIB-009 C"]
  R10P["Reporting deferred - P - XC-06 existence G"]
  R11["AI contributions recorded AIB-007 C - decision rights recorded REQ-036 W<br/>gap detection CTL-033 BASELINE_MITIGATION, recording GAP"]
  R11P["Step does not complete without its record - P<br/>not a baseline rule - needs a decision"]
  R12["Detection CTL-030 BASELINE_MITIGATION - STK-014 review PRC-19 W<br/>provider fallback per PRC-19.S02 W"]
  R12G["Service levels G DEP-004"]
  NFR["Not defined anywhere - retries, timeouts, compensation, rollback,<br/>RTO, RPO, availability, SLA - G OQ-008, OQ-009, TDEC-002"]
  subgraph FSS["Related non-integration scenarios - SAD-003 section 12"]
    FS04["FS-04 AI unavailable - manual fallback, controls kept<br/>AIB-009 C, CTL-025, DR-12 W"]
    FS05["FS-05 and FS-06 AI output invalid or conflicts with a rule<br/>human verification, rule prevails - AIB-004, AIB-006 C"]
    FS07["FS-07 rule evaluation failure - held P - G"]
    FS09["FS-09 workflow interruption - resume from last state P - state model G"]
    FS10["FS-10 incomplete information - exception and request W - lapse G"]
  end
  F01 --> R01
  R01 -.- R01F
  F02 --> R02
  R02 -.- R02G
  F03 --> R03
  F04 --> R04
  R04 -.- R04G
  F05 --> R05
  F06 --> R05
  F06 -.-> R06G
  F07 -.-> R07G
  R07G -.- R07P
  F08 -.-> R08G
  F09 --> R09
  R09 -.- R09P
  F10 --> R10
  R10 -.- R10P
  F11 --> R11
  R11 -.- R11P
  F12 --> R12
  R12 -.- R12G
  class F01,F02,F03,F04,F05,F06,F07,F08,F09,F10,F11,F12 lbb
  class R01,R02,R04,R12,R01F w
  class R03,R05,R09,R10,R11 c
  class R02G,R04G,R06G,R07G,R08G,R12G,NFR g
  class R07P,R09P,R10P,R11P p
  class FS04,FS05 c
  class FS07,FS09 p
  class FS10 w
```

---

## 4. Diagram-to-Source Traceability Matrix

| Diagram | Viewpoint | Primary sources | Identifiers covered | Basis for the edges |
|---|---|---|---|---|
| D1 | Enterprise context | SAD-002 §1, §6, §7; SAD-003 §4, §6; ARC-002 XC; BIZ-003 STK | LY-1 to LY-9; XC-01 to XC-09; all 11 REL; AIB range; key DEC | Actor edges P (SAD-003 §4); REL lines W (ARC-005) |
| D2 | Logical layers | SAD-003 §6, §8.2, §15; SAD-004 layers | LBB-01 to 16; SOL-01 to 19; LY-1 to 9; AI-001 to 009 | All P (SAD-004 grouping); AIB C |
| D3 | Process and decision | ARC-003 VS and exit criteria; OPS-002 PRC-01 to 13; OPS-003 E01, E06, E13, E14, E15, E18, E19; ARC-004 DR; SAD-003 §7.1 | VS-01 to 08; DR-01 to 09; AI-001 to 008; E-codes; TOQ-001, 005, 007, 012; OQ-104 | Stage sequence and handoffs W (ARC-003, REL-009, 010, 036, 040, 041) |
| D4 | Logical application | SAD-004 interactions and SOL; SAD-003 §5 | LBB-01 to 16; SOL-01 to 19; REL by LBB | All interactions P (SAD-004) |
| D5 | Information | SAD-008 §4 to §6; OPS-002; ARC-005 | INF-01 to 22; DF-01 to 23; DF-X01 to X11; DF-U01 to U13; TV-01 to 40 | Evidenced flows W; dependencies W (no direction); candidates G, P or D |
| D6 | Integration | SAD-005 §3, §5, §8, §10; SAD-006 | XC-01 to 09; REL ×11; G01 to G10; IRK-01, 02, 06 | Dependencies W; exchanges W (PRC-05, 07, 11; PRC-07.S05); candidates G or P |
| D7 | Security and governance | BIZ-008; OPS-007 (status and recording for all 33 CTL); ARC-004; SAD-003 §11, §15; SAD-002 §7 | AIB-001 to 010; CTL-001 to 033; DR-01 to 13; REL-053 to 063, REL-064 to 072 | Enforcement P; recording W or C |
| D8 | Resilience | SAD-005 §10; SAD-006; SAD-003 §12; OPS-003 | IF-01 to 12; FS-04, 05, 06, 07, 09, 10 | Established W or C; proposed P; unknown G |

---

## 5. Cross-Diagram Consistency Assessment

| Check | Result | Notes |
|---|---|---|
| LBB identifiers and responsibilities | Consistent | D2 and D4 carry all 16. D1 cites LBBs by layer, and D5 to D7 cite them by name. LBB-16 is P in every diagram. |
| SOL-01 to SOL-19 traceability | Consistent | One LBB per SOL, matching SAD-004. LBB-16 has no SOL. |
| INF-01 to INF-22 | Consistent with SAD-008 | D5 follows OPS-002 evidence. D4 uses the SAD-004 interactions, which **differ** from OPS-002 (Q-04 to Q-06, Q-09 carried forward; not reconciled). |
| XC-01 to XC-09 | Consistent | The same constraint and system/interface split in D1, D5 and D6 (SAD-005 TC-03) |
| 11 REL IDs, 10 groups | Consistent | D1, D5 and D6 all carry every REL. Groups G01 to G10 are in D6. Other REL IDs (REL-004 to 073) appear only as internal flows in D5 and D7. |
| VS-01 to VS-08 | Consistent | D3 is the authority. D7 and D8 reference holds at VS-04 and VS-07. |
| AIB and CTL | Consistent | AIB is C everywhere. CTL statuses come straight from OPS-007. Nothing is shown as implemented. |
| Task 4.5 producer/consumer evidence | Consistent in D5 | D2 and D4 use the SAD-004 attributions instead, which are P and differ (CF register). |
| AI advisory vs deterministic | Consistent | No edge from an AI node to LBB-08 decisions, LBB-09, INF-13, PRC-11 or any XC. The automated scan found none. D3 shows AI nodes only as advisory. |
| Failure handling vs architecture | Consistent | The IF holds in D8 match the D3 HELD nodes. Provider fallback wording is exact in D6 and D8. E14 (IF-05) is shown as W with the IQ-09 flag. |
| Edge semantics | Consistent | Dependencies (`---`) are never drawn with an arrowhead. Evidenced flows (`-->`) are only used where OPS-002 or ARC-003 supports them. |
| **Differences from earlier Task 4 diagrams** (deliberate) | Reported | SAD-003 §13.1 and SAD-005 §11.1 draw dependencies as directed solid arrows (defined in their legends). This pack uses undirected lines, so dependency direction cannot be mistaken for data flow. SAD-005 §11.4 draws a labelled LBB-12 to XC-09 edge "no modelled relationship". This pack, like SAD-008, draws no edge. |

---

## 6. Carry-Forward Issue Register

**From the Task 4.6 brief and Task 4.5 (SAD-008).** None of these is resolved here.

| ID | Issue | Owner or route |
|---|---|---|
| LOCAL-Q-01 | The OPS-002 handoff PRC-11.S02 → XC-01 names INF-14, but INF-14 is produced at S03 and S04. The request content is G. SAD-005 §11.1 and §11.3b also label the REL-037 request with INF-14. | PCR or Task 03 correction (CLAUDE.md §8) |
| LOCAL-Q-03 | AIB-007 and BR-028 require every AI contribution to be recorded, but OPS-002 lists INF-16 as an output only at PRC-03.S01 | PCR |
| LOCAL-Q-04 | SAD-004 says LBB-03 consumes INF-07. OPS-002 PRC-04 does not support this. | SAD-004 correction |
| LOCAL-Q-05 | SAD-004 LBB-08 lacks INF-10 (DR-04) and INF-11 (DR-05) as created | SAD-004 correction |
| LOCAL-Q-06 | INF-03 consumers differ between SAD-003 §9, SAD-004 and OPS-002 | SAD-003 and SAD-004 correction |
| LOCAL-Q-09 | SAD-004 LBB-13 and LBB-15 consumption is not in OPS-002 | SAD-004 correction |
| LOCAL-Q-13 | PRC-01 step numbering vs TOQ-012. Drawn unordered in D3. | TOQ-012 owner |
| LOCAL-Q-14 | PRC-07.S02 names STK-019, but the ARC-002 owner of XC-04 is STK-008 | Task 03 correction |

**New in Task 4.6 (document-local CF-nn labels)**

| ID | Issue | Evidence | Treatment |
|---|---|---|---|
| CF-01 | **SAD-008 LOCAL-Q-12 is wrong.** SAD-002 line 72 states: "Solid edges are ARC-005 `DEPENDS_ON_EXTERNAL` relationships, shown in dependency direction." | SAD-002 §1 | SAD-008 needs a correction. Not changed here: saving this file does not authorise editing SAD-008. |
| CF-02 | SAD-003 §4 routes enterprise interaction through "LBB-12 or LBB-14 (retention and AI governance)". This ties LBB-12 to retention, against IQ-06. The commit-time corrections fixed only §10. | SAD-003 §4, corrections table | Not drawn |
| CF-03 | SAD-003 §7.1 lists XC-07 (REL-077) at VS-01 and XC-08 (REL-079) at VS-06 as External interactions. This exceeds SAD-005 F-07 and IQ-03. | SAD-003 §7.1 | D3 does not show them |
| CF-04 | SAD-002 §6 says REL-078 runs "via SOL-10 and SOL-16". SOL-16 (LBB-12) conflicts with IQ-06. | SAD-002 §6 | Not drawn |
| CF-05 | SAD-002 §7 cites CTL-028 retrieval without its PROPOSED status (the same issue as SAD-005 IQ-08) | SAD-002 §7 | D7 shows CTL-028 as PROPOSED |
| CF-06 | SAD-003 §7.1 places AI-008 guidance at VS-01. OPS-002 has AI-008 only at PRC-02.S03 (VS-02) and PRC-12.S03 (VS-08). | SAD-003 vs OPS-002 | D3 follows OPS-002 |
| CF-07 | SAD-004 interaction lists are not symmetric. 12 pairs are listed by only one side: 01–02, 02–07, 06–07, 02–12, 03–12, 05–06, 06–11, 07–13, 11–14, 12–14, 13–14, 13–16. | SAD-004 | D4 draws the union as P |
| CF-08 | SAD-003 §13.1 Diagram 1 draws directed solid arrows to XC-06, XC-07, XC-08 and XC-09 with the legend "baseline relationships". They could be read as information flow. It predates SAD-005 TC-01. | SAD-003 §13.1 | D1 and D6 use undirected lines |
| CF-09 | SAD-003 Diagrams 13.2 to 13.8 were not reviewed in this pass | Limitation | Task 4.7 to compare them against D2 to D8 |
| CF-10 | SAD-008 and this file (SAD-009) are untracked. Their authorisations (2026-11-27) are not recorded in GOV-001, and README §2 and CLAUDE.md §11 do not list them. | `git status`; GOV-001 | Needs a human decision (CLAUDE.md §8) |
| CF-11 | D5 is dense (48 nodes, 75 edges) and may be hard to read once rendered | Structural count | Consider splitting it at Task 4.7 |

**Carried from Tasks 4.1 to 4.5.** All remain open.

| Category | Items |
|---|---|
| Decisions (D) | DEC-005, DEC-006, DEC-007, DEC-008, DEC-010, DEC-011, DEC-012, DEC-101 to DEC-104, TDEC-002, TDEC-008, AD-1 to AD-13 (SAD-007) |
| Gaps (G) | OQ-002, OQ-006, OQ-007, OQ-011, OQ-016, OQ-017, OQ-104; TOQ-001, 003, 004, 005, 006, 007, 008, 010, 011, 012; Q-02, Q-03; EG-1 to EG-16 (notably EG-13 state model, EG-15, EG-16) |
| Findings and flags | IQ-01 (REL-016 vs REL-017); IQ-09 (E14 "held at VS-07" W, flagged); IQ-11 (XC existence labels); N-07 (E14 authority mismatch); QR-07 (E15 stage range); QR-11 (consent: no control or failure behaviour); VP-14 (LBB-16) |
| Risks | IRK-01 to IRK-06 |
| Dependencies | DEP-001, DEP-003, DEP-004, DEP-005, DEP-008 |
| Other | The course roadmap's Task 4 sub-step definitions are not governed |

---

## 7. Validation Findings

**Renderer and parser.** None available.

- `mmdc` was not on PATH.
- No Mermaid package was found in the global npm modules or in a filesystem search to depth 6.
- Nothing was installed.
- **No diagram was rendered or parsed by Mermaid.**

**What was done instead.** A Python structural check over all eight sources, run from a temporary script in the session scratchpad, outside the repository. The Mermaid sources in this file were inserted from that same validated script, so they match the checked text.

**Structural checks**

| Check | Result |
|---|---|
| Every edge endpoint and `class` target is a defined node or subgraph | Pass (8/8) |
| No node defined twice, and no node given two classes | Pass |
| `subgraph` / `end` balance; quote balance; no semicolons; every class used is defined | Pass |
| Size (nodes and subgraphs / edges) | D1 31/21 · D2 33/9 · D3 51/16 · D4 20/30 · D5 48/75 · D6 26/31 · D7 40/24 · D8 40/21 |

**Identifier coverage checks**

| Diagram | Coverage |
|---|---|
| D2, D4 | LBB-01 to 16 and SOL-01 to 19 complete |
| D5 | INF-01 to 22, DF-01 to 23, DF-X01 to X11, DF-U01 to U13 and TV-01 to 40 complete |
| D1, D5, D6 | XC-01 to 09 and all 11 REL complete. G01 to G10 complete in D6. |
| D3 | VS-01 to 08 complete |
| D7 | AIB-001 to 010, DR-01 to 13, and CTL-001 to 033 (33/33) complete |
| D8 | IF-01 to 12 complete |

**Fixed during validation.** D5 initially left REL-011 and REL-014 out of the DF-X01 and DF-X02 labels. They were added, and the check re-run cleanly.

**Scans for forbidden or misleading edges.** None found.

| Pattern searched for | Result |
|---|---|
| An AI node (AIS, AIF, LBB-16) linked to LBB-08, LBB-09, INF-13, PRC-11 or any XC | None |
| An edge out of XC-05 | None |
| An LBB-12 ↔ XC-09 edge | None |
| A solid information arrow to or from XC-06 to XC-09 | None |
| An identity verification ↔ screening edge | None (the only hit was a class statement) |
| A core banking ↔ CRM edge | None |
| INF-14 on an XC-01 edge | None |

**Not checked**
- Mermaid grammar beyond these structural rules.
- Keyword collisions specific to a Mermaid version.
- Support for edges to and from subgraphs, which D1, D3 and D7 use and which needs Mermaid 9 or later.
- The rendering of `classDef` stroke-dasharray.
- Layout and readability.

**Things to watch when rendering**
- D5's density (CF-11).
- In D3, subgraph-to-subgraph edges and nodes inside a stage with no edges may lay out unevenly.

---

## 8. Handover to Task 4.7: Architecture Review

| Item | Content |
|---|---|
| Roadmap wording | Only the title "Task 4.7: Architecture Review" is implied. Its definition must come from the roadmap or the reviewer. |
| Review inputs | D1 to D8 in this document (source only, not rendered); §4 traceability; §5 consistency; §6 register; SAD-001 to SAD-007 (DRAFT); SAD-008 (untracked DRAFT) |
| Suggested review questions | (1) Should the CF-01 to CF-08 corrections be applied to SAD-002, SAD-003, SAD-004 and SAD-008, and under which authorisation? (2) Should LBB-16 be adopted (VP-14)? (3) Should the P behaviours for IF-07, IF-09, IF-10, IF-11 and FS-07, FS-09 be adopted? (4) TOQ-012, TOQ-005, OQ-104 and DEC-005: these four drive the decision-flow design. (5) TDEC-008 and CTL-005 audit paths. (6) Consent control (QR-11). (7) Recovery from partial establishment (IRK-01, DEC-012). |
| Do first | Render D1 to D8 with an approved tool, and compare against SAD-003 Diagrams 13.2 to 13.8 (CF-09) |
| Not established | Any physical, technology, interface, data store, schema, ownership, retention, residency or NFR detail |
| Approval | Nothing here is approved. Human review is required before any of it changes a governed baseline. |

---

## Governance Statement

| Item | Position |
|---|---|
| Status | Task 4.6 architecture diagram pack: a learning artefact for review. DRAFT. |
| Authority for the analysis | AUTH-029 (Task 04 learning activities), subject to repository governance. AUTH-030 does not cover this file. |
| Authority to save this file | Explicit written instruction of the project reviewer, 2026-11-27: "I authorize saving this output to the repository". **Not yet recorded in GOV-001** as an HRD or AUTH entry. |
| Formal approval | Not obtained. Saving this file does not accept, validate or approve its content (README §3). No Task 4 artefact (SAD-001 to SAD-009) is claimed as accepted or approved. |
| Repository changes | This file only (`docs/solution/SAD-009-architecture-diagram-pack.md`, new). SAD-008 is untouched (SHA-256 unchanged). README, CLAUDE.md, GOV-001, GOV-002 and every other artifact are unchanged. Nothing was staged, committed or pushed. |
| Files outside the repository | Temporary working files in the session scratchpad only (the validation script and the template used to assemble this file). They are not outputs. |
| Tools installed | None |
| Rendering | Not performed. The validation was structural only. |
| Technology, vendor, protocol, database or hosting selection | None |
| Open decisions and gaps | Kept visible (§6) |
| Next activity | Task 4.7: Architecture Review, subject to human direction |

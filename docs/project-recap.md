# Project Recap: From the First Prompt to Task 08.6

A plain-language summary of what was done, in order, and why. Written for readers who were not in the conversation.

## The short version

We started with a problem statement and used AI prompts to build a structured picture of the solution. First came epics and a backlog. Then came a proposed Google Cloud stack and architecture diagrams. Then we adopted a disciplined method: one controlled task at a time, each with a prompt, a validation step and a human approval gate. Task 01 turned the prose documents into structured, traceable business artifacts. Task 02 used those to define what the business must be able to do. Task 03 Part 1 described how the work is actually carried out: the processes, who does each step, and what happens when something goes wrong. Task 04 then moved from the business to the solution, one activity at a time: the architecture requirements (SOL-001), how the solution fits into the enterprise (SOL-002), the logical solution blueprint (SOL-003), the integrations (SOL-004) and the data flows (SOL-005). A review after Task 04.5 recorded the first decisions on these drafts, and Task 04.6 drew the architecture as a consistent diagram pack (SOL-006). The team then moved into Phase 2: Task 05 set out the rules, analytics and AI decision framework (SOL-007), and Task 06 turned everything into 124 structured specifications and a UISpec contract for 15 screens (SPEC-001). Task 04.7, Architecture Review, was skipped by decision, so Tasks 05 and 06 rest on unreviewed drafts. Phase 3 then turned to the engineering harness, the controls around how AI works in the repository. Task 07 mapped the repository (REPO-001), and Task 08.1 assessed the Claude Code environment and planned a harness without building one. Task 08.2 (HD-01) created the first governance register, GOV-001, which now records the human decisions and authorisations. The team approved the design of a Repository Assurance Assistant (RAA), a read-only helper made of text-only skills, and then decided its open design questions one at a time: no active-scope manifest (HD-05) and no new rules files (HD-06). The hook and script location question (HD-07) has a prompt ready. Nothing in Phase 3 authorises building the RAA. Each task prompt is adapted from a course learning guide in docs/learning. Everything is still a draft that people need to review.

## 1. The journey so far

```mermaid
flowchart TB
    A["Problem statement<br/>bulk activation is slow and error prone"] --> B["Epics and backlog<br/>six epics, user stories P0 to P2"]
    B --> C["Proposed Google Cloud stack<br/>and architecture diagrams"]
    C --> D["Method adopted<br/>one task at a time with approval gates"]
    D --> E["Task 01 run<br/>BIZ-001 to BIZ-008"]
    E --> F["Human review<br/>decisions and authorisation"]
    F --> G["Task 02 run<br/>ARC-001 to ARC-007"]
    G --> I["Human review<br/>decisions and authorisation"]
    I --> J["Task 03 Part 1 run<br/>OPS-002, OPS-003, OPS-009"]
    J --> K["Task 04.1 run<br/>SOL-001 requirements assessment"]
    K --> L["Task 04.2 run<br/>SOL-002 enterprise view"]
    L --> M["Task 04.3 run<br/>SOL-003 solution blueprint"]
    M --> N["Task 04.4 run<br/>SOL-004 integration architecture"]
    N --> O["Task 04.5 run<br/>SOL-005 data flows"]
    O --> R["Human review<br/>Task 04.5 decisions"]
    R --> S["Task 04.6 run<br/>SOL-006 diagram pack"]
    S -.->|"Task 04.7 skipped"| T5["Task 05 run<br/>SOL-007 rules, analytics and AI"]
    T5 --> T6["Task 06 run<br/>SPEC-001 specifications and UISpec"]
    T6 --> T7["Task 07 run<br/>REPO-001 repository maps"]
    T7 --> T81["Task 08.1 run<br/>harness baseline assessment"]
    T81 --> T82["Task 08.2 HD-01 run<br/>GOV-001 created"]
    T82 --> T83["Task 08.3 preparation<br/>RAA design decisions recorded"]
    T83 --> T84["Task 08.4 HD-05<br/>manifest deferred"]
    T84 --> T85["Task 08.5 HD-06<br/>root CLAUDE.md only"]
    T85 --> H["Next: Task 08.6 HD-07<br/>hook and script location"]
    J -.-> H2["Later: Task 03 Part 2<br/>waits for its learning guide"]
```

## 2. What each step was for

- Problem statement and epics: agree what hurts and break the work into six parts (prepare batch, map data, validate and simulate, activate, remediate, review).
- Tech stack and diagrams: show how the solution could be built on Google Cloud, so architects and sponsors can react to something concrete. It is a proposal, not a decision (DEC-022).
- CLAUDE.md and README: keep AI tools and people consistent about the rules of the repository.
- Task prompts: control the AI. Each prompt names the inputs, the files to produce, the checks to run, and says stop and wait for approval.
- Task 01: turn loose documents into structured records with IDs, so every claim can be traced and every assumption is visible.
- Task 02: define the business capabilities, who owns them, and how work flows through them, still without choosing technology.
- Task 03 Part 1: describe the operation step by step, so people can check it against how they really work, and make every exception and every human decision visible before rules and requirements are written.
- Task 04.1, architecture requirements: list what the solution architecture must satisfy and, just as important, what is still unknown about the systems it must work with.
- Task 04.2, enterprise view: show how the solution fits among the payroll provider's and client's systems, without naming products, and keep the big structural choices open.
- Task 04.3, solution blueprint: organise the solution into logical building blocks and show how they work together, still without choosing technology.
- Task 04.4, integration architecture: describe each connection to an outside system, what triggers it, what it carries and how it fails, without naming any protocol or product.
- Task 04.5, data flows: trace where each piece of information comes from, where it goes, how it is checked or changed, and what protects it.
- Task 04.5 review: decide the small things we own (document fixes and one recorded decision) and keep the business decisions open with named owners.
- Task 04.6, architecture diagrams: pull the Task 04 work into one consistent pack of eight logical diagrams.
- Task 05, rules, analytics and AI decision framework: list every business rule, measure and AI use, and say who decides what, so nothing is left to the AI by accident.
- Task 06, structured specifications and UISpec contract: write the solution down as structured, checkable specifications, and define every screen the user will see as a contract built from them.
- Task 07, repository architecture and maps: take stock of what the repository holds and how its documents link, before any tooling is added.
- Task 08.1, engineering harness baseline: find out what controls the AI actually works under (permissions, modes, hooks, plugins), and plan a harness without building it.
- Task 08.2 HD-01, governance reconciliation: give human decisions and authorisations one home, GOV-001, so approvals are recorded instead of scattered.
- Task 08.3 preparation, RAA design decisions: fix the boundaries of the Repository Assurance Assistant before anyone builds it.
- Tasks 08.4 to 08.6, HD-05 to HD-07: answer the RAA's open design questions one at a time, each as a read-only assessment followed by a recorded human decision.
- UISpec overview page: a one-page picture of how the specifications become the screen contract, with links into SPEC-001, so people can understand it without reading 900 lines.

## 3. How each task led to the next

```mermaid
flowchart LR
    subgraph IN["Existing documents (baseline)"]
        P1["Problem statement"]
        P2["Blueprint and canvas"]
        P3["Backlog and epics"]
    end
    subgraph T1["Task 01: the business why"]
        B1["Problem and value<br/>BIZ-001, BIZ-002"]
        B2["Stakeholders and KPIs<br/>BIZ-003, BIZ-004"]
        B3["Assumptions and risks<br/>BIZ-005"]
        B4["Journey<br/>BIZ-006"]
        B5["AI rules and scope<br/>BIZ-007, BIZ-008"]
    end
    G1{{"Human review<br/>approve working baseline"}}
    subgraph T2["Task 02: the business what and who"]
        A1["Capability map<br/>38 capabilities"]
        A2["Value stream<br/>six stages"]
        A3["Traceability and ownership"]
        A4["Dependencies and blueprint"]
        A5["Proposed changes<br/>13 items"]
    end
    G2{{"Human review<br/>approve working baseline"}}
    subgraph T3["Task 03 Part 1: the business how"]
        O1["Register<br/>OPS-009"]
        O2["Processes<br/>OPS-002, 6 processes"]
        O3["Exceptions and human review<br/>OPS-003, 23 pathways"]
    end
    subgraph T4["Task 04: the solution architecture"]
        S1["Requirements assessment<br/>SOL-001"]
        S2["Enterprise view<br/>SOL-002"]
        S3["Solution blueprint<br/>SOL-003"]
        S4["Integration architecture<br/>SOL-004"]
        S5["Data flows<br/>SOL-005"]
        S6["Architecture diagrams<br/>SOL-006"]
    end
    subgraph P2["Phase 2: decisions and specifications"]
        D5["Rules, analytics and AI framework<br/>SOL-007"]
        D6["Specifications and UISpec<br/>SPEC-001, 124 specs, 15 screens"]
    end
    subgraph P3["Phase 3: engineering harness and governance"]
        R7["Repository maps<br/>REPO-001"]
        H81["Harness baseline<br/>Task 08.1 assessment"]
        GV["Decision and baseline log<br/>GOV-001"]
    end
    IN --> T1 --> G1 --> T2 --> G2 --> T3 --> T4 --> P2 --> P3
```

## 4. How the pieces connect (traceability)

This is the main benefit of the structure: anything can be followed back to the problem it solves.

```mermaid
flowchart LR
    BN["Bottleneck<br/>BN-01 to BN-05"] --> BO["Objective<br/>BO"]
    BO --> KPI["KPI<br/>measure of success"]
    CAP["Capability<br/>CAP"] -->|supports| BO
    CAP --> EP["Epic and story<br/>EPIC, PA"]
    STK["Role<br/>STK"] -->|owns| CAP
    AIB["AI boundary rule<br/>AIB"] -.->|constrains| CAP
    PRC["Process and step<br/>PRC"] -->|delivers| CAP
    EXC["Exception<br/>EXC"] -->|interrupts| PRC
```

## 5. The control loop used for every task

```mermaid
flowchart LR
    S1["Write prompt"] --> S2["Claude Code runs it<br/>creates files"]
    S2 --> S3["Validate<br/>checks and traceability"]
    S3 --> S4["Human review<br/>decisions"]
    S4 -->|approve| S5["Authorise next task"]
    S4 -->|changes needed| S1
```

## 6. What each task produced

Task 01 (documents in docs/business and validation):

- BIZ-001 to BIZ-008: problem, business case, stakeholders, objectives and KPIs, assumptions and risks, journey, AI assessment, scope.
- 13 stakeholders, 8 objectives, 22 KPIs, 12 AI boundary rules, 23 open decisions and 12 open questions.

Task 02 (documents in docs/architecture and validation):

- ARC-001 to ARC-007: capability map, value stream, traceability matrix, ownership, dependencies, business architecture blueprint, proposed changes.
- 38 capabilities, a six-stage value stream, 21 dependencies, and 13 proposed changes to the baseline.

Task 03 Part 1 (documents in docs/operations and validation):

- OPS-009 register, OPS-002 process model and OPS-003 exception and human-review pathways, plus a process overview diagram at docs/diagrams/ops-002-process-overview.mmd.
- 6 processes, one per value-stream stage, with every step marked as rule-based, AI-supported, human review, or a decision reserved for an authorized person.
- 23 exceptions (17 taken from existing documents, 6 proposed, including a suspected fraud indicator and a stakeholder dispute), each linked to its capability; 10 new open questions and 3 new proposed changes.
- A capability operations view: for each of the 38 capabilities, a plain description of how it works in practice, with its steps, roles, decisions, exceptions and rules. Every Level 2 and Level 3 capability has steps of its own.
- Approval authority (DEC-007) and the blocking policy (DEC-006) are left open; the processes show options instead of choosing.

Task 04.1 to 04.5 (documents in docs/solution):

- SOL-001, architecture requirements assessment: what the architecture must support, the systems the solution must integrate with (I-1 to I-9), 17 information gaps (G-01 to G-17) and three new architecture decisions (AD-01 to AD-03). Its main finding is that the business side is well defined, but no existing system, interface, performance target or data residency rule is known yet.
- SOL-002, enterprise architecture view: the six architecture views (business, application, data, technology, integration, security and governance), 11 solution responsibilities (AR-01 to AR-11), 11 modelled external systems (XC-P01 to XC-P11), 16 information concepts, 12 security and governance principles, a relationship matrix and registers of constraints, decisions and gaps.
- The three structural decisions stay open: whether the solution extends the existing activation wizard or runs alongside it (AD-01), which system holds the batch working state and the activated profiles (AD-02), and whether any part of the proposed stack is adopted (AD-03).
- SOL-003, solution architecture blueprint (version 0.2): 16 logical building blocks (LBB-01 to LBB-16) in 10 logical layers, realising AR-01 to AR-11. Rules, optional AI advice and human decisions sit in separate blocks; AI is reached only through a mediation block that masks inputs and records suggestions, so it can never validate, approve or activate. It also lists 14 failure scenarios (FS-01 to FS-14) and 12 variation points for decisions still open.
- SOL-004, integration architecture (version 0.2): each of the twelve connections (I-1 to I-9, IX-01 to IX-03) with its trigger, information, controls and failure handling. For example, the dry run is conditional, each record is committed once with an unknown outcome held for a person, uploaded data is untrusted, and there is no default approval. No interface or product is named.
- SOL-005, data flows (version 0.2): 27 logical data flows and 6 unconfirmed candidate routes across the 16 information concepts, with 32 validation and transformation steps and six data-flow diagrams. Sensitive employee data enters only through the file upload and leaves only toward the statutory engines, the payroll system and, if one exists, a verification provider. No historical payroll data moves anywhere.
- The three structural decisions stay open: whether the solution extends the existing activation wizard or runs alongside it (AD-01), which system holds the batch working state and the activated profiles (AD-02), and whether any part of the proposed stack is adopted (AD-03).
- Every statement carries an evidence label: C confirmed, W working baseline, A assumption, G gap, D decision needed. From Task 04.4 on, P also marks a proposal made inside an analysis.

Task 04.5 review (recorded in BIZ-005, SOL-003, SOL-004 and SOL-005):

- SOL-003 to SOL-005 accepted as working drafts, not approved.
- DEC-022 decided: the technology stack is a proposal, not a constraint (PCR-006 accepted).
- The orchestration block (LBB-06), not the intake block, produces batch status (IC-08).
- Client pay codes also arrive through the file upload (I-4).
- Working assumption, not a decision: the payroll management system stays the system of record for activated profiles, and the solution holds batch working state only until commit (AD-02 stays open).
- Kept open, with owners: jurisdiction (DEC-001), approval authority (DEC-007), recording and retention (DEC-008), the statutory engine and dry run (DEC-015, DEC-016), and the security and data protection owners.
- The SOL-005 diagrams were rendered here and draw without errors.

Task 04.6 (docs/solution):

- SOL-006, architecture diagrams (version 0.1): the Task 04 architecture as eight logical diagrams in fifteen Mermaid views. It confirms the main rules hold in every view: one write path to the payroll system, AI reached only through its mediation block, validity decided only by rules and the statutory engines, and every reserved human decision through the approval block. Unresolved items are drawn as unresolved. It raises 6 diagram findings (DGF-01 to DGF-06), the most important being a layer interaction in SOL-003 that its catalogue does not support (DGF-01). Its diagrams have not been rendered.

Task 05 and Task 06 (docs/solution and the new docs/specifications folder):

- SOL-007, rules, analytics and AI decision framework (version 0.1, accepted as a working draft): 9 business rules, 8 constraints, 16 decision points, 22 KPIs and 9 AI uses, of which 4 are kept and 5 rejected. No rule content, threshold, approval authority or metric baseline is confirmed; they stay open, mainly under DEC-005 to DEC-008, DEC-014 and DEC-015.
- SPEC-001, structured specifications and UISpec contract (version 0.2): 124 specifications across eight types (27 rules, 16 decisions, 6 workflows, 16 components, 12 integrations, 16 information concepts, 9 AI capabilities, 22 KPIs) and a technology-neutral UISpec of 15 screens. Version 0.2 adds a composition matrix (every screen against all eight types), a full envelope and payload example for the field mapping review screen, a JSON Schema proposal and ten validation examples. It calls itself a contract skeleton: most rule content, decision authority, state models, field lists and KPI baselines are still open.
- The specification format itself (YAML with a JSON Schema) is still a proposal awaiting a decision (SP-D-01).

UISpec overview page (docs/specifications/uispec-contract-overview.html, also published as a private claude.ai page):

- Part 1 mirrors the "Eight Specifications to UISpec Contract" diagram, with an illustrative field mapping review screen.
- Part 2 mirrors the "UISpec Envelope and Schema" diagram using SPEC-001's own examples. Its YAML was parsed and validated here with the full jsonschema library: the example passes and all ten invalid cases are rejected, confirming SPEC-001's result.
- Three schema review points for the SPEC-001 authors: unknown type names are accepted, a screen with an advisory AI use can omit its AI block, and scope and change_history are mandatory in section 5.1 but not enforced.

Task 07 (docs/repository):

- REPO-001, repository architecture and maps (version 0.1, accepted as the working baseline for Task 08.1): 78 tracked files of documents and diagrams, with no code, tests, CI, validators or Claude Code configuration. It raises 12 findings (R07-F-01 to R07-F-12) and 6 review questions. The most important are that no authorisation register existed, that checks cannot be re-run from the repository (R07-F-04), and whether validators and schemas should ever be committed (question 3).

Task 08.1 (docs/harness):

- The engineering harness baseline assessment (version 0.1, submitted for review): 31 findings (E81-F-01 to E81-F-31) and 12 decision requests (E81-DR-01 to E81-DR-12). The repository has no project-level harness. The cloud environment carries user-level controls: a Stop hook that asks for commit and push, a SessionStart hook, permission and Auto-mode settings, and three synced plugins whose connectors fail.
- It was first run on a local Windows machine, then re-run in a cloud session. The re-run replaced the file at the same path; the local version stays in Git history at commit 4d8a136.

Task 08.2 to 08.5 (docs/governance):

- GOV-001, decision and baseline log (DRAFT): the repository's first governance register. It holds two record types, HRD (a human decision) and AUTH (an authorisation), with HRD-001 to HRD-013 and AUTH-001 to AUTH-004 so far. Records name the decider as "the repository owner, as reviewer", never a person.
- HD-01 (Task 08.2) created it and recorded the Task 08.1 authorisation, the least-privilege policy H-01 (HRD-002) and the operating-mode policy H-03 (HRD-003) as design decisions with verification pending, and earlier decisions already in the documents, such as DEC-022 and the Task 04.5 review (HRD-005 to HRD-009).
- Task 08.3 preparation recorded the six RAA design decisions, RAA-D1 to RAA-D6 (HRD-010): an engineering-time helper inside the Claude Code session, built from text-only SKILL.md procedures, writing session-only reports, with no authority over PCRs and no change to CLAUDE.md. HRD-011 reverses the earlier HD-01 position that the RAA was not adopted.
- Task 08.4 (HD-05) assessed the proposed active-scope manifest. The reviewer chose Option C: defer it, because a file that describes scope does not enforce it, and GOV-001 stays the single authority for scope (HRD-012).
- Task 08.5 (HD-06) compared ways to organise RAA rules. The reviewer chose Option C: the root CLAUDE.md only, unchanged, with RAA constraints inside the skills and citing GOV-001 (HRD-013).
- The Task 08.4 and 08.5 reports were session-only, as RAA-D5 requires; GOV-001 records their conclusions.
- Task 08.6 (HD-07), where any hooks and supporting scripts would live and whether they are needed, has a prompt but has not been run.

## 6a. What the operation looks like

The six processes in a simple line. Corrected records go back to validation on their own, and the two approval gates wait on DEC-007.

```mermaid
flowchart LR
    P1["PRC-01<br/>Prepare batch"] --> P2["PRC-02<br/>Map and resolve"] --> P3["PRC-03<br/>Validate and simulate"]
    P3 -->|"eligible"| G1{{"Approval<br/>DEC-007"}} --> P4["PRC-04<br/>Activate"]
    P3 -->|"findings"| P5["PRC-05<br/>Remediate"]
    P4 -->|"failures"| P5
    P5 -->|"corrected only"| P3
    P4 --> P6["PRC-06<br/>Review outcomes"]
```

## 6b. Learning guides, prompts and outputs

Each task follows the same pattern: a course learning guide in docs/learning supplies a sample prompt, we adapt it to payroll activation in docs/prompts, Claude Code runs it, and the output is reviewed.

| Task | Learning guide | Prompt | Output | State |
| :-- | :-- | :-- | :-- | :-- |
| Task 01 | Task_01 guide | task-01-business-foundation-prompt.md | docs/business | Done, draft |
| Task 02 | Task_01 guide, section 47 | task-02-business-architecture-prompt.md | docs/architecture | Done, draft |
| Task 03 Part 1 | Task_3 operational model guide | task-03-operational-blueprint-prompt.md | docs/operations | Done, draft, rerun with capability view |
| Task 04.1 | Task4 part 4 guide, Prompt 4.1 | No separate prompt file | docs/solution/SOL-001 | Done, draft |
| Task 04.2 | Task4 part 5 guide | task-04-2-enterprise-architecture-view-prompt.md | docs/solution/SOL-002 | Done, draft |
| Task 04.3 | Task_4 part 6 guide, section 10 | task-04-3-solution-architecture-blueprint-prompt.md | docs/solution/SOL-003 | Done, draft version 0.2 |
| Task 04.4 | Task4 part 4 guide, activity 4.4 definition | task-04-4-integration-architecture-prompt.md | docs/solution/SOL-004 | Done, draft version 0.2 |
| Task 04.5 | Task_4 part 8 data flows guide, Part II | task-04-5-data-flows-prompt.md | docs/solution/SOL-005 | Done, draft version 0.2, reviewed |
| Task 04.6 | Task_4_9 architecture diagrams guide, Part IV | task-04-6-architecture-diagrams-prompt.md | docs/solution/SOL-006 | Done, draft, not reviewed |
| Task 04.7 | Task4 part 4 guide, activity 4.7 | Not written | None | Skipped by decision |
| Task 05 | Task 5 learning guide, not in the repository | task-05-rules-analytics-ai-decision-framework-prompt.md | docs/solution/SOL-007 | Done, draft, accepted for progression |
| Task 06 | Task 6 learning guide, not in the repository | task-06-structured-specifications-uispec-contract-prompt.md | docs/specifications/SPEC-001 | Done, draft version 0.2 |
| Task 07 | Task_7 repository architecture guide | task-07-repository-architecture-maps-prompt.md | docs/repository/REPO-001 | Done, draft, accepted for progression |
| Task 08.1 | Task_8_1 authorization guide | task-08-1-engineering-harness-baseline-prompt.md | docs/harness | Done, draft, cloud re-run, not reviewed |
| Task 08.2 HD-01 | Task_8_2 HD-01 governance guide | task-08-2-hd-01-governance-reconciliation-prompt.md | docs/governance/GOV-001 | Done, HRD-001 to HRD-009, AUTH-001 |
| Task 08.3 preparation | Task_8_3 RAA governance guide | task-08-3-raa-governance-recording-prompt.md | GOV-001 | Done, HRD-010, HRD-011, AUTH-002 |
| Task 08.4 HD-05 | Task_8_4 active-scope manifest guide | task-08-4-hd-05-active-scope-manifest-assessment-prompt.md | Session report, GOV-001 | Done, deferred, HRD-012, AUTH-003 |
| Task 08.5 HD-06 | Task_8_5 rules mechanism guide | task-08-5-hd-06-rules-mechanism-assessment-prompt.md | Session report, GOV-001 | Done, Option C, HRD-013, AUTH-004 |
| Task 08.6 HD-07 | Task_8_6 hook location guide | task-08-6-hd-07-harness-script-hook-location-assessment-prompt.md | Session report | Prompt ready, not run |
| Task 03 Part 2 | Not yet available | Not written | docs/operations | Waiting |

From Task 08.2 on, the learning guides come from a banking project and cite its record numbers (for example HRD-027 to HRD-031). Each prompt maps them to this repository's own records instead of copying them.

## 7. Terms and IDs

- BN: a bottleneck from the problem statement.
- BP: a business problem. BO: a business objective. KPI: a measure of success.
- STK: a stakeholder role. CAP: a business capability.
- AI and AIB: an AI opportunity and the binding rules that limit it.
- RSK, ASM, DEC, OQ: a risk, an assumption, an open decision, an open question.
- PCR: a proposed change to a baseline document, left for people to accept or reject.
- BIZ, ARC and OPS: the file series for Task 01, Task 02 and Task 03.
- PRC and EXC: a process and an exception. Steps (S1, S2) and decisions (D1, D2) are numbered inside each process.
- Q and A: an open question and an assumption raised in Task 03, kept in OPS-009.
- SOL: the file series for Task 04.
- AR, XC-P, IC, I and IX, SG, AD, G: in SOL-001 and SOL-002, a solution responsibility, a modelled external system, an information concept, an integration relationship, a security and governance principle, an architecture decision, and an information gap. These are local to those documents, not repository IDs.
- LBB, LL, FS, VP: in SOL-003, a logical building block, a logical layer, a failure scenario and a variation point.
- DF, DF-C, TV: in SOL-005, a data flow, a candidate route that is not yet established, and a validation or transformation step.
- SAF, IAF, DFF and SPC, IPC, DPC: findings and proposed changes raised in SOL-003, SOL-004 and SOL-005. All of these are local to their documents, not repository IDs.
- C, W, A, G, D, P: evidence labels meaning confirmed, working baseline, assumption, gap, decision needed, and a proposal made inside an analysis.
- DGF and DGC: findings and proposed changes raised in SOL-006.
- T5 references: local to SOL-007, such as T5-DP decision points and T5-AI uses.
- SP- and UI- references: local to SPEC-001, such as SP-RULE-04 (a rule specification), UI-SCR-03 (a screen) and UI-ACT-04 (an action). SPEC-001 is the file series for Task 06.
- R07-F: a finding in REPO-001. E81-F and E81-DR: a finding and a decision request in the Task 08.1 assessment. Both are local to their documents.
- GOV, HRD and AUTH: the governance file series, a human decision record and an authorisation record, all in GOV-001. These are the first repository-level record types for decisions.
- H-01 and H-03: the learning guide's least-privilege and operating-mode policies, accepted here as HRD-002 and HRD-003.
- RAA and RAA-D1 to RAA-D6: the Repository Assurance Assistant and its six design decisions.
- HD-NN: the learning guides' labels for harness design questions, such as HD-05 (manifest), HD-06 (rules) and HD-07 (hook location). They are labels for questions, not records; the answers are HRD records.
- Plan mode, Default mode, Auto mode: Claude Code operating modes. Under H-03, inspection uses Plan mode, governed writes use Default mode with permission prompts, and Auto mode is not used for governed work.
- DRAFT: nothing here is approved yet.

## 8. Where we are now

- Done as drafts: Task 01, Task 02, Task 03 Part 1, Task 04.1 to 04.6 (SOL-001 to SOL-006), Task 05 (SOL-007), Task 06 (SPEC-001 version 0.2), Task 07 (REPO-001) and Task 08.1 (harness assessment). SOL-003 to SOL-005 were reviewed after Task 04.5.
- Recorded in GOV-001: HD-01, the RAA design decisions, HD-05 and HD-06 (HRD-001 to HRD-013, AUTH-001 to AUTH-004).
- Skipped: Task 04.7, Architecture Review. SOL-001, SOL-002 and SOL-006 have never been reviewed, and Tasks 05 and 06 were built on them.
- Decided so far: DEC-022 (the stack is a proposal), the document fixes from the Task 04.5 review, H-01 and H-03 as design decisions, RAA-D1 to RAA-D6, HD-05 (manifest deferred) and HD-06 (root CLAUDE.md only).
- Not authorised: building the RAA (Task 08.3 implementation), any .claude/ file, rules, skills, hooks or settings change, and Task 09 onward.
- Still open, business and solution: jurisdiction (DEC-001), KPI baselines (DEC-005), the blocking policy (DEC-006), approval authority (DEC-007), recording and retention (DEC-008), mapping approach (DEC-014), the statutory engine and dry run (DEC-015, DEC-016), the specification format (SP-D-01), the business sponsor, the security and data protection owners, AD-01 to AD-03, and the 17 information gaps.
- Still open, harness: HD-07 (hook and script location); whether code may enter the repository (REPO-001 question 3, E81-DR-06); the permission values and their effect (E81-DR-08); the user-level Stop hook that asks for commit and push (E81-DR-05); a repository-wide prefix registry (Task 06 handover item 1); and the unknown effect of the managed zscaler-ai-protect hooks seen on the local machine.
- Known gaps: Task 03 Part 2 (state model, rules, requirements) has not been written; the Task 5 and Task 6 learning guides are not in the repository; the SOL-006 diagrams have not been rendered; the three SPEC-001 schema review points are unresolved; the Task 08.1 assessment has not been reviewed; H-01 and H-03 are not yet enforced or verified; GOV-001 was checked with a structural check, not a YAML parser, on the local machine.
- Small follow-ups: mark PCR-006 as applied in ARC-007; update the outdated source note on DEC-022 in BIZ-005; resolve the presentation-walkthrough.md difference between main and this branch.
- Next, in order:
  1. Run Task 08.6 (HD-07) and record the reviewer's decision in GOV-001.
  2. Review the Task 08.1 assessment and decide the open harness requests, starting with E81-DR-06 and E81-DR-08.
  3. Review SPEC-001 and decide the three schema review points and the format decision SP-D-01.
  4. Decide whether to run Task 04.7 now, to review SOL-006 and the earlier drafts that Tasks 05 and 06 depend on.
  5. Add the Task 5 and Task 6 learning guides to docs/learning, and render the SOL-006 diagrams.
  6. Write Task 03 Part 2 once its guide arrives.

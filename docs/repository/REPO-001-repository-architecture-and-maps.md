# Task 07, Repository Architecture and Repository Maps: Reconnaissance Report

## Document control

- Artifact: REPO-001
- Task: Task 07 (Repository Architecture and Repository Maps)
- Version: 0.1
- Status: DRAFT. Working reconnaissance baseline. Accepted for progression; not formally approved.
- Approval record: None.
- Date: 2026-12-04
- Prompt: docs/prompts/task-07-repository-architecture-maps-prompt.md
- Note: The analysis was produced read-only and returned in the session. This file records it at the reviewer's request. The reviewer accepted it as the working reconnaissance baseline for Task 08.1. All Task 06 open items, including SP-D-01 to SP-D-03, stay open, and no proposed target structure in section 13 is adopted.

Evidence codes: C confirmed, W working baseline, A assumption, G information gap, D decision requiring approval, P local proposed interpretation. Finding IDs R07-F-NN are local to REPO-001. They are not repository identifiers.

## 1. Executive summary

The repository is what CLAUDE.md says it is: 78 tracked files of documentation and diagrams, with no source code, tests, CI, schemas as files, validators or Claude Code configuration. It is structured as a traceable chain from the problem statement through BIZ, ARC, OPS and SOL to SPEC-001. Every artifact is DRAFT. No approval record exists anywhere, and the only recorded human decision found is DEC-022 (stack is a proposal). The three structural risks for Task 07 are these: identifiers have no single registry and some prefixes are used with more than one meaning; the specification catalogue and the UISpec schema live inside a Markdown file; and no validation tooling can be reproduced from the repository.

## 2. Repository identity and inspection scope

| Item | Observation | Class |
| :-- | :-- | :-- |
| Root | C:/Lahiru/AI/git/guided-payroll-activation (git rev-parse) | C |
| Branch | claude/magical-mayer-itgbof, tracking origin, reported as ahead 20 | C |
| Working tree | Clean at inspection. `git status --ignored` showed nothing | C |
| Identity | README.md and CLAUDE.md both describe Guided Payroll Activation product discovery documentation | C |
| Instruction conflict | CLAUDE.md says to push to the assigned branch. The Task 07 prompt forbids Git writes. The prompt was followed | C |
| Scope | All 78 files listed. Document-control blocks read for BIZ, ARC, OPS, SOL, SPEC and validation. SPEC-001 read in sections 1 to 4, 6, 7.1 (extract), 10.3.1, 11 and 12 to 16. ID-convention sections read for docs/business/README.md, ARC-006 section 13, SOL-001 section 3, SOL-002 section 1.3, SOL-003 section 2.3, SOL-004 section 2.3, SOL-005 sections 2.3 and 2.4, SOL-006 section 2.4 and SOL-007 section 2. The epics, backlog, learning guides, prompts (other than Task 07) and the SVG body were not read in full | C |

## 3. Existing repository tree (observed paths only)

```
/
├── CLAUDE.md, README.md
├── Problem statement.md
├── Business Model Canvas to Business Architecture Blueprint.md
├── product-backlog.md, requirements-document-map.md, tech-stack.md, presentation-walkthrough.md
├── epic-01 … epic-06 (*.md)
├── validation/            task-01, task-02, task-03-part-1 (completion-record, validation-report)
└── docs/
    ├── project-recap.md
    ├── solution-architecture.svg (49 KB), solution-architecture.jpeg (0 bytes)
    ├── business/          README.md, BIZ-001 … BIZ-008 (.md, .yaml)
    ├── architecture/      ARC-001 … ARC-007 (.md, .yaml)
    ├── operations/        OPS-002, OPS-003, OPS-009 (.yaml)
    ├── solution/          SOL-001 … SOL-007 (.md)
    ├── specifications/    SPEC-001 (.md), uispec-contract-overview.html (75 KB)
    ├── diagrams/          six .mmd files
    ├── prompts/           eleven task prompts (Task 01 to Task 07)
    └── learning/          ten learning guides (*.docx.md)
```

The tree is as observed at inspection, before this file was recorded. Not located in the inspected scope: src, tests, schemas, docs/validation, .github, .claude, .gitignore, package manifests, OPS-001 and OPS-004 to OPS-008.

## 4. Key artifact inventory

| Path | Version, status, approval | Authority caveat |
| :-- | :-- | :-- |
| Problem statement.md | No control block | Verified source, according to CLAUDE.md |
| docs/business/BIZ-001 to 008 | DRAFT. No version field | The folder README states "Nothing in this folder is approved" |
| docs/architecture/ARC-001 to 007 | DRAFT. No version field | ARC-007 holds PCR-001 to PCR-013 |
| docs/operations/OPS-002, 003, 009 | 0.2, DRAFT | OPS-009 is the Task 03 register |
| docs/solution/SOL-001 | 0.1, DRAFT, approval record "None" | Unreviewed (Task 04.7 skipped) |
| docs/solution/SOL-002 to SOL-004, SOL-006 | DRAFT or working. The control format varies | SOL-002 and SOL-004 have no status field in the table form found |
| docs/solution/SOL-005 | 0.2, "Task 04.5 working data-flow analysis" | Section 2.4 records the Task 04.5 review: "not formal approval" |
| docs/solution/SOL-007 | 0.1, DRAFT, "accepted by the user as a working draft", approval "None" | W at most |
| docs/specifications/SPEC-001 | 0.2, DRAFT, approval "None" | Every specification is NOT_APPROVED |
| docs/specifications/uispec-contract-overview.html | No control block found | Derived view. Contains 60 links to the GitHub branch URL of SPEC-001 |
| validation/* | DRAFT | Cover Task 01 to Task 03 Part 1 only |
| docs/solution-architecture.jpeg | 0 bytes | Empty file (finding R07-F-10) |

## 5. Physical repository map

```mermaid
graph TD
  Root[Root baseline docs] --> Docs[docs/]
  Root --> Val[validation/ T01-T03P1]
  Docs --> BIZ[business BIZ-001..008]
  Docs --> ARC[architecture ARC-001..007]
  Docs --> OPS[operations OPS-002,003,009]
  Docs --> SOL[solution SOL-001..007]
  Docs --> SPEC[specifications SPEC-001 + HTML]
  Docs --> DIA[diagrams *.mmd]
  Docs --> PR[prompts]
  Docs --> LRN[learning]
```

## 6. Architecture and documentation map

This map is drawn from the inputs each document declares (BIZ README, SOL-001 section 3, SOL-007 control block, SPEC-001 section 3).

```mermaid
graph LR
  PS[Problem statement] --> BMC[Blueprint]
  BMC --> BL[Backlog + epics]
  PS & BMC & BL --> BIZ[BIZ-001..008 T01]
  BIZ --> ARC[ARC-001..007 T02]
  ARC --> OPS[OPS-002/003/009 T03P1]
  BIZ & ARC & OPS --> S1[SOL-001 T4.1] --> S2[SOL-002 T4.2] --> S3[SOL-003 T4.3]
  S3 --> S4[SOL-004 T4.4] & S5[SOL-005 T4.5] & S6[SOL-006 T4.6]
  S3 & S5 & S6 --> S7[SOL-007 T05] --> SP[SPEC-001 T06]
  TS[tech-stack.md + SVG: proposal, context only] -.-> S1
```

Gaps in the chain: Task 03 Part 2 (no requirements catalogue) and Task 04.7 (no architecture review). Both are gaps by decision, not defects.

## 7. Specification and UISpec map

```mermaid
graph LR
  subgraph Upstream [Eight upstream types, SPEC-001 sections 7-9]
    R[RULE 27] --- D[DECISION 16] --- W[WORKFLOW 6] --- C[COMPONENT 16]
    I[INTEGRATION 12] --- N[INFORMATION 16] --- A[AI_CAPABILITY 9] --- K[KPI 22]
  end
  Upstream -- derivation --> U[UISPEC 15 screens, P]
  U -. declares contributing_specifications / matrix 10.3.1 .-> Upstream
  U -- separately governed, not located --> Impl[UI implementation]
```

Findings on the one-way rule:

R07-F-01. The upstream tables in SPEC-001 sections 7 to 9 contain a screen column. It lists UI-SCR identifiers 39 times, for example SP-DEC-01 to UI-SCR-02. SPEC-001 does not state whether this column is a governed back-reference or a derived index of the matrix in section 10.3.1. Class G. Task 07 implication: if the catalogue is split into files, this column must be either generated from UISpec or removed, so that upstream specifications do not hold references to UISpec.

R07-F-02. Validation rule V-02 (section 11) allows "nine allowed values" for specification_type, including UISPEC. This is consistent with UISPEC being a distinct integrated type within a shared envelope. It could still be read as a ninth peer type. Class P. This is an ambiguity for review, not a defect.

R07-F-03. Rule V-09 and the section 10.3.1 matrix have 15 rows and 120 non-empty cells, with "n/a" given with a reason where a type does not apply. SPEC-001 reports this as checked by script. The check was not re-run. Class W, unverified.

## 8. Schema, validator, test and quality-gate map

| Asset | Location | Status |
| :-- | :-- | :-- |
| UISpec JSON Schema (simplified) | Embedded in SPEC-001 section 11.1 | P. Not a file |
| Schemas for the eight upstream types | Not located | G (open item 4) |
| Validation rules V-01 to V-11 | SPEC-001 section 11 | P |
| Task 01 validator (validate.cjs, 45 checks) | Session scratchpad, outside the repository (validation/task-01-validation-report.md line 24) | Not reproducible |
| Task 02 generator and validator | Outside the repository (validation/task-02-validation-report.md line 26) | Not reproducible |
| Task 03 Part 1 generator and validator | Outside the repository (validation/task-03-part-1-validation-report.md line 82) | Not reproducible |
| SPEC-001 cross-reference, matrix and schema scripts | Scratchpad (SPEC-001 section 16) | Not reproducible. No validation record exists in validation/ for Task 04.x to Task 06 |
| Tests and CI | Not located | G |
| Schema review points | uispec-contract-overview.html: an unknown type key is accepted, a missing ai_advisory block is accepted, and scope and change_history are not enforced | Open. SPEC-001 is unchanged |

R07-F-04. Validation evidence exists only as reports. No check can be re-run from the repository, and Task 04.x to Task 06 have no record in validation/. Class C. Implication: the quality gate cannot be reproduced.

## 9. Governance, approval, decision and change-control map

| Record type | Where | Observation |
| :-- | :-- | :-- |
| Status model | docs/business/README.md | DRAFT, UNDER_REVIEW, VALIDATED, APPROVED, PENDING_EXTERNAL_CONFIRMATION. Not reused uniformly. SPEC-001 uses separate lifecycle and approval enumerations |
| Decisions | BIZ-005 DEC-001 to DEC-023 | Only DEC-022 is DECIDED (2026-12-03, source "Task 04.5 review decision, accepting PCR-006") |
| Review decisions | SOL-005 section 2.4 | Task 04.5 review: PCR-006 accepted, DFF-01, DFF-03 and DFF-06 resolved, AD-02 used as a working assumption, five decisions kept open with named owners |
| Acceptance for progression | SOL-007 control block | "Accepted by the user as a working draft", explicitly not approval |
| Proposed changes, unapplied | ARC-007 (PCR-001 to PCR-013), OPS-009 (PCR-014 to PCR-016), SOL-002 EPC-01 to 05, SOL-003 SPC-01 to 06, SOL-004 IPC-01 to 08, SOL-005 DPC-01 to 07, SOL-006 DGC-01 to 05 | Open |
| Authorisation register | Not located | SPEC-001 section 2 records the same gap |
| Approval records | None located | All "None" |

R07-F-05. The DEC-022 decision is recorded only in AI-authored documents (BIZ-005 and SOL-005). No separate human sign-off artifact was located. It is treated as recorded but not independently evidenced. Class W.

## 10. Identifier and versioning assessment

Observed registries: docs/business/README.md (Task 01 prefixes), ARC-006 section 13 (CAP, VS, VSB, CD, BR, PCR), the local tables in SOL-001 to SOL-007, OPS-009 (Q- and A- local), and SPEC-001 section 6 (SP- and UI- local). No consolidated registry was located.

| ID | Collision or registration risk | Evidence | Class |
| :-- | :-- | :-- | :-- |
| R07-F-06 | PCR is defined in two artifacts. ARC-006 section 13 says ARC-007 defines PCR (range 001 to 013), while OPS-009 defines PCR-014 to PCR-016. This conflicts with the docs/business/README.md rule that each ID is defined in exactly one artifact | ARC-006 lines 226 to 237; OPS-009 lines 236 to 246 | C |
| R07-F-07 | CAP-001 to CAP-007 are defined in both BIZ-008 and ARC-001 until PCR-007 is accepted. This is recorded as temporary | ARC-006 section 13 | C |
| R07-F-08 | Single letters collide with evidence codes. A- (OPS-009 assumptions) and G- (SOL-001 gaps G-01 onward) share letters with the evidence statuses A and G. D is both a status and the start of DEC, DF and DGF | OPS-009 line 186; SOL-001 line 252 | C |
| R07-F-09 | Overlapping stems: AI (BIZ-007), SP-AI (SPEC-001), T5-AI (SOL-007); DEC, SP-DEC and SP-D; I-n (SOL-001 integrations), IC, IX and IS; Q- (OPS-009) and OQ (BIZ-005). Local scoping is declared in each document, but the bare forms are ambiguous outside their source | Local prefix tables cited in section 2 | C |
| R07-F-11 | The number of "local" prefixes is large: SOL-001 to SOL-007 and SPEC-001 add more than 30 prefixes, and later documents cite them across documents (for example SPEC-001 uses LBB, IC, FS and IAF). Their status as local only is weakening | SOL-003 section 2.3; SOL-004 section 2.3 | P |

Versioning: BIZ and ARC have no version field. OPS, SOL-001, SOL-005, SOL-007 and SPEC-001 carry versions. The format of the control block differs between YAML keys, a Markdown table and a bullet list. SPEC-001 keeps evidence status (C, W, A, G, D, P), lifecycle status (DRAFT, IN_REVIEW, BASELINED, SUPERSEDED) and approval status separate. Earlier artifacts combine lifecycle and approval in a single Status field.

R07-F-10 (asset). docs/solution-architecture.jpeg is 0 bytes and is tracked in Git. Class C. It may be a placeholder or a failed export.

## 11. Task 06 handover register

| # | Item | Evidence | State |
| :-- | :-- | :-- | :-- |
| 1 | Identifier-prefix registration | Section 10. No registry located | Open (D) |
| 2 | Specification catalogue location | 124 specifications held as tables in SPEC-001. Conversion to YAML depends on SP-D-01 | Open (D) |
| 3 | Schema and validator placement | Schema embedded in SPEC-001 section 11.1. The Task 06 prompt names docs/validation (prompt lines 20 and 65), but the folder is the root validation/. All tooling is outside the repository | Open (D) |
| 4 | Schemas for the eight upstream types | Not located | Open (G) |
| 5 | Adoption of SPEC-001 0.2 and SP-D-01, SP-D-02, SP-D-03 | DRAFT, NOT_APPROVED | Open (D) |
| Also open | SPEC-001 section 13 register, the three HTML schema review points, and the unapplied PCR, EPC, SPC, IPC, DPC and DGC changes | As cited above | Open |

## 12. Gaps, risks, ambiguities and items not located

Not located in the inspected scope: an authorisation register, approval records, a consolidated ID registry, upstream-type schemas, schema files, validators, tests, CI, validation records for Task 04.x to Task 06, Task 03 Part 2 outputs, Task 04.7 outputs, OPS-001 and OPS-004 to OPS-008 (the numbering gap is unexplained), and a Task 6 learning guide in docs/learning (SPEC-001 says it was supplied as a PDF).

Risks: the HTML overview links to a branch-specific GitHub URL, so the links will break when the branch is merged or deleted (R07-F-12, C). Architecture inputs to COMPONENT and INTEGRATION are unreviewed. SPEC-001 section 4 notes that some sources were cited through SOL-007 and not reread.

## 13. Proposed target structure and options (all P)

None of these options is adopted. They are recorded for a later human decision.

Open item 1, prefix registry:

| Option | Advantages | Disadvantages | Needs |
| :-- | :-- | :-- | :-- |
| P1a. A single registry file (for example docs/governance/id-registry.yaml) listing each prefix, its owner, scope (repository-wide or local) and range | One source of truth; can be checked by a validator | Retrofitting work; has to decide what to do with collisions | Decision on whether local prefixes are registered |
| P1b. Register repository-wide prefixes only, and require local prefixes to be qualified by document (for example SOL-003:LBB-05) | Smaller scope | Citations become longer | Agreement on the qualifier convention |
| P1c. Status quo with a documented index | No change to existing documents | Collisions persist | None |

Open item 2, catalogue: P2a keeps the Markdown tables until SP-D-01 is decided. P2b creates docs/specifications/catalogue/&lt;type&gt;/SP-*.yaml, one file per specification, and generates the screen index (R07-F-01) from UISpec. P2c uses one YAML file per type. P2b gives the cleanest one-way references and diffs, but it depends on SP-D-01 and on the upstream schemas (open item 4).

Open item 3, schemas and validators: P3a places schemas in docs/specifications/schemas/ and committed validators in a tools/ folder, with records kept in the root validation/. P3b moves all validation into docs/validation/, which would match the Task 06 prompt but means moving existing records. P3c keeps tools outside the repository and records checksums. P3a is the only option that makes checks reproducible. It introduces the first code into a repository that is documents only, so CLAUDE.md would need to change, and Task 08 (harness) is the natural owner.

Candidate layout (P, not a baseline): add docs/governance/ (ID registry, approvals log, decision index), docs/specifications/{catalogue,uispec,schemas}/ and tools/validators/, and leave existing paths unchanged.

## 14. Human review questions and recommended next gate

1. Should local prefixes be registered, or qualified by document (open item 1)? This is the highest priority, because it blocks any split of the catalogue.
2. Is the SPEC-001 screen column in sections 7 to 9 a derived index or a back-reference (R07-F-01)?
3. Should validators and schemas be committed to the repository, which would change CLAUDE.md's "documents only" identity?
4. Should PCR-014 to PCR-016 move to ARC-007, or should ARC-006 section 13 be updated to allow two definers (R07-F-06)?
5. Where should approvals and review decisions be recorded, given that no authorisation register exists?
6. What should happen to the 0-byte JPEG and the branch-pinned links in the HTML overview?

Recommended next gate: a human review of this report that decides questions 1 to 3. After that, a separate authorisation would be needed for any restructuring, before Task 08 starts.

## 15. Execution-boundary statement

The reconnaissance inspected the full file list, document-control and ID-convention sections across BIZ, ARC, OPS, SOL, SPEC-001 and validation/, the HTML overview (text and links only) and the asset sizes. It used read-only shell commands only: find, ls, wc, grep, sed, cut, sort and uniq, plus git rev-parse, git status (including the ignored-files listing), git log and git ls-files. In Git, it saw the branch, the clean working tree and the last 15 commits. During the reconnaissance, no repository files or directories were created, modified, moved, renamed or deleted, no scratch files were created, no dependencies were installed or changed, no settings or permissions were changed, no Git write operations were performed, and no implementation, deployment, Task 08 or Task 09 work was done. Inspection was partial for the long documents (OPS-002, SOL-002 to SOL-006, the epics, the learning guides), and none of the validation scripts was re-run. The environment could not independently certify that nothing changed, but every command used was read-only.

Recording: after the review, at the reviewer's request, this one file was written to docs/repository/. No other repository file was changed, and nothing was committed or pushed.

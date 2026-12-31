# REP-001 — Repository Map

| Attribute | Value |
|---|---|
| Document ID | REP-001 |
| Version | 0.1.0 |
| Status | DRAFT — for human review. Not VALIDATED or APPROVED (README §3). |
| Date | 2026-12-03 |
| Authority | Task 07 outputs under AUTH-037 (decision HRD-024). Analysis basis: Task 07 reconnaissance under AUTH-036, preserved in `validation/task-07-reconnaissance-report.md`. |
| Baseline | `main` at `4e9a21f`, plus the working tree described in §2 |
| Prepared by | Claude Code (AI-assisted draft for human review) |
| Companion | REP-002 (`docs/repository/REP-002-repository-path-inventory.yaml`): one entry per file, machine-readable |
| Identifier note | REP-nnn is **not yet registered** in README §5. Registration is proposed in GOV-002 PCR-035 (PROPOSED). Until it is applied, REP-nnn is an unregistered prefix used at the reviewer's direction (HRD-024). |

**What this document is.** A map of the repository **as it is**, so that people and agents can find the authoritative artefact for a need without guessing. It describes. It does not decide where future artefacts go: every target-structure option in §9 is a local proposal (P), and D-T6-02, D-T6-03 and D-T6-05 stay open.

**What it is not.** It doesn't replace README §2 and §5 or CLAUDE.md §11. Those remain the authoritative map and ID registry (CLAUDE.md §11). Where they are out of date, this document says so (§10) and doesn't override them.

**Evidence classes.** C confirmed by direct inspection · W working baseline · A assumption · G information gap · D decision needed · P local proposal. These are separate from lifecycle status (README §3).

## 1. Repository identity

| Item | Observed (C) |
|---|---|
| Name | Business-First AI-Native Customer Onboarding Application (README §1, CLAUDE.md §1); an independent project |
| Root | `C:/Users/LBALASURIYA/Documents/2026/ai-native-customer-onboarding-banking` |
| Branch / HEAD | `main` / `4e9a21f` ("Add Task 05 DRAFT framework SAD-010 and record its authorisation") |
| Remote | `origin` → git.virtusa.com project repository. Whether `origin/main` is current was not checked (no fetch) (G). |
| Content type | Documentation and governance only: Markdown, YAML, Mermaid, SVG, plus one engineering-time generator. No application source code. |
| Files | 60 tracked; 2 tracked files modified and 6 new files, all uncommitted (REP-002 `git_state`) |

## 2. Physical map

```text
./
├── .gitattributes                        line-ending policy (md, yaml, yml, mmd, svg → LF)
├── CLAUDE.md                             binding agent rules (DRAFT)
├── README.md                             overview, structure, status model, ID registry
├── docs/
│   ├── business/       BIZ-001…008       Task 01 (3 .md, 5 .yaml)
│   ├── architecture/   ARC-001…008       Task 02 (2 .md, 6 .yaml; ARC-001 and ARC-006 generated)
│   ├── operations/     OPS-001…009       Task 03 (2 .md, 7 .yaml)
│   ├── solution/       SAD-001…009       Task 04
│   │                   SAD-010           Task 05
│   │                   SAD-011, SAD-012  Task 06   ← untracked
│   ├── repository/     REP-001, REP-002  Task 07   ← new, untracked
│   ├── governance/     GOV-001, GOV-002  decision log, change register  ← modified, uncommitted
│   └── diagrams/       6 × (.mmd + .svg) Task 01 (2), Task 02 (4)
├── tools/task-02/      build_task02.py, templates/ARC-001.template.md   engineering-time only
└── validation/         task-01 and task-02 (report + completion record);
                        task-03, task-04, task-06 reports; task-07 reconnaissance report ← new
```

**Not present (C, observed 2026-12-02 and 2026-12-03):** `src/`, `tests/`, `schemas/`, `specs/`, `.claude/`, `.github/` or any other CI folder, `.mcp.json`, `.gitignore`, package manifests, and active Git hooks (only `*.sample` files). Also missing: `validation/task-05-*` and completion records for Tasks 03 to 07.

## 3. Zone map

| Zone | Location | Contents | Task | Governing records | Change control |
|---|---|---|---|---|---|
| Z01 | root | CLAUDE.md, README.md, .gitattributes | — | PCR-034 (latest applied change) | CLAUDE.md §8 via GOV-002 |
| Z02 | `docs/business/` | BIZ-001 to 008 | 01 | HRD-001 (working baseline) | GOV-002 PCR only |
| Z03 | `docs/architecture/` | ARC-001 to 008 | 02 | AUTH-001, HRD-011 | Working baseline; regenerate ARC-001 and ARC-006 only via README §8.1 |
| Z04 | `docs/operations/` | OPS-001 to 009 | 03 | AUTH-024, AUTH-026, HRD-016 | Working baseline (closed for course progression) |
| Z05 | `docs/solution/` | SAD-001 to 012 | 04, 05, 06 | AUTH-030/031 (Task 04), AUTH-033 (05), AUTH-035 (06) | Per-file AUTH; specification location open (D-T6-03) |
| Z06 | `docs/repository/` | REP-001, REP-002 | 07 | AUTH-037, HRD-024 | Prefix registration PCR-035 (PROPOSED) |
| Z07 | `docs/governance/` | GOV-001, GOV-002 | all | — | Additions only (CLAUDE.md §8) |
| Z08 | `docs/diagrams/` | Mermaid sources and rendered SVGs | 01, 02 | HRD-001; AUTH-001 | Three `.mmd` files are generator outputs; SVGs rendered separately |
| Z09 | `tools/` | Task 02 generator and template | 02 | HRD-010 R-2, AUTH-020 | Not runtime code; run only against a copy |
| Z10 | `validation/` | Reports and completion records | 01–04, 06, 07 | Per task | Evidence only; never confers VALIDATED |

## 4. Need-to-artefact map

| Need | Go to | Status |
|---|---|---|
| Rules for agents | `CLAUDE.md` | DRAFT; §3 and §11 lag GOV-001 (§10 below) |
| Task status and authorisations (source of truth) | `docs/governance/GOV-001` (HRD, AUTH) | DRAFT; latest HRD-024, AUTH-037 |
| Proposed changes | `docs/governance/GOV-002` (PCR) | DRAFT |
| Identifier registry | README §5 | Missing T6- (D-T6-02) and REP (PCR-035) |
| Business problem, value, KPIs, AI boundaries | BIZ-001, BIZ-002, BIZ-004, BIZ-008 | Working baseline (HRD-001) |
| Capabilities, value stream, decision rights, information concepts | ARC-002, ARC-003, ARC-004, ARC-005 | Working baseline (HRD-011) |
| Processes, exceptions, requirements, rules, decisions, controls | OPS-002 to OPS-007 | Working baseline (HRD-016) |
| Logical building blocks (COMPONENT references) | SAD-004 | DRAFT |
| Integrations, failure scenarios, integration risks (INTEGRATION references) | SAD-005 (prevails), SAD-006 | DRAFT |
| Rules, analytics and AI decision framework | SAD-010 | DRAFT |
| Specification families and UISpec contract | SAD-011, SAD-012 | DRAFT, untracked |
| Repository map and path inventory | REP-001, REP-002 | DRAFT, untracked |
| How to regenerate Task 02 outputs | README §8.1 | — |

## 5. Architecture and documentation map

Arrows show citation dependencies stated in the documents (CLAUDE.md §4 and the document headers). They are not runtime links.

```mermaid
flowchart LR
  BIZ["BIZ-001…008<br/>Task 01 · W"] --> ARC["ARC-001…008<br/>Task 02 · W"]
  ARC --> OPS["OPS-001…009<br/>Task 03 · W"]
  OPS --> SAD4["SAD-001…009<br/>Task 04 · DRAFT"]
  SAD4 --> SAD10["SAD-010<br/>Task 05 · DRAFT"]
  OPS --> SAD10
  SAD10 --> SAD11["SAD-011 / SAD-012<br/>Task 06 · DRAFT"]
  SAD4 --> SAD11
  GOV["GOV-001 / GOV-002"] -. governs .-> BIZ & ARC & OPS & SAD4 & SAD10 & SAD11 & REP
  REP["REP-001 / REP-002<br/>Task 07 · DRAFT"] -. describes .-> BIZ & ARC & OPS & SAD4 & SAD10 & SAD11
  GEN["tools/task-02"] -. generates .-> ARC
  GEN -.-> DIA["docs/diagrams (3 .mmd)"]
```

## 6. Specification and UISpec map

| View | What exists | Class |
|---|---|---|
| Repository model | SAD-011 and SAD-012 version 0.1.0: nine peer families T6-SF-01 to 09. UISpec is family T6-SF-06. The 25 views T6-UV-01 to 25 are 21 PARTIAL and 4 BLOCKED. | C (content P) |
| Reviewer working direction | Eight upstream types (RULE, DECISION, WORKFLOW, COMPONENT, INTEGRATION, INFORMATION, AI_CAPABILITY, KPI) plus one integrated UISPEC. COMPONENT means LBB-01 to 16 only. INTEGRATION is reference-only to REL, IF and IRK records. SF-08 and SF-09 stay cross-cutting and unresolved. | Working direction; **not recorded** in GOV-001 (J-1); SAD-011/012 not revised |
| One-way reference rule | Observed: no upstream document refers to SAD-011, SAD-012 or any T6 view. The rule itself is not written anywhere. | C observation; G for the rule |
| Upstream sources for UISPEC references | RULE: OPS-005 · DECISION: OPS-006, ARC-004 · WORKFLOW: OPS-002, OPS-003 · COMPONENT: SAD-004 · INTEGRATION: SAD-005, SAD-006 · INFORMATION: ARC-005 · AI_CAPABILITY: BIZ-007, BIZ-008, SAD-010 · KPI: BIZ-004 | P mapping |

## 7. Governance map

| Mechanism | Where | Observed coverage |
|---|---|---|
| Human review decisions | GOV-001 `human_review_decisions` | HRD-001 to HRD-024 |
| Authorisations | GOV-001 `authorisations` | AUTH-001 to AUTH-037 |
| Baseline register and integrity snapshot | GOV-001 `baseline_register` | **Task 01 only.** Later task baselines exist only inside HRD entries. |
| Proposed changes | GOV-002 | PCR-001 to PCR-035; PCR-035 PROPOSED (REP prefix) |
| Lifecycle status | Each document header | Every document is DRAFT; none VALIDATED or APPROVED |
| Uncommitted governance | GOV-001 (HRD-021 to 024, AUTH-034 to 037), GOV-002 (PCR-035) | Working tree only |

## 8. Validation, tooling and harness map

| Asset | Location | Status |
|---|---|---|
| Task 01 and 02 validators | Outside the repository (CLAUDE.md §10), in a session scratchpad | Hashes recorded in `validation/` and GOV-001; not re-checked since 2026-11-18 (G) |
| Task 03 to 06 checks | Run ad hoc from outside the repository; only results recorded | No reusable validator |
| Schemas | None | Schema language D (T6-OI-09); placement D-T6-05 |
| Engineering harness (rules files, settings, hooks, skills, plugins) | None at project level. CLAUDE.md is the only rule source. | Task 08 subject; not authorised |
| Generator | `tools/task-02/` | Governed (HRD-010 R-2) |

## 9. Target-structure options (P, not decided)

These repeat the options in section 13 of the Task 07 reconnaissance report so that they sit next to the map. **None is selected.**

| Decision | Options | Status |
|---|---|---|
| D-T6-02 specification prefix registration | a. keep document-local T6- labels · b. register specification prefixes in README §5 by PCR · c. one document ID per specification | Open (D) |
| D-T6-03 specification catalogue location | a. stay in `docs/solution/` · b. new `docs/specifications/` · c. option b with a sub-folder per family | Open (D) |
| D-T6-05 schema and validator placement | a. keep outside the repository (current) · b. `tools/` (R-2 precedent) · c. separate `schemas/` and `tools/validators/` | Open (D); CLAUDE.md §10 and HRD-010 R-1 apply |

`docs/repository/` (this zone) is the reviewer's choice for repository maps only (HRD-024). It sets no precedent for D-T6-03.

## 10. Map maintenance and known staleness

| Item | Detail | Class |
|---|---|---|
| REP-M-01 | README §2 and §5 and CLAUDE.md §3 and §11 don't list SAD-008 to SAD-012, Tasks 05 to 07, `docs/repository/` or the REP prefix | G; PCR-035 covers the REP part only |
| REP-M-02 | Update REP-001 and REP-002 whenever a file is added, moved or removed, under the authorisation that adds it | P |
| REP-M-03 | REP-002 `git_state` reflects 2026-12-03 and goes stale on the next commit | C |
| REP-M-04 | REP-002 lists no file hashes. GOV-001 and the validation reports remain the hash authority. | P |
| REP-M-05 | Task 8.1 baseline assessment (2026-12-02) exists only as a session response; it is not recorded in GOV-001 | G |

## 11. Open items

See REP-002 `open_items` (REP-OI-01 to 06). Task 06 items (T6-OI-01 to 12; D-T6-02, 03, 05, 07, 08; J-5 to J-8) are carried in SAD-012 and in the Task 6 reconciliation responses. This document doesn't change them.

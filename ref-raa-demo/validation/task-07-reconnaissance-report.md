# Task 07 — Repository Reconnaissance Report (session response, preserved)

| Attribute | Value |
|---|---|
| Task | Task 07 — Repository Architecture and Repository Maps |
| Status | DRAFT — historical evidence for human review. Not VALIDATED or APPROVED (README §3). |
| Original date | 2026-12-01 (response timestamp 2026-12-01T09:03:13.351Z) |
| Recorded | 2026-12-03 under AUTH-037 (decision HRD-024) |
| Original authorisation | AUTH-036 (HRD-023): read-only reconnaissance, response-only output |
| Source | Claude Code session transcript `4110c889-b344-4d88-9f9b-25d5e1f192ac.jsonl`, assistant message `1ac8f239-cfd7-4f54-96f0-57651733c5f2` (kept outside the repository, under the user's Claude Code project folder) |
| Body integrity | SHA-256 of the body below (UTF-8, from the line after the marker comment to the end of the file, excluding the single final newline added when saving): `487058a0be526788c9be8b158402daf61267ac90140a553240cfff5faad66574` |
| Prepared by | Claude Code (AI-assisted, for human review) |

**How to read this file.** Everything below the marker is the 2026-12-01 response, reproduced unchanged. It reflects the repository and the reviewer's brief on that date. Later corrections are **not** made in place. Known later developments:

- The repository map itself is now `docs/repository/REP-001-repository-map.md`, with the path inventory `docs/repository/REP-002-repository-path-inventory.yaml` (AUTH-037). The REP prefix is unregistered until GOV-002 PCR-035 is applied.
- The reviewer later directed the eight-upstream-plus-integrated-UISPEC model as a **working direction** for Task 6 reconciliation. It is not recorded as a decision in GOV-001, and SAD-011 and SAD-012 still use the nine-family model (version 0.1.0, DRAFT).
- D-T6-02, D-T6-03 and D-T6-05 were first defined in section 13 below. They, D-T6-07 and D-T6-08 remain open.
- The V-04 correction to `validation/task-06-validation-report.md` described in section 1 has not been applied.

<!-- BEGIN VERBATIM TASK 07 RESPONSE (2026-12-01) -->
Task 07 reconnaissance is done. I recorded the authorisation first: **HRD-023 and AUTH-036** in GOV-001, the only file change. GOV-001's SHA-256 went from `d26952c4…48be2` (before) to `3308713b61af3083b18c38b7b9598ab80c315fc27c61c6f2a04cec45491f1294` (after). Everything after that was read-only.

---

## 1. Executive summary

- **The repository is a documentation-only baseline.** It holds 60 tracked files plus 3 new untracked Task 06 files. It has **no** source code, schemas, tests, CI configuration, agent harness (`.claude/`), hooks or in-repo validators. That fits CLAUDE.md §4 and §10.
- **The repository map is out of date.** README §2 and CLAUDE.md §11 list only SAD-001 to SAD-007. They omit SAD-008 to SAD-012, `validation/task-06-validation-report.md`, and Tasks 05 and 06 generally. CLAUDE.md §3 shows Tasks 05 to 15 as "Not authorised", but GOV-001 records AUTH-032 to AUTH-036.
- **The Task 6 model in your brief isn't in the repository.** Your brief describes 8 upstream types plus one integrated UISPEC, a "v0.2", and items D-T6-nn. None of these were found. The repository's Task 06 (SAD-011 and SAD-012 v0.1.0, DRAFT) instead has **9 peer families**, T6-SF-01 to 09, with UISpec as one of them (T6-SF-06). It has no COMPONENT or INTEGRATION family, and its open items are T6-OI-01 to 12. This is a material divergence for your decision.
- **Validators are deliberately outside the repository.** CLAUDE.md §10 says so, and HRD-010 decided the R-1 approach but recorded `implementation_authorised: false`. The repository holds validator hashes and results, never the scripts.
- **Correction to my own Task 06 report.** Its check V-04 says "no YAML parser is installed". That is wrong. PyYAML 6.0.2 is installed in user site-packages, which README §8.1 documents, and I had used the `-I` flag, which hides it. Parsing in memory today, all 24 YAML files load without error, including SAD-012 (25 views: 21 PARTIAL, 4 BLOCKED). The report needs correcting. That's a Task 06 file, so I haven't touched it.

## 2. Repository identity and inspection scope

| Item | Observed |
|---|---|
| Root | `C:/Users/LBALASURIYA/Documents/2026/ai-native-customer-onboarding-banking` (`git rev-parse --show-toplevel`) |
| Identity | README §1 and CLAUDE.md §1: "Business-First AI-Native Customer Onboarding Application", an independent project. **C** |
| Remote / branch | `origin` points to git.virtusa.com/…/ai-native-customer-onboarding-banking.git; only `main` (local) and `origin/main` |
| HEAD | `4e9a21f`; 17 commits. Whether `origin/main` is current was not checked, since a fetch is not read-only. |
| Working tree | `M` GOV-001; untracked: SAD-011, SAD-012, `validation/task-06-validation-report.md` |
| Scope | Full tree listing; headers of every document; README in full; CLAUDE.md; GOV-001 structure, the R-1 and R-2 decisions and the baseline register; GOV-002 change statuses; the generator header. Body content of the BIZ, ARC, OPS and SAD documents was **not** re-read for Task 07. |

## 3. Existing repository tree (observed paths only)

```text
./
├── .gitattributes            line-ending policy (md, yaml, yml, mmd, svg → LF; everything else -text)
├── CLAUDE.md                 binding agent rules (DRAFT)
├── README.md                 overview, structure, status model, ID conventions
├── docs/
│   ├── business/       BIZ-001…008      (3 .md, 5 .yaml)
│   ├── architecture/   ARC-001…008      (2 .md, 6 .yaml)
│   ├── operations/     OPS-001…009      (2 .md, 7 .yaml)
│   ├── solution/       SAD-001…012      (8 .md, 4 .yaml)   ← SAD-011, 012 untracked
│   ├── governance/     GOV-001, GOV-002 (.yaml)
│   └── diagrams/       6 × (.mmd + .svg)
├── tools/task-02/      build_task02.py; templates/ARC-001.template.md
└── validation/         task-01, task-02 (report + completion record); task-03, 04, 06 reports
                        ← task-06 untracked
```

**Not found anywhere in the tree:** `src/`, `tests/`, `schemas/`, `specs/`, `.claude/`, `.github/` or any other CI folder, package manifests, and `validation/task-05-*`. There are also no completion records for Tasks 03 to 06.

## 4. Key artefact inventory

| Finding | Artefact | Path | Lifecycle status | Evidence status / authority caveat |
|---|---|---|---|---|
| F7-01 | Agent rules | `CLAUDE.md` | DRAFT | Binding by its own terms. §3 and §11 are out of date compared with GOV-001 (F7-10). |
| F7-02 | Repository map and ID registry | `README.md` §2 and §5 | none stated | W. Last updated under PCR-034 (APPLIED). Out of date (F7-10). |
| F7-03 | Decisions, authorisations, baseline | `docs/governance/GOV-001-…yaml` | 0.1.0 DRAFT | Records HRD-001 to 023 and AUTH-001 to 036. `baseline_register` covers **Task 01 only** (BIZ-001 to 008). |
| F7-04 | Change register | `docs/governance/GOV-002-…yaml` | 0.1.0 DRAFT | PCR-001 to 034. Still PROPOSED: PCR-002 (BIZ-008), PCR-026 (ARC-007), PCR-029 (BIZ-003). Its title says "for Task 01 Artifacts" (CLAUDE.md U-04). |
| F7-05 | Task 06 specifications | `docs/solution/SAD-011…md`, `SAD-012…yaml` | 0.1.0 DRAFT, untracked | Content is P. Created under AUTH-035. Not accepted. |
| F7-06 | Generator | `tools/task-02/build_task02.py` | — | Engineering-time tool (HRD-010 R-2, AUTH-020). Overwrites 5 files; README §8.1 says to run it only against a copy. |
| F7-07 | Validation evidence | `validation/*.md` | DRAFT reports | Evidence for human review only. Passing checks never confers VALIDATED (README §3). |
| F7-08 | Diagrams | `docs/diagrams/*.mmd`, `*.svg` | — | 3 `.mmd` files are generator outputs (README §8.1); SVGs are rendered separately. |

## 5. Physical repository map

| Zone | Paths | Role (source) | Writes governed by |
|---|---|---|---|
| Instructions | `CLAUDE.md`, `README.md` | Rules and map | CLAUDE.md §8, via PCRs |
| Business (L0) | `docs/business/` | Task 01 | GOV-002 PCRs (HRD-001) |
| Business architecture (L1) | `docs/architecture/` | Task 02 | Working baseline (HRD-011); partly generated |
| Operations (L1) | `docs/operations/` | Task 03 | Working baseline (HRD-016) |
| Solution and specification (L2/L3) | `docs/solution/` | Tasks 04, 05, 06 (one folder for all three) | AUTH-029 to 035 |
| Governance | `docs/governance/` | Decision and change records | Additions only (CLAUDE.md §8) |
| Diagrams | `docs/diagrams/` | Sources and rendered output | Generator plus manual rendering |
| Engineering tools | `tools/task-02/` | Not runtime code | HRD-010 R-2 |
| Evidence | `validation/` | Reports and records | Per task |
| Validators | **outside the repository** (not located in scope) | — | CLAUDE.md §10; HRD-010 R-1 |

## 6. Architecture and documentation map

The arrows are citation dependencies stated in the documents (CLAUDE.md §4; the document headers). They are not runtime links.

```mermaid
flowchart LR
  BIZ["BIZ-001…008<br/>Task 01 · W (HRD-001)"] --> ARC["ARC-001…008<br/>Task 02 · W (HRD-011)"]
  ARC --> OPS["OPS-001…009<br/>Task 03 · W (HRD-016)"]
  OPS --> SAD4["SAD-001…009<br/>Task 04 · DRAFT"]
  SAD4 --> SAD10["SAD-010<br/>Task 05 · DRAFT"]
  OPS --> SAD10
  SAD10 --> SAD11["SAD-011 / SAD-012<br/>Task 06 · DRAFT, untracked"]
  SAD4 --> SAD11
  ARC -. generated by .-> GEN["tools/task-02"]
  GEN -.-> DIA["docs/diagrams (3 .mmd)"]
```

**Gap:** README §6 still shows the Task 01 chain (BP → BO → KPI → CAP …) and doesn't cover Tasks 02 to 06 (F7-11).

## 7. Specification and UISpec map

**What the repository has (W/P, SAD-012):** 9 specification families. UISpec (T6-SF-06) is one of the 9, a peer rather than a separate integrated layer.

**The brief's model compared with the repository** (the mapping is my interpretation, **P**):

| Brief type | Nearest repository element | Fit |
|---|---|---|
| RULE | T6-SF-01 (BR-001 to 036) | Close |
| DECISION | T6-SF-02 (BD, DR) | Close |
| WORKFLOW | T6-SF-05 (workflow state) | Close |
| COMPONENT | SAD-004 LBB catalogue; **no T6 family** | G |
| INTEGRATION | SAD-005 and SAD-006; **no T6 family** | G |
| INFORMATION | T6-SF-03 | Close |
| AI_CAPABILITY | T6-SF-04 (AI interaction) | Close |
| KPI | T6-SF-07 (measure) | Close |
| UISPEC (integrated) | T6-SF-06 (a peer family in the repository) | **Structural conflict** |
| — | T6-SF-08 audit record, T6-SF-09 communication template | Not in the brief |

**One-way reference rule.**
- **Observed (C, by search):** no upstream file (BIZ, ARC, OPS, or SAD-001 to 010) refers to SAD-011, SAD-012 or any T6-UV view. The views in SAD-012 refer upstream.
- **Not stated:** the repository has no written rule that upstream specifications must not refer to UISpec. It is only true in practice (G).
- **Already present:** SAD-012 records exclusions with a reason for each, which is the brief's "dispositions" in substance.

## 8. Schema, validator, test and quality-gate map

| Asset | Location | Status |
|---|---|---|
| Machine-readable schemas | Not located in inspected scope | Schema language undecided (T6-OI-09 D) |
| Task 01 and 02 validators (`validate_task01.py`, `validate_task02.py`) | Outside the repository; hashes recorded (e.g. `validation/task-01-validation-report.md:463`) | Version 1 frozen (HRD-010 R-1). The new check is decided but `implementation_authorised: false`. |
| Validators for Tasks 03 to 06 | Not located | Interim scripts were run from outside the repository; only results are recorded. |
| Tests or CI | Not located | — |
| Hooks or pre-commit checks | Not located (no `.claude/`, no hook configuration found) | Task 08 subject |
| Quality gates actually in use | Human HRD/AUTH gates in GOV-001; hash comparisons; validation reports | The process is W. **No automated gate is enforced.** |

## 9. Governance, approval, decision and change-control map

| Mechanism | Record | Observed coverage |
|---|---|---|
| Human decisions | GOV-001 `human_review_decisions` | HRD-001 to 023, added in order |
| Authorisations | GOV-001 `authorisations` | AUTH-001 to 036 |
| Baseline register | GOV-001 `baseline_register` and `task01_integrity_snapshot` | **Task 01 only.** Task 02 to 06 baseline states live only inside HRD entries (F7-12). |
| Change control | GOV-002 PCRs (PROPOSED, ACCEPTED, REJECTED, APPLIED) | 3 PROPOSED; several ACCEPTED but not yet APPLIED (e.g. PCR-005, 018, 019, 021, 024, 025) |
| Lifecycle status | Each document's header (README §3) | Every document is DRAFT. **None is VALIDATED or APPROVED.** |
| Evidence class | C/W/A/G/D/P inside the SAD documents; README §4 uses different tags (CONFIRMED_DECISION, ASSUMPTION…) | Two vocabularies (F7-13) |

## 10. Identifier and versioning assessment

| Finding | Observation | Class |
|---|---|---|
| F7-14 | README §5 defines SAD-nnn as "Task 04 solution architecture document", but SAD-010 belongs to Task 05 and SAD-011 and 012 to Task 06. The prefix is being stretched across tasks without a recorded definition. | G / D |
| F7-15 | Document-local labels are reused across documents: C-nn is used in both OPS-009 (Part 4 findings) and SAD-010 (conflicts); D-nn in OPS-009 resembles the brief's D-T6-nn. README §5 allows these only within one document. | G (collision risk) |
| F7-16 | T6-ACT-nn contains the pattern "ACT-nn", which is also BIZ-007's activity prefix. My Task 06 ID check flagged `ACT-90` as a false positive. | P |
| F7-17 | The T6- prefix is not registered. SAD-011 and SAD-012 state this, and it is open as T6-OI-08 (D-T6-02 in substance). | D |
| F7-18 | Versioning: every YAML file is 0.1.0 except OPS-009, which is 0.2.0. Markdown files carry header tables. Git is the change history (CLAUDE.md §5). Nothing called "v0.2" exists for Task 06. | C (observed) |

## 11. Task 6 handover register

The mappings in this table are my interpretation (**P**). Every item stays **open**.

| Brief item | Repository evidence | Status |
|---|---|---|
| D-T6-02 Prefix registration | T6-OI-08; HRD-022 outstanding item; README §5 has no T6 entry | Open (D) |
| D-T6-03 Catalogue location | SAD-012 sits in `docs/solution/` only because AUTH-035 named that path. No location decision recorded. | Open (D) |
| D-T6-05 Schema and validator placement | T6-OI-09 (schema language); CLAUDE.md §10 (validators outside the tree); HRD-010 R-1 not implemented | Open (D) |
| D-T6-07 Upstream payload schemas | Closest is T6-OI-02 (field projections G). Nothing exists for COMPONENT or INTEGRATION. | Open (G) |
| D-T6-08 Adopt v0.2 corrections | v0.2 not located in inspected scope | Open (G) |
| Other Task 06 items | T6-OI-01 to 12 in SAD-012; the temporary-file location deviation (HRD-023 `carried_forward`); the V-04 correction (§1) | Open |

## 12. Gaps, risks, ambiguities and items not located

| Finding | Gap or risk | Task 7 implication |
|---|---|---|
| F7-10 | README §2 and §5 and CLAUDE.md §3 and §11 are out of date compared with GOV-001 | An agent relying on CLAUDE.md would misread task status. This needs a §8 change before any harness work in Task 08. |
| F7-11 | README §6 and §7 describe Task 01 only | Navigation for later tasks is weak |
| F7-12 | Baseline register covers Task 01 only | Baseline status for Tasks 02 to 06 has to be reconstructed from HRD entries |
| F7-13 | Two classification vocabularies | Possible confusion between evidence classes and knowledge tags |
| F7-19 | No completion records for Tasks 03 to 06; no Task 05 report | CLAUDE.md §9 step 8 is only partly met |
| F7-20 | `docs/solution/` holds three tasks | Location ambiguity (D-T6-03) |
| F7-21 | 4 files uncommitted (GOV-001 with HRD-021 to 023 and AUTH-034 to 036; the 3 Task 06 files) | The Task 06 and 07 records exist only in the working tree |
| F7-22 | Brief's model (8+1, v0.2, D-T6) differs from the repository | Needs your ruling before any repository map is fixed |
| Not located | Validators, schemas, tests, CI, hooks, a v0.2 Task 6 | This only means not found here, not that they don't exist anywhere |

## 13. Proposed target structure and options

Everything in this section is **P**.

**D-T6-02: prefix registration**

| Option | For | Against | Depends on |
|---|---|---|---|
| a. Keep document-local T6- labels | No change needed | Cross-document references stay fragile (F7-15) | — |
| b. Register specification prefixes in README §5 by PCR | Stable, checkable IDs | PCR effort; names to agree | D-T6-03; §8 approval |
| c. Use one document ID per specification, with local item keys | Matches the OPS/SAD style | Many small documents | D-T6-03 |

**D-T6-03: catalogue location**

| Option | For | Against |
|---|---|---|
| a. Leave it in `docs/solution/` | No move; matches AUTH-035 | Mixes logical architecture with specifications (F7-20) |
| b. New `docs/specifications/`, with a new document prefix registered by PCR | Matches the L3 level in SAD-011 §6.1; clear for agents | Needs a PCR to README §2 and §5, and moving or superseding SAD-011 and 012 |
| c. Option b plus one sub-folder per family | Scales with the families | Premature while 7 of 9 families are PARTIAL or BLOCKED |

**D-T6-05: schema and validator placement**

| Option | For | Against | Depends on |
|---|---|---|---|
| a. Keep validators outside the repository (status quo) | Complies with CLAUDE.md §10 | Recovery risk (Task 3 G-05); not reproducible from the repository | — |
| b. Keep them under `tools/`, following the R-2 precedent | Reviewable, hash-governed | Changes CLAUDE.md §10; implementing R-1 needs authorisation | HRD-010 R-1 |
| c. Separate `schemas/` and `tools/validators/` | Clean split | Schema language D (T6-OI-09); overlaps Task 08 hooks | T6-OI-09; Task 08 |

**Candidate target layout (P, illustration only):**

```text
docs/specifications/   (option D-T6-03 b)
schemas/               (option D-T6-05 c, after the schema-language decision)
tools/validators/      (option D-T6-05 b or c)
validation/task-NN-*   (unchanged)
```

## 14. Human review questions and recommended next gate

1. Which Task 6 model governs: the repository's 9 peer families, or the brief's 8+1? If 8+1, will a v0.2 be brought into the repository, and under what authorisation?
2. May I correct the Task 06 report's V-04 claim and its temporary-file wording, as a small separately authorised Task 06 fix?
3. Should a §8 change bring CLAUDE.md §3 and §11 and README §2, §5 and §6 up to date (F7-10, F7-11, F7-14)? I'd recommend this before Task 08, because a harness would rely on them.
4. Should the uncommitted governance and Task 06 changes be committed (F7-21)?
5. Do you want to decide D-T6-02, 03 and 05 now, or keep them open into Task 08?

**Recommended next gate:** decide questions 1 to 4 first. Then decide whether Task 07 should produce repository files, which would need a new HRD/AUTH. **Task 08 stays unauthorised.**

## 15. Execution-boundary statement

| Item | What happened |
|---|---|
| Inspected | The full file tree; README.md; CLAUDE.md; `.gitattributes`; the headers of every BIZ, ARC, OPS, SAD and validation document; parts of GOV-001 (structure, HRD-010, baseline register, ID list); GOV-002 change statuses; the generator header |
| Methods | `find`, `grep`, `sed`, `awk`, `sha256sum` and the Grep tool; in-memory Python and PyYAML parsing (`python -B -E -P`, so no bytecode was written) |
| Git | Read-only only: `rev-parse`, `remote -v`, `branch -a`, `log`, `status`, `ls-files`. No fetch or pull. |
| Repository changes | **Only** the HRD-023 and AUTH-036 entries appended to GOV-001 (before `d26952c4…48be2`, after `3308713b…1294`), as AUTH-036 authorised. Nothing else was created, modified, moved, renamed or deleted. |
| Scratch files | None written this task. The three Task 06 temporary files from the previous session are still in `C:\Users\LBALAS~1\AppData\Local\Temp` (`flowchk.py`, `ids.txt`, `ids11.txt`), untouched. |
| Dependencies, settings, permissions | None installed or changed. |
| Git writes | None: no stage, commit, push or branch. |
| Task 08 / 09 work | None. |
| Limitations | Body content of the BIZ, ARC, OPS and SAD-001 to 010 documents was not re-read. Whether `origin/main` is current is unknown. Python's interpreter caches outside the repository could not be confirmed as untouched, though `-B` was used. |

I've stopped here, pending your review and any separate, specific authorisation.

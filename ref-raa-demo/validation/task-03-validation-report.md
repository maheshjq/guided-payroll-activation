# Task 03 — Validation Report

| Attribute | Value |
|---|---|
| Task | Task 03 — Operational Blueprint, Requirements and Decision Modelling |
| Scope of this report | Part 5 drafts (OPS-001, OPS-004 to OPS-008) and the OPS-009 update, with regression checks on the accepted Part 3 baseline (OPS-002, OPS-003; HRD-013) |
| Status | DRAFT — evidence for human assessment. Passing checks does not make any artefact VALIDATED or APPROVED (README §3). |
| Date | 2026-11-18 |
| Authorisation | AUTH-026 (GOV-001) |
| Prepared by | Claude Code (AI-assisted, for human review) |

## 1. What was validated

Automated, read-only structural and consistency checks, run from the session scratchpad outside the repository (CLAUDE.md §10). The separately governed Task 03 validator under `tools/task-03/` (HRD-012 condition 5) has **not** been developed, so these are interim checks only. Human judgement on business correctness is listed separately in section 6.

## 2. Files assessed

| File | Version / status | SHA-256 |
|---|---|---|
| `docs/operations/OPS-001-operational-blueprint.md` | 0.1.0 DRAFT (new) | `ac1e26213a20866212a72bb0a8f2350c11317c1d53627bc693fcc85804145361` |
| `docs/operations/OPS-002-operational-process-model.yaml` | 0.1.0 DRAFT, accepted HRD-013, unchanged | `2ef3c309da4d2e7190c9acc614290299b2853261bd49b9767ad48ed0638d9bf2` |
| `docs/operations/OPS-003-exception-and-review-pathways.yaml` | 0.1.0 DRAFT, accepted HRD-013, unchanged | `b45524c45c8abc73974be45c62dab04080bc7e645af577d12cc3a89fc7105a37` |
| `docs/operations/OPS-004-business-requirements.yaml` | 0.1.0 DRAFT (new) | `73b17c85cc78ce09cddb2c174299b4a2a258df9f83b6d5d93bd5f379a8880b69` |
| `docs/operations/OPS-005-business-rules.yaml` | 0.1.0 DRAFT (new) | `0b2a06af5b4819b53664245066eecbd5e1fe5809fe9e8a75354868c6841802a9` |
| `docs/operations/OPS-006-business-decision-model.yaml` | 0.1.0 DRAFT (new) | `b55a6cc9211cb3115c615b7e91805690fc6092176f7732fcfefe38521d81ee5b` |
| `docs/operations/OPS-007-operational-controls.yaml` | 0.1.0 DRAFT (new) | `342210a01c1131948eb5d1601ca881bf209b4b45bdb3c4ef857084e89abc1c68` |
| `docs/operations/OPS-008-task-03-traceability-matrix.md` | 0.1.0 DRAFT (new) | `dd35517a6b7f24b85643932188718df95eb76b5b6dea424d78fdbf79f5da74ba` |
| `docs/operations/OPS-009-task-03-register.yaml` | 0.2.0 DRAFT (updated; HRD-013 accepted 0.1.0) | `6e92273636722205370e4a44c950b2ecc8732a8816e0951e93f581cfe6b84060` |

GOV-001 gained AUTH-026 only in Part 5. Its earlier uncommitted entries AUTH-024, HRD-013 and AUTH-025 are unchanged; against commit `e24b7ba` the file has 145 added lines and none removed.

## 3. Scripts

| Script | SHA-256 | Role |
|---|---|---|
| `check_task03_part5.py` | `31b5f8a1a6c6c004a55807e42f9cd8d81e7abd2331295d23b624dfa0e83ff262` | Part 5 interim checks (this report) |
| `validate_task01.py` (version 1, unchanged) | `9c4992e3a3284fd78f73f7d4d3ff855283eb3f825a17a8baa5adbf3aa2b85188` | Task 01 regression |
| `validate_task02.py` (version 1, unchanged) | `2586d005edc6f34648d51a06f7213b20b6e160beee5b88288833cc77a505fd64` | Task 02 regression |
| `check_task03_part1.py` | `b753e5f51b817579ce1f959e12fd77cb4552976fb629f0e1bc5391677c39221f` | Part 1 stage check (point-in-time) |
| `check_task03_acceptance.py` | `ec472d2340d5fd35562879713c4151ddba35bc0b5443c8bb76931122864dfc4f` | HRD-013 acceptance stage check (point-in-time) |

The version 1 validators were removed from their original temporary folder by a cleanup between 2026-11-17 and 2026-11-18. They were reconstructed byte-identical from the session transcripts; the hashes above match the values recorded in `validation/task-02-validation-report.md` (Part 4 G-05; TRSK-007). All scripts were run with `python -B -E -P <script> <repository>`.

## 4. Results

### 4.1 Part 5 interim checks

**123 checks — PASS=123 FAIL=0** (final run, with this report present).

Coverage:

- **Structure:** YAML syntax; document headers; DRAFT 0.1.0 status; AUTH-026 and HRD-012 references.
- **Identifiers:** REQ, BR, BD and CTL unique and contiguous. Every cited identifier resolves to Task 01, Task 02, Task 03 or governance records, including SCP items, journey stages, process steps, OPS-003 keys and Part 4 finding keys.
- **Classes and status:** every requirement and rule has exactly one CLAUDE.md §7 class. None is a legal or regulatory requirement. Binding items cite an AIB, CON or SCP. Open rule questions list their unresolved parameters.
- **Two-way references:** requirement–rule, requirement–decision, requirement–control, rule–decision and decision–control references are consistent in both directions.
- **Decisions against ARC-004:**
  - BD-01 to BD-13 map one-to-one to DR-01 to DR-13;
  - authority, AI role and decision type equal ARC-004, with authorities PROPOSED;
  - BD-14 to BD-17 have no decision right and their authority is not established;
  - no AI role beyond NONE or ADVISORY.
- **Recording paths:** each modelled path exists in ARC-005, starts at the decision's capability and ends at decision audit (BC-10.02). Paths are not modelled exactly for DR-06, DR-07, DR-10, DR-11 and BD-14 to BD-17. Proposed paths are used only for those four decision rights and cite TDEC-008.
- **Roles:** every role cited as an ARC-004 accountable, responsible or decision-authority role matches ARC-004.
- **Controls:** every control has a valid status, nature and recording status, and addresses at least one risk, requirement, rule or decision. Every decision right has a control.
- **Content restrictions** (OPS-004 to OPS-009 and this report): no technology or product names, numeric thresholds or periods, compliance claims, APPROVED or VALIDATED status, grants of AI decision authority, or named regulations.
- **OPS-008:** every requirement, rule, decision and control is traced. Every KPI is assessed in §4, and the summary counts match the rows. The K-01 to K-09 handling is present.
- **OPS-001:** all 15 sections are present. Every count it quotes matches its source: the catalogue sizes, the rule and control status counts, the bank-policy requirement count, the modelled recording paths, the register ranges and the inherited-item count.
- **OPS-009:**
  - the new deliverables are CREATED_DRAFT and not baselined;
  - the accepted hashes for OPS-002 and OPS-003 are unchanged;
  - the register sequences are contiguous and all OPEN;
  - all 52 Part 4 findings are present, none closed, each non-A finding with its Part 5 handling.
- **Repository integrity:**
  - OPS-002 and OPS-003 hashes unchanged;
  - Task 01 and Task 02 artifacts, diagrams, README, CLAUDE.md, GOV-002, `tools/` and the earlier validation records unchanged;
  - GOV-001 only gained lines, and its additions since `e24b7ba` are AUTH-024, HRD-013, AUTH-025 and AUTH-026;
  - nothing staged; HEAD `e24b7ba`;
  - `docs/operations/` holds exactly the nine HRD-012 files;
  - no completion record;
  - this report's file hashes equal the current files.

### 4.2 Task 01 validator (version 1)

**87 checks — PASS=87 WARN=0 FAIL=0.**

### 4.3 Task 02 validator (version 1)

**137 checks — PASS=134 FAIL=3.** The three failures are the historical failures recorded in `validation/task-02-validation-report.md` Addendum J.2, unchanged:

```text
[FAIL] Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[FAIL] Task 01 artifacts unchanged since snapshot (README matches PCR-004 after-hash)
[FAIL] Only PCR-004 is APPLIED; all other PCRs PROPOSED
```

The second line also lists the files affected, as it did historically. No new failure.

### 4.4 Earlier-stage Task 03 scripts (point-in-time; expected failures)

These scripts check their own stage of work, so after Part 5 their stage-specific checks fail as expected. Their content checks on OPS-002 and OPS-003 still pass.

**Part 1 interim script: 60 checks — PASS=54 FAIL=6.** Each failure follows from an authorised Part 5 change:

| Failing check | Cause |
|---|---|
| docs/operations contains exactly the three Part 1 files | Six Part 5 files added (AUTH-026) |
| Header complete and DRAFT: OPS-009 | Script expects version 0.1.0; OPS-009 is 0.2.0 (AUTH-025, AUTH-026) |
| No new enterprise-wide prefix used (REQ/BR/BD/CTL reserved for Part 2) | Part 5 uses the HRD-012 prefixes, as authorised |
| Only GOV-001 modified and only docs/operations/ untracked | `validation/task-03-validation-report.md` added (AUTH-026) |
| GOV-001 adds exactly AUTH-024 | HRD-013, AUTH-025 and AUTH-026 added |
| AUTH sequence contiguous AUTH-001..AUTH-024 | AUTH-025 and AUTH-026 added |

An intermediate run of this script found one genuine issue: a compliance term in a new OPS-009 sentence. The sentence was reworded, and the Part 5 compliance check was extended to cover OPS-009.

**Acceptance check: 34 checks — PASS=25 FAIL=9.** Each failure follows from AUTH-026 or the OPS-009 0.2.0 update:

| Failing check | Cause |
|---|---|
| AUTH ids unique and sequential to AUTH-025 | AUTH-026 added |
| GOV-001: only HRD-013 and AUTH-025 added | AUTH-026 added |
| OPS-009: only the two version lines replaced, nothing else removed | OPS-001, OPS-004 to OPS-008 and supporting-record entries updated to their Part 5 status |
| OPS-009: every pre-existing entry preserved | Same cause (status values changed from NOT_STARTED) |
| OPS-009 version 0.1.1, status DRAFT, acceptance HRD-013 | Version is now 0.2.0 |
| AUTH-025 OPS-009 after-hash equals actual file | OPS-009 changed after AUTH-025, as AUTH-026 authorises |
| Task 01/02 artifacts, diagrams, README, CLAUDE.md, GOV-002, validation and tools unchanged | `validation/task-03-validation-report.md` added. Existing validation records are unchanged; the Part 5 check verifies them file by file. |
| Working tree: GOV-001 modified, docs/operations untracked, nothing staged | The same new validation report is untracked |
| No new files in docs/operations | Six Part 5 files added |

A separate structured comparison against the pre-acceptance copy of OPS-009 confirmed what changed. The only modified values are:
- the version fields;
- the status, version and part fields of the Part 5 deliverables;
- the two supporting-record notes.

Every other entry is unchanged or only appended to.

## 5. Issues found and fixed during drafting

| Issue | Treatment |
|---|---|
| OPS-007 `audit_path_summary` was not valid YAML | Restructured into `decision_rights` and `not_decision_rights` |
| 38 one-way cross-references between OPS-004 and OPS-007 | 35 back-references added; 3 links removed where a control did not govern the decision (CTL-027 to BD-10; CTL-031 to BD-03 and BD-06) |
| Negating sentences matched the technology, compliance and AI-authority patterns (four in OPS-005 to OPS-007, one in OPS-009) | Reworded; the patterns were not weakened |
| OPS-007 recording-status definition did not fit REL-053 to REL-063, which reach AI oversight, not decision audit | Definition widened accurately |
| OPS-008 §4 summary counts, the §6 no-control list and the OPS-001 §7 bank-policy count were wrong | Corrected; checks on every quoted count added |
| The checker did not recognise SCP items or journey stages (defined in BIZ-008 and the BIZ-006 Markdown) | Checker extended. This was a limitation of the check; no deliverable changed |
| A Part 1 coverage line accepted under HRD-013 describes the technology-term check | Excluded from that one check by exact text; the line is unchanged |

## 6. Not established by these checks (human judgement required)

- Whether each requirement, rule, decision and control is right for the bank (TDEC-006 to TDEC-009).
- Whether the KPI contribution assessment in OPS-008 §4 is correct (TDEC-009).
- Whether the decision points without decision rights need them (TDEC-007), and whether the proposed recording paths should be adopted (TDEC-008).
- Regulatory adequacy. No obligation is identified (OQ-002, OQ-017), and no compliance claim is made.
- Whether any statement implies an unconfirmed policy beyond what the patterns detect.
- The correctness of OPS-002 and OPS-003 beyond the accepted Part 4 limitations. The Part 4 corrections have not been made (D-06).

## 7. Limitations

- Interim checks only; the governed Task 03 validator is outstanding (HRD-012 condition 5).
- All scripts live in a temporary scratchpad and can be lost (TRSK-007). Only their hashes and results are recorded here.
- The checks were written by the same assistant that drafted the artefacts, so they are not independent.
- `docs/operations/` is not yet listed in the README or CLAUDE.md repository maps (TRSK-005).
- The Task 03 completion record is deferred until human assessment of Part 5.

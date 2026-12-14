# Task 04 — Validation Report

| Attribute | Value |
|---|---|
| Task | Task 04 — Enterprise and Solution Architecture |
| Scope of this report | DRAFT deliverables SAD-001 to SAD-007 (`docs/solution/`), PCR-034 (README.md, CLAUDE.md), HRD-017 and AUTH-030, with regression checks on Task 01 to Task 03 |
| Status | DRAFT — evidence for human review. Passing checks does not make any artefact VALIDATED or APPROVED (README §3). |
| Date | 2026-11-25 |
| Authorisation | AUTH-030 (GOV-001), decision HRD-017 |
| Prepared by | Claude Code (AI-assisted, for human review) |

## 1. What was validated

Automated, read-only structural and consistency checks, run from the session scratchpad outside the repository (CLAUDE.md §10). There is no governed Task 04 validator, so these are interim checks. They test structure, identifiers and cross-document consistency, **not** whether the architecture content is right for the bank; that needs human review (section 6).

## 2. Files assessed

| File | Version / status | SHA-256 |
|---|---|---|
| `docs/solution/SAD-001-architecture-requirements-assessment.md` | 0.1.0 DRAFT (new) | `385865259b92d8f5e4357b7501f640b4eeec0a795a79d1b2da3346256774d34d` |
| `docs/solution/SAD-002-enterprise-architecture-view.md` | 0.1.0 DRAFT (new) | `8c6f5d790c6a36c95239ffc8840ec4aaf58cd4907348faa64093ead990ce613b` |
| `docs/solution/SAD-003-solution-architecture-blueprint.md` | 0.1.0 DRAFT (new) | `ea42b19dfdf26e5dbb5fc8604f57786b11f71bb6b991c3f802abbf003fc89d6c` |
| `docs/solution/SAD-004-logical-building-block-catalogue.yaml` | 0.1.0 DRAFT (new) | `24536379934f058c5825566c8a262165f6a6610ca52a38c479b70971f0708b5d` |
| `docs/solution/SAD-005-integration-architecture-view.md` | 0.1.0 DRAFT (new) | `8e32523b9177d844cc505b21c0af5e7cdbf73365c04c6a525c4eb04abf28fc6a` |
| `docs/solution/SAD-006-integration-inventory.yaml` | 0.1.0 DRAFT (new) | `1003e6649c45d3ee4dcef807ce1b381bef9ad23449559c860f556c824a26d2e3` |
| `docs/solution/SAD-007-task-04-register.yaml` | 0.1.0 DRAFT (new) | `ff81bb6b39eb4b30e3a55c99cdb8a716573ebd373b6c81d1cecfb0301e0a4e9c` |
| `README.md` | PCR-034 applied | before `09007ea0…a624d8`, after `04333f2bfb50342dc209601d0a0a45c5dc4c5be7dbba52e95c046a6a0cb9cb7c` |
| `CLAUDE.md` | PCR-034 applied (§3, §11) | before `c9ef63d3…d32f`, after `86f955fed9296f0d245d0d5fd1cffd0dc93691f356c406203d09d83bbdcf9476` |
| `docs/governance/GOV-001-decision-and-baseline-log.yaml` | HRD-017, AUTH-030 added (+68 lines, 0 removed) | before `1d98c664…9f33`, after `e1c22fe81246774613f9da7e11381d5eb219e1cb69d19665b66c06da818405bd` |
| `docs/governance/GOV-002-proposed-change-register.yaml` | PCR-034 added (+26 lines, 0 removed) | before `3586e4d7…22ee`, after `52468506f4b692610c679ea47c25cfeac6b44cd75347f54804f7b441fea10b7f` |

The GOV-001 and GOV-002 after-hashes cannot be recorded inside those files; they are recorded here.

## 3. Scripts

| Script | SHA-256 | Role |
|---|---|---|
| `check_task04.py` | `95f954493fdba8b7640462de763d8627d8709ea223eb48313a50cb08a3de5fe9` | Task 04 interim checks (this report) |
| `validate_task01.py` (version 1, unchanged) | `9c4992e3a3284fd78f73f7d4d3ff855283eb3f825a17a8baa5adbf3aa2b85188` | Task 01 regression |
| `validate_task02.py` (version 1, unchanged) | `2586d005edc6f34648d51a06f7213b20b6e160beee5b88288833cc77a505fd64` | Task 02 regression |
| `check_task03_part5.py` | `31b5f8a1a6c6c004a55807e42f9cd8d81e7abd2331295d23b624dfa0e83ff262` | Task 03 Part 5 stage check (point-in-time) |

All scripts were run with `python -B -E -P <script> <repository>` from the session scratchpad. They are temporary and can be lost (as recorded for Task 03, TRSK-007); only their hashes and results are kept here.

## 4. Results

### 4.1 Task 04 interim checks

**76 checks — PASS=76 FAIL=0.**

Coverage:
- `docs/solution/` holds exactly SAD-001 to SAD-007. Each is DRAFT, version 0.1.0, under AUTH-030. SAD-004, SAD-006 and SAD-007 parse as YAML.
- **Baseline references.** Every cited baseline identifier in every SAD document exists in `docs/business`, `docs/architecture` or `docs/operations`. The check covers 31 identifier prefixes. Counted as distinct identifiers per document, the seven documents cite 1,581 in total (SAD-001 253, SAD-002 306, SAD-003 322, SAD-004 245, SAD-005 208, SAD-006 165, SAD-007 82). Process steps are checked against identifiers built from OPS-002. Every HRD, AUTH and PCR identifier cited exists in GOV-001 or GOV-002.
- **SAD-004 (building blocks):**
  - LBB-01 to LBB-16 are contiguous, the same set appears in SAD-003, and no undefined LBB is cited anywhere.
  - SOL-01 to SOL-19 are each anchored exactly once.
  - Each building block's business capabilities equal the ARC-007 `supports` set for its SOLs.
  - Layers LY-1 to LY-9 exist and agree with the building blocks.
- **SAD-007 (register):**
  - AD-1 to AD-13, EG-1 to EG-16 and IRK-01 to IRK-06 are contiguous.
  - Every AD, EG, VP and IRK reference cited in any SAD document is defined in SAD-007.
  - Every owning item for an AD or EG exists in the baseline.
- **SAD-006 (integration inventory):**
  - It holds exactly the 11 REL identifiers in 10 groups, and every `arc005` block equals ARC-005 on from, to, type, information and criticality.
  - SAD-004 and SAD-006 agree on the source building block of every REL.
- **SAD-005:** contains all 11 REL identifiers, IF-01 to IF-12, IRK-01 to IRK-06, F-01 to F-07, TC-01 to TC-07, IQ-01 to IQ-12 and CL-01 to CL-15.
- **Mermaid source checks** (SAD-002: 1 diagram; SAD-003: 8; SAD-005: 7):
  - subgraph and `end` balance;
  - `alt` and `end` balance;
  - declared participants;
  - defined classes;
  - balanced quotes;
  - no semicolons in sequence-diagram statements.
- **GOV-001:** HRD-001 to HRD-017 and AUTH-001 to AUTH-030 are contiguous. Earlier records are unchanged and no line was removed.
- **GOV-002:** PCR-034 is appended and earlier PCRs are unchanged. PCR-034's before and after hashes match README.md and CLAUDE.md.
- **README and CLAUDE.md:** README registers the new prefixes and the `docs/operations/` and `docs/solution/` trees; CLAUDE.md §3 and §11 name AUTH-030, SAD-001 and OPS-001.

**Checker defects found and fixed during the run.** No document changed because of these:
- PRC step identifiers (for example PRC-06.S02) were at first looked up as literal text. OPS-002 stores steps as `process_ref` plus `step`, so the checker now builds the identifiers from that structure.
- The ARC-007 field is `supports`, not `realises`.
- `participant` lines were miscounted as `par` blocks.

### 4.2 Task 01 validator (version 1, unchanged)

**87 checks — PASS=87 WARN=0 FAIL=0.**

### 4.3 Task 02 validator (version 1, unchanged)

**137 checks — PASS=133 FAIL=4.** Three failures are the historical failures recorded in `validation/task-02-validation-report.md` Addendum J.2, unchanged:

```
[FAIL] Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[FAIL] Task 01 artifacts unchanged since snapshot (README matches PCR-004 after-hash)
[FAIL] Only PCR-004 is APPLIED; all other PCRs PROPOSED
```

The second failure lists files that differ from the 2026-10-31 snapshot. README.md was already in that list before PCR-034.

**One new failure, caused by PCR-034:**

```
[FAIL] All Task 02 items, inherited open items and PCRs listed in completion record               ['PCR-034']
```

**What causes it.** The Task 02 validator requires every PCR in GOV-002 to be listed in `validation/task-02-completion-record.md`. HRD-012 condition 4 (Part 4 finding K-2) anticipated this: new PCRs would need "controlled listing … in the Task 2 completion record".

**Why it is not fixed here.** Adding PCR-034 to the Task 02 completion record changes a Task 02 artefact, which AUTH-030 does not authorise. The failure is therefore reported, not fixed. **A human decision is needed:** either authorise the controlled listing of PCR-034 in the Task 02 completion record, or accept the failure as a documented limitation.

### 4.4 Task 03 Part 5 stage check (point-in-time; expected failures)

**123 checks — PASS=120 FAIL=3.** Every failure is expected, because this check is pinned to the Task 03 Part 5 stage:

| Failing check | Cause |
|---|---|
| README, CLAUDE.md, GOV-002 and other files unchanged | CLAUDE.md changed by PCR-034 (AUTH-030) |
| GOV-001 additions are AUTH-024, HRD-013, AUTH-025 and AUTH-026 only | HRD-014 to HRD-017 and AUTH-027 to AUTH-030 have been added since |
| Nothing staged; HEAD e24b7ba | HEAD has moved through the authorised commits 8628d3f and 15f36fc |

Its content checks on OPS-001 to OPS-009 still pass, so no Task 03 deliverable changed.

## 5. Corrections applied when the analyses became documents

Each document lists the corrections it carries, in its closing section. Briefly:
- **SAD-001 and SAD-002:**
  - AD-1 AI-assisted SOL list (Task 4.3 QR-01)
  - XC-08 owner STK-011 (QR-02)
  - CON-005 covers identity verification providers only (QR-03)
  - DEC-006 for AI-004 (QR-04)
  - XC existence labels (Task 4.4 IQ-11)
  - REL-074 and REL-075 drawn as W dependencies (TC-02)
- **SAD-003:** IQ-03, IQ-04, IQ-06, IQ-09 and IQ-11/TC-03, plus information directions aligned with SAD-005 §8.
- **SAD-005:** the reconciliation corrections F-01 to F-07, the final corrections TC-01 to TC-07, and IQ-10 to IQ-12 with CL-12 to CL-15.

No baseline identifier, classification or decision was changed by any of these.

## 6. Not established by these checks (human judgement required)

- Whether the logical architecture is right for the bank. This includes the building-block grouping and LBB-16 (VP-14), which are proposed.
- Items awaiting human confirmation (SAD-007 `awaiting_human_confirmation`):
  - the XC existence labels (IQ-11);
  - the E14 "held at VS-07" citation (CL-09);
  - LBB-16.
- Whether any external capability exists, and its interfaces (EG-2; DEP-003, DEP-004, OQ-007, OQ-016).
- Every open decision in SAD-007, notably DEC-005 (AD-4), OQ-104 (AD-5), DEC-007 (AD-1), DEC-011 (AD-2) and DEC-012 (AD-6).
- Regulatory adequacy. No obligation has been identified (OQ-002, OQ-017), and no compliance claim is made.
- **Mermaid rendering.** No renderer was available, so the diagrams passed source-level checks only.

## 7. Limitations

- Interim checks only. There is no governed Task 04 validator.
- The checks and the documents were produced by the same assistant, so the checks are not independent.
- Scripts live in a temporary scratchpad (as for Task 03, TRSK-007).
- SAD-001, SAD-002 and SAD-005 were transcribed from working analyses that existed only in the session conversation. Their content was checked for identifier integrity and cross-document consistency, not compared line by line against the conversation text.
- The Task 4.3 "reconciliation version" referred to in the Task 4.4 instructions never existed; SAD-003 is based on the original Task 4.3 blueprint plus the corrections listed.
- The meaning of "Task_4_part_5" has not been confirmed (HRD-017 naming note).
- The new Task 02 validator failure (section 4.3) remains open pending a human decision.
- CLAUDE.md §12 (unresolved items) is stale but outside PCR-034's scope.

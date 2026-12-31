# Task 06 — Validation Report

| Attribute | Value |
|---|---|
| Task | Task 06 — Structured Specifications and UISpec Contract |
| Scope of this report | DRAFT deliverables SAD-011 and SAD-012 (`docs/solution/`), and the HRD-022 and AUTH-035 entries in GOV-001 |
| Status | DRAFT — evidence for human review. Passing checks does not make any artefact VALIDATED or APPROVED (README §3). |
| Date | 2026-11-30 |
| Authorisation | AUTH-035 (GOV-001), decision HRD-022; analysis under AUTH-034 (HRD-021) |
| Baseline | `main` at `4e9a21f` |
| Prepared by | Claude Code (AI-assisted, for human review) |

## 1. What was validated

Read-only structural, identifier and consistency checks, run from the session temp directory outside the repository (CLAUDE.md §10). There is no governed Task 06 validator; validators are Task 08 work and not authorised. These checks test structure, identifiers and integrity, **not** whether the specifications are right for the bank. That needs human review (section 6).

## 2. Files assessed

| File | Version / status | SHA-256 |
|---|---|---|
| `docs/solution/SAD-011-structured-specifications-and-uispec-contract.md` | 0.1.0 DRAFT (new) | `7d55ea9b6c82d013f415a4bfec9a78169142a68bb6f09c09f6c8bd6e06272f27` |
| `docs/solution/SAD-012-specification-and-uispec-catalogue.yaml` | 0.1.0 DRAFT (new) | `fd30c7c5befa05c936085b505cebe5c66f3a8eb444b98bc616614b319f4faed2` |
| `docs/governance/GOV-001-decision-and-baseline-log.yaml` | HRD-022 and AUTH-035 added | before `01ae7438a6074d44b46264087059725596c130fc981b08a66ef77a237ca1ca29` (includes the uncommitted HRD-021 / AUTH-034), after `d26952c4c243bff7b21110813bdb1e74977d392bcce2ea734a5e812a31e48be2` |
| `validation/task-06-validation-report.md` | This file (new) | Not self-hashed |

## 3. Results

| # | Check | Result | Evidence |
|---|---|---|---|
| V-01 | Every ID cited in SAD-012 (BR, BD, DR, REQ, CTL, INF, AI, AIB, PRC step, REL, DEC, TDEC, OQ, TOQ, DEP, ASM, STK, KPI) exists in `docs/business`, `docs/architecture`, `docs/operations` or `docs/solution` | PASS | 276 distinct IDs checked; 0 missing |
| V-02 | Same check for SAD-011, also covering LBB, VS, ACT, LOCAL-Q, HRD and AUTH | PASS with 1 expected false positive | 180 distinct IDs; one reported missing, `ACT-90`, which is the document-local label T6-ACT-90 and not a baseline ACT ID |
| V-03 | SAD-012 structure: no tabs, balanced quotes and brackets, every flow-mapping segment keyed | PASS after one fix | First run flagged line 39 (`source: BIZ-001, BIZ-004` unquoted in a flow mapping); corrected to a quoted string and re-run with 0 issues |
| V-04 | Full YAML parse of SAD-012 | **NOT RUN** | No YAML parser is installed (`ModuleNotFoundError: No module named 'yaml'`) and installing dependencies is not authorised (AUTH-034). V-03 is a heuristic substitute only. |
| V-05 | Coverage: BR-001 to 036, DR-01 to 13, H01 to H10 referenced in SAD-012 | PASS | 0 unreferenced |
| V-06 | Coverage: REQ-001 to 045 and CTL-001 to 033 | 4 not referenced; recorded | REQ-011, REQ-043, CTL-015, CTL-030 (and INF-14) recorded as T6-OI-12, with reasons |
| V-07 | View readiness counts in SAD-011 match SAD-012 | PASS after one fix | SAD-012: 21 PARTIAL, 4 BLOCKED. The SAD-011 first draft said 20 / 5; corrected. |
| V-08 | Applicant views T6-UV-01 to 06 bind none of INF-08 to 11 or INF-16 (T6-VC-11) | PASS | Bound: INF-01, 02, 03, 04, 15, 19 |
| V-09 | Views whose OPS-003 / OPS-006 AI role is NONE have no AI block | PASS (manual review) | T6-UV-01, 02, 07, 10, 13, 19 to 24 have `ai: []` |
| V-10 | No view uses a prohibited action (T6-ACT-90 to 95) | PASS (manual review) | Prohibited kinds appear only in `action_vocabulary.prohibited` |
| V-11 | Decision outcomes quoted from SAD-010 §8.2 (OPS-006) | PASS (manual review) | BD-14 kept as NOT_ESTABLISHED; no outcome added |
| V-12 | Repository integrity against `4e9a21f` | PASS | `git status`: GOV-001 modified (+92 lines, 0 removed: HRD-021 and AUTH-034 from the earlier session plus HRD-022 and AUTH-035); SAD-011, SAD-012 and this report new. No other file changed. |
| V-13 | No technology, schema language, vendor, model or protocol selected | PASS (manual review) | Schema language left D (T6-OI-09) |

Manual-review checks were made by the authoring agent and are not independent.

## 4. Fixes made during validation

1. SAD-012 line 39: unquoted list in a flow mapping, now quoted (V-03).
2. SAD-012 `excluded_from_views`: section reference corrected from SAD-001 §6 to §9.
3. SAD-012: added T6-OI-12 for the items found by V-06.
4. SAD-011 §1 and §8: readiness counts corrected (V-07).

## 5. Limitations

- No full YAML parse (V-04).
- OPS-005, OPS-006, BIZ-004 and BIZ-007 were used through SAD-010 quotations. Their IDs were verified to exist, but statements were not re-compared field by field.
- The check that each ID exists does not show that the ID is used with the right meaning. That needs human review.
- No independent review has been done.

## 6. Human review required

| Item | Suggested reviewer (proposed) |
|---|---|
| Contract invariants T6-INV-01 to 17, especially the P extensions T6-INV-05, 08 and 09 | STK-010, STK-002, STK-008 |
| View catalogue and audiences | STK-002, STK-006 |
| Screening and escalation views (T6-UV-12, 13) and the AI-004 conflict | STK-008 |
| Masking and privacy (T6-INV-17, T6-OI-03) | STK-012 |
| Fit with the logical architecture and Task 07 handover | STK-014 |
| Governance: CLAUDE.md §3 and §11 and README §2 and §5 updates; prefix PCR (T6-OI-08); commit decision | Project reviewer |

## 7. Outcome

Task 06 DRAFT deliverables were created under AUTH-035. No content is accepted, validated or approved. Nothing has been staged, committed or pushed. **Task 07 is not authorised. Work stops here pending human review.**

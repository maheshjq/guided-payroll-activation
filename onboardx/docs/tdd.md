# OnboardX backend: test-driven development record

The backend was built test-first, one module group at a time, and the history on `sprint/01-backend` keeps every red, green and refactor step as its own commit. This document describes the approach and walks through AC-06 risk-band coverage as a worked example with the real commit hashes.

## Approach

Each module group followed the same three steps.

1. Red. Write the tests for the behaviour in the spec, run `pytest`, see them fail, and commit with a `test(red): ...` message. Most red commits fail at collection because the module does not exist yet, which is the strongest form of red.
2. Green. Write the smallest implementation that makes the tests pass, run the full suite, and commit with `feat(green): ...`.
3. Refactor. Tidy duplication or test weaknesses with the suite green, and commit with `refactor: ...`.

The groups were built bottom-up along the layers, so each layer was tested before anything depended on it: pure domain rules first, then infra and the schema, then repositories, then services and controllers through the HTTP contract.

| Step | Red | Green | Refactor |
| :-- | :-- | :-- | :-- |
| Lifecycle, errors, lead validation | `32a42a1` | `d70bc00` | |
| Checklist and classifier stub | `accd9c6` | `3d06533` | |
| Screening and risk rules | `d2cd108` | `208ab79` | `624c4b3` |
| Decision procedure and reports | `00782f8` | `92657ee` | `624c4b3` |
| Infra, migrations, PII masking | `1cbca97` | `b089165` | |
| Repositories and storage rules | `2610e7c` | `45344fd` | |
| API acceptance tests AC-01 to AC-10 | `a3e40a1` | `becbf39` | `59d4221` |
| Demo seed and fixtures | `da020af` | `07a2faf` | |

Two deviations are recorded honestly. First, commit `2a7370d` adds architecture guard tests (import-linter, float scan, controller boundary, approved-case sweep) after the code they guard, so they passed on arrival. To confirm they can fail, a float literal and an infra import were temporarily added to `domain/reports.py`; three guard tests failed, and the change was reverted without a commit. Second, the green commit `b089165` also corrects one test from the red commit `1cbca97`: `group_concat` needed `ORDER BY i.position` to read checklist items in seeded order. The test's expectation did not change, only the query.

## Worked example: AC-06 risk-band branch coverage

AC-06 requires integer scoring under RISK-v1 and three bands: score at or below 30 is LOW, at or below 55 is MEDIUM, and above 55 is HIGH. The spec gives three examples (25 LOW, 55 MEDIUM, 70 HIGH) and a boundary pair (30 LOW, 31 MEDIUM).

### Red, unit level: `d2cd108`

`tests/unit/test_risk_rules.py` was written before `domain/risk_rules.py` existed. It covers every branch of `band_for` and the factor lookups:

- `test_ac06_1_salaried_metro_scores_25_low`: age 30 (5), 3L_TO_10L (10), SALARIED (5), DOMESTIC_METRO (5) gives 25 and LOW, and the breakdown per factor.
- `test_ac06_2_score_55_is_medium_boundary`: age 22 (15), BELOW_3L (15), SELF_EMPLOYED (15), DOMESTIC_NON_METRO (10) gives 55, the upper edge of MEDIUM.
- `test_ac06_3_cash_intensive_high_risk_scores_70_high`: 5 + 15 + 30 + 20 gives 70 and HIGH.
- `test_ac06_4_band_boundaries`, parametrised over 0, 30, 31, 55, 56 and 200, so each side of both thresholds is exercised.
- Supporting cases: non-integer scores raise `TypeError`, whole-year age around a birthday and on 29 February, every age bucket edge (17, 18, 25, 26, 60, 61), under-18 ineligibility, and float or boolean thresholds rejected by `validate_rule_values`.

Running `pytest tests/unit` at this commit stopped at collection with `ModuleNotFoundError` for `onboardx.domain.risk_rules`.

### Green, unit level: `208ab79`

`domain/risk_rules.py` added `RISK_V1`, `age_in_years`, `age_bucket`, `band_for`, `assess`, `ensure_editable` and `validate_rule_values`. `band_for` is two integer comparisons, `score <= low_max` then `score <= medium_max`, after an integer type check. All 99 unit tests passed.

### Refactor: `624c4b3`

`validate_rule_values` and the other validators built their `details.fields` dictionaries by hand. The refactor moved that into `ValidationError.for_fields` and added a test for it. The AC-06 tests stayed green throughout.

### Red, API level: `a3e40a1`

`tests/ac/test_ac06_risk_classification.py` drives the same examples through `POST /api/leads`, uploads and `POST /api/cases/{id}/submit`, then checks the `risk` block of the case object and the decision step's routing (`RISK_BAND_MEDIUM` and `RISK_BAND_HIGH` send the case to MANUAL_REVIEW). RISK-v1 points are all multiples of five, so a score of exactly 31 cannot occur under RISK-v1. `test_ac06_4_score_30_is_low_and_31_is_medium` therefore reaches 30 under RISK-v1 (STUDENT instead of SALARIED), then publishes RISK-v2 with 3L_TO_10L at 11 points through the admin API and reaches 31, MEDIUM, under RISK-v2. The same mechanism covers AC-06.6 (earlier cases keep RISK-v1) and AC-06.5 (editing RISK-v1 returns 409 `RULE_VERSION_IMMUTABLE`). At this commit the whole `tests/ac` package failed at collection because `onboardx.main` did not exist.

### Green, API level: `becbf39`

`services/submission.py` loads the active rule version, calls `assess`, inserts the classification, sets the band and moves the case to CLASSIFIED, and the decision step routes it. All 250 tests passed.

### Storage-level guard: `2610e7c` and `b089165`

`tests/architecture/test_band_override_required.py` (red in `2610e7c`) shows that the band on a case cannot change without a matching override audit row, and that a classification is recorded once per case. The triggers that make it pass arrived in `b089165` and the repositories in `45344fd`.

### Coverage result

`domain/risk_rules.py` has 77 statements and 28 branches; the only uncovered line is one error branch in `validate_rule_values` (a points table that is not a mapping). Every branch of `band_for` and `age_bucket` is covered.

## Running the tests

```bash
cd onboardx/backend
.venv/bin/python -m pytest --cov=onboardx --cov-report=xml:coverage.xml --cov-report=term
.venv/bin/lint-imports
```

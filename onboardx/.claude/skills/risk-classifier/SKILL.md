---
name: risk-classifier
description: Compute an OnboardX RISK-v1 score and band by hand from age, income band, occupation and geography, and check a test's expected band. Use when writing or reviewing AC-06 tests or debugging a classification.
---

# Risk classifier (RISK-v1)

Source: `specs/classification_spec.md`. All values are integers (NFR-01).

## Procedure

1. Age in whole years at the classification date: years between date_of_birth and that date, minus one if the birthday has not yet occurred that year. Under 18 means ineligible: REJECTED with AGE_BELOW_MINIMUM; stop.
2. Look up points:
   - Age: 18 to 25 = 15; 26 to 60 = 5; 61 and over = 10.
   - Income: BELOW_3L 15; 3L_TO_10L 10; 10L_TO_25L 5; ABOVE_25L 15.
   - Occupation: SALARIED 5; RETIRED 5; STUDENT 10; SELF_EMPLOYED 15; CASH_INTENSIVE_BUSINESS 30.
   - Geography: DOMESTIC_METRO 5; DOMESTIC_NON_METRO 10; DOMESTIC_HIGH_RISK 20; FATF_GREY_LIST 30; FATF_BLACK_LIST 60.
3. Score = sum of the four points.
4. Band: score <= 30 (low_max) is LOW; score <= 55 (medium_max) is MEDIUM; otherwise HIGH. Boundaries are inclusive.
5. Compare with the test's expected score and band. If a test uses a newer published version, read its low_max, medium_max and points from the rule_versions fixture instead.

## Worked checks

| AC | Inputs | Points | Score | Band |
| :-- | :-- | :-- | :-- | :-- |
| AC-06.1 | 30, 3L_TO_10L, SALARIED, DOMESTIC_METRO | 5+10+5+5 | 25 | LOW |
| AC-06.2 | 22, BELOW_3L, SELF_EMPLOYED, DOMESTIC_NON_METRO | 15+15+15+10 | 55 | MEDIUM |
| AC-06.3 | 40, ABOVE_25L, CASH_INTENSIVE_BUSINESS, DOMESTIC_HIGH_RISK | 5+15+30+20 | 70 | HIGH |
| AC-06.4 | score 30 / 31 | n/a | 30 / 31 | LOW / MEDIUM |

The minimum possible score is 20 (LOW) and FATF_BLACK_LIST alone (60) always gives HIGH.

## Red flags

Any `float`, `/` without `//`, `round()` or percentage threshold in the rule engine breaks NFR-01. A classification record without `rule_version` breaks AC-06.6.

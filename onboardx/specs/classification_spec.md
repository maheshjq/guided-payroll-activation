# Feature spec: Risk-band classification

Covers AC-06, NFR-01 and part of NFR-08. Parent: `app_spec.md`.

## Rule engine

A rule version holds integer points per factor and two integer thresholds. Rule versions have status DRAFT or PUBLISHED. A draft may be edited; publishing makes it immutable, and any attempt to change a published version raises `PublishedRuleImmutableError` (HTTP 409, code `RULE_VERSION_IMMUTABLE`). The active version is the most recently published one. Each classification records the rule version it used.

Seed version `RISK-v1` (published by migration):

| Factor | Value | Points |
| :-- | :-- | :-- |
| Age | 18 to 25 | 15 |
| Age | 26 to 60 | 5 |
| Age | 61 and over | 10 |
| Income band | BELOW_3L | 15 |
| Income band | 3L_TO_10L | 10 |
| Income band | 10L_TO_25L | 5 |
| Income band | ABOVE_25L | 15 |
| Occupation | SALARIED | 5 |
| Occupation | RETIRED | 5 |
| Occupation | STUDENT | 10 |
| Occupation | SELF_EMPLOYED | 15 |
| Occupation | CASH_INTENSIVE_BUSINESS | 30 |
| Geography | DOMESTIC_METRO | 5 |
| Geography | DOMESTIC_NON_METRO | 10 |
| Geography | DOMESTIC_HIGH_RISK | 20 |
| Geography | FATF_GREY_LIST | 30 |
| Geography | FATF_BLACK_LIST | 60 |

Band: score at or below `low_max` (30) is LOW; at or below `medium_max` (55) is MEDIUM; above is HIGH. Age is computed in whole years at the classification date. A prospect under 18 is ineligible: the case goes to REJECTED with reason `AGE_BELOW_MINIMUM`.

All points, thresholds and scores are integers. No floating-point type appears in the rule engine (NFR-01).

## Re-assignment

Only a compliance officer may change a case's risk band, and only through an override that inserts an audit record (actor, previous band, new band, reason code, comment, timestamp). A band change without that record must be impossible (NFR-08).

## Acceptance criteria

- AC-06.1 Given age 30, 3L_TO_10L, SALARIED, DOMESTIC_METRO, then score 25 and band LOW under RISK-v1.
- AC-06.2 Given age 22, BELOW_3L, SELF_EMPLOYED, DOMESTIC_NON_METRO, then score 55 and band MEDIUM (boundary).
- AC-06.3 Given age 40, ABOVE_25L, CASH_INTENSIVE_BUSINESS, DOMESTIC_HIGH_RISK, then score 70 and band HIGH.
- AC-06.4 Given score 30 exactly, then band LOW; given 31, then MEDIUM.
- AC-06.5 Given a published rule version, when an admin tries to edit it, then the response is 409 RULE_VERSION_IMMUTABLE and the stored version is unchanged.
- AC-06.6 Given a new version published, then later classifications use it and earlier cases keep their recorded version.

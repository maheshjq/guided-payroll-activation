# Feature spec: Lead capture

Covers AC-01. Parent: `app_spec.md`.

## Behaviour

A prospect registers a lead with: full_name, email, phone, date_of_birth (ISO date), product (SAVINGS, CURRENT or NRE), income_band, occupation_category and geography. The system creates a case in INITIATED state, assigns a `case_id` of the form `OBX-` plus six digits (sequential, zero-padded, for example `OBX-000001`), issues a case-scoped prospect token, records the first timeline event and returns the product checklist.

Allowed values:

- income_band: BELOW_3L, 3L_TO_10L, 10L_TO_25L, ABOVE_25L
- occupation_category: SALARIED, SELF_EMPLOYED, STUDENT, RETIRED, CASH_INTENSIVE_BUSINESS
- geography: DOMESTIC_METRO, DOMESTIC_NON_METRO, DOMESTIC_HIGH_RISK, FATF_GREY_LIST, FATF_BLACK_LIST

Validation: name 2 to 100 characters; email must contain one `@` and a dot in the domain; phone 10 to 15 digits with optional leading `+`; date_of_birth in the past. Invalid input returns 422 and creates no case.

## Acceptance criteria

- AC-01.1 Given valid lead details for SAVINGS, when the prospect registers, then a case is created in INITIATED with a case_id matching `^OBX-\d{6}$` and the SAVINGS checklist is returned.
- AC-01.2 Given two registrations, when both succeed, then their case_ids differ.
- AC-01.3 Given an unknown product, when the prospect registers, then the response is 422 and no case is created.
- AC-01.4 Given a registered lead, when the prospect uses the returned token, then they can read only their own case (another case returns 403).

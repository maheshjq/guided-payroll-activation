# CLAUDE.md: domain/

Pure logic: case states and transitions, risk scoring (RISK-v1), screening match rule, checklist satisfaction, classifier stub table, decision step, value objects and domain exceptions.

- No I/O, no framework imports, no imports from `api`, `services`, `repositories` or `infra` (import-linter contract).
- Integers only. No `float` and no decimal literals (NFR-01); hook `float-guard.sh` blocks them. Confidence is basis points 0 to 10000; band thresholds are inclusive (`score <= low_max`).
- Functions take explicit inputs, including the classification date, so tests are deterministic.
- Check expected results with the skills `risk-classifier`, `watchlist-matcher`, `checklist-resolver`, `document-classifier-stub`.

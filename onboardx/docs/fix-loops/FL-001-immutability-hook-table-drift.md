# FL-001: Immutability hook did not protect four append-only tables

- Date: 2026-12-31
- Detected by: supervising session (reviewer role), while integrating sprint 01 (backend) with sprint 02 (substrate)
- Branch: `sprint/04-hook-gap-fix`, merged with `--no-ff`
- Rules involved: NFR-02 (append-only records), NFR-05 (append-only migrations)

## 1. Detect

The substrate agent wrote `.claude/hooks/rules-immutability-check.sh` before the backend schema existed, and its report warned that the table names were guesses. After merging both branches, the reviewer compared the hook's static table list with the tables that carry `BEFORE UPDATE` and `BEFORE DELETE` triggers in `backend/migrations/*.sql`.

Missing from the hook: `risk_classifications`, `queries`, `accounts`, `checklist_items`. The hook also listed names that do not exist in the schema (`screenings`, `decision_records`, `override_audit`, `band_overrides`, `watchlist`).

## 2. Reproduce

```text
risk_classifications exit=0   (expected 2: should be blocked)
queries exit=0
accounts exit=0
checklist_items exit=0
documents exit=2              (control: blocked as expected)
```

An agent could therefore run `UPDATE risk_classifications ...` through Bash, which is exactly the "risk-band reassignment without an audit record" failure the brief warns about. The database trigger would still abort the statement, so data stayed safe, but the guardrail that should stop the agent before it tries was missing.

## 3. Fix

Environment first: the cause was not the hook logic but a stale copy of the schema inside the hook. The fix removes the copy. The hook now derives the protected tables from the migration triggers at run time, excluding `cases` and `rule_versions`, whose triggers guard only terminal cases and published versions. `schema_migrations` stays protected explicitly.

## 4. Validate

Five new cases in `.claude/hooks/tests/run-hook-tests.sh` (four blocked tables and one allowed `UPDATE cases`). Result: 33 passed, 0 failed, with jq and with the python3 fallback.

## 5. Deposit

Recorded as KD-001 in `docs/knowledge-deposits.md`: guardrails must read their facts from the source of truth, not copy them.

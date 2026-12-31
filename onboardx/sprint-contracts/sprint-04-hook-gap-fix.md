# Sprint 04 contract: immutability hook gap (fix loop FL-001)

- Goal: make the immutability hook protect every append-only table in the real schema.
- Branch: `sprint/04-hook-gap-fix`; base: `claude/capstone-bc-019-onboardx`.
- Owner: supervising session (implementer role).
- Done when: the hook blocks UPDATE and DELETE on every table with an append-only trigger; hook tests pass with and without jq.
- Evaluator check: run `.claude/hooks/tests/run-hook-tests.sh`.
- Result: met, 33 of 33. Trace: `docs/fix-loops/FL-001-immutability-hook-table-drift.md`.

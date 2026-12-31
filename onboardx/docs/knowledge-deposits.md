# Knowledge deposits

Recurring mistakes, and where each lesson was encoded back into rules, hooks, skills or agents so it cannot recur silently.

| ID | Mistake | Encoded into | Evidence |
| :-- | :-- | :-- | :-- |
| KD-001 | A guardrail held its own copy of the schema (table names) and drifted from it, leaving four append-only tables unguarded | `.claude/hooks/rules-immutability-check.sh` now derives tables from migration triggers; five hook tests added | `docs/fix-loops/FL-001-immutability-hook-table-drift.md` |

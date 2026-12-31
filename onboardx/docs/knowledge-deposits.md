# Knowledge deposits

Recurring mistakes, and where each lesson was encoded back into rules, hooks, skills or agents so it cannot recur silently.

| ID | Mistake | Encoded into | Evidence |
| :-- | :-- | :-- | :-- |
| KD-001 | A guardrail held its own copy of the schema (table names) and drifted from it, leaving four append-only tables unguarded | `.claude/hooks/rules-immutability-check.sh` now derives tables from migration triggers; five hook tests added | `docs/fix-loops/FL-001-immutability-hook-table-drift.md` |
| KD-002 | Isolated agent worktrees start from the default branch, not the session's branch, so an agent may not see the specs it must follow | Every agent prompt starts with an explicit `git checkout -b <sprint> <integration-branch>` and a file-presence check; sprint contract template carries a "Base branch" line | `docs/debugging/PM-001-agent-worktree-base.md` |

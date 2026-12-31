# Knowledge deposits

Recurring mistakes, and where each lesson was encoded back into rules, hooks, skills or agents so it cannot recur silently.

| ID | Mistake | Encoded into | Evidence |
| :-- | :-- | :-- | :-- |
| KD-001 | A guardrail held its own copy of the schema (table names) and drifted from it, leaving four append-only tables unguarded | `.claude/hooks/rules-immutability-check.sh` now derives tables from migration triggers; five hook tests added | `docs/fix-loops/FL-001-immutability-hook-table-drift.md` |
| KD-002 | Isolated agent worktrees start from the default branch, not the session's branch, so an agent may not see the specs it must follow | Every agent prompt starts with an explicit `git checkout -b <sprint> <integration-branch>` and a file-presence check; sprint contract template carries a "Base branch" line | `docs/debugging/PM-001-agent-worktree-base.md` |
| KD-003 | A generator reported all tests green, but only because its own virtualenv had an editable install that CI never performs | Architecture test sets `PYTHONPATH`; CI installs the package; reviewer agent must re-run from a clean environment before approving | `docs/fix-loops/FL-002-fresh-install-import-linter.md` |
| KD-004 | The Playwright MCP browser could not start as root although the Playwright suite passed | `.mcp.json` passes `--no-sandbox` | `docs/debugging/PM-002-playwright-mcp-root-sandbox.md` |
| KD-005 | A headless reviewer could not write its report because a path-pattern write rule in `dontAsk` mode did not match | Headless report runs use `acceptEdits` with Bash disallowed; the review file records who saved it | `docs/debugging/PM-002-playwright-mcp-root-sandbox.md`, `specs/reviews/sprint-03-review.md` |

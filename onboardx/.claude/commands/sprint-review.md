---
description: Review the current sprint against its contract (harness base command, local stand-in) and write specs/reviews/.
argument-hint: <NN-name>
allowed-tools: Read, Grep, Glob, Write, Bash(python -m pytest:*), Bash(lint-imports:*), Bash(npm test:*), Bash(npx playwright test:*), Bash(git diff:*), Bash(git log:*)
---

Review sprint `$ARGUMENTS`.

1. Read `sprint-contracts/sprint-$ARGUMENTS.md`.
2. Use the reviewer agent to run every reviewer check, including the Playwright MCP UI walk where a frontend exists.
3. Use the security-reviewer agent on `git diff` against the integration branch.
4. Run `/ac-coverage`.
5. Write `specs/reviews/sprint-$ARGUMENTS-review.md` with verdict, evidence table and prioritised required changes.

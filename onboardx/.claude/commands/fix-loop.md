---
description: Self-healing fix loop - detect a failure, reproduce it, fix, validate and record under docs/fix-loops/.
argument-hint: [test id or failing command]
allowed-tools: Read, Grep, Glob, Write, Edit, Bash(python -m pytest:*), Bash(lint-imports:*), Bash(npm test:*), Bash(npx playwright test:*), Bash(git diff:*), Bash(date:*)
---

Run at most three iterations.

1. Detect: run `$ARGUMENTS` if given, else `cd backend && python -m pytest -q -x` then `lint-imports`. Capture the first failure.
2. Reproduce: re-run only that test and confirm it fails the same way.
3. Diagnose: read the spec the test cites (AC-NN) and decide whether code or test is wrong. The spec wins; never weaken a test to match code.
4. Fix: smallest change in the right layer, using the implementer conventions. Never edit specs or applied migrations.
5. Validate: re-run the failing test, then the full suite and `lint-imports`.
6. Record: write `docs/fix-loops/<YYYY-MM-DD>-<slug>.md` with failure, root cause, spec reference, fix, files changed, validation output summary and iteration count.

If three iterations fail, stop and record the loop as unresolved with the open question.

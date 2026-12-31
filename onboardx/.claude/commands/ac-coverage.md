---
description: List every AC-NN in specs/ and the tests tagged with it; flag ACs with no test.
allowed-tools: Read, Grep, Glob, Bash(grep:*), Bash(sort:*)
---

1. Collect AC identifiers: `grep -rhoE "AC-[0-9]{2}(\.[0-9]+)?" specs/*.md | sort -u`.
2. For each AC-NN (and each sub-criterion AC-NN.M), find tests:
   - Python: `grep -rnE "ac\(\"AC-NN|test_acNN" backend/tests`
   - Vitest and Playwright: `grep -rnE "(it|test)\([\"'\`]AC-NN" frontend`
3. Print a table: AC, spec file, test files and test names, status (COVERED or MISSING).
4. End with counts: total ACs, covered, missing. A sub-criterion counts as covered when a test names it (`test_ac06_2_...`) or its parent marker plus a docstring cites it.

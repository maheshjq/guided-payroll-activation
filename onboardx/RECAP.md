# OnboardX capstone recap (learning and tracing log)

This file records, in order, what was done to deliver capstone BC-AINE-019 (OnboardX) and why. It is for the learner's own study and for tracing; it is not a capstone deliverable.

## 0. Starting point

- Source brief: `docs/learning/capstone-projects/AI Native Engineer Capstone - BC-019 OnboardX.md`, on branch `spike/capstone_proj_selection_v1` (it is not on main).
- Branch: `claude/capstone-bc-019-onboardx`, cut from `origin/main` at `9cc8cbd`.
- Location: everything lives in `onboardx/` so the existing payroll content stays untouched. It can be moved to its own repository later.
- Stack chosen: Python 3.13 with FastAPI and SQLite for the backend; React with TypeScript and Vite for the frontend; pytest, pytest-cov, import-linter, Vitest and Playwright for tests. The brief says the stack does not affect marks; this one matches the repository's existing `raa-demo/` and `tech-stack.md`.

## Log

### Step 1. Read the brief and check the environment

- Read the full BC-019 brief. Ten functional ACs, eight NFRs, and section 7 lists what earns marks: specs (40), business understanding (20), architecture (8), implementation (26), CI/CD (6).
- Checked the tools: Python 3.13, Node 22, Claude Code 2.1.358, Chromium for Playwright, and package registries are reachable.
- Searched the Anthropic plugin directory for the required "Claude Harness Engine" plugin. It is not there (only unrelated community "harness" plugins). Decision: do not install an unknown community plugin; build a clearly labelled local stand-in with the same seven roles. This is a known gap for the marks under section 8.1 item 6.

### Step 2. Sprint 00: specifications (PR 1)

- Wrote the specs before any code, because the Spec-Is-Truth rule makes them the source the agents generate from: `specs/app_spec.md`, eight feature specs (one per area the brief names), and `specs/api_contract.md` so the backend and frontend agents agree on the HTTP contract.
- Key design decisions made in the specs, so the agents do not have to guess:
  - The lifecycle exactly as AC-04, with submission running screening and classification in one call, and the decision step in six ordered rules.
  - RISK-v1 integer points and thresholds (LOW up to 30, MEDIUM up to 55), with worked examples 25, 55 and 70 that the tests must hit.
  - Classification stub keyed on known fixture filenames, with basis-point confidence and three flags.
  - Watchlist of five fictitious names, exact and token-set matching.
  - Append-only enforced twice: insert-only repositories and SQLite triggers.
- Wrote `docs/business-case.md` (the file the reviewer plugin reads) and the root `CLAUDE.md`.
- Committed on `sprint/00-specs`, reviewed (`specs/reviews/sprint-00-review.md`), and merged into the integration branch with `git merge --no-ff`. That merge stands in for a PR: the brief scores at least three PR-driven merges.

### Step 3. Sprints 01 and 02 in parallel (agents)

- Sprint 01: an implementer agent builds `backend/` test-first in its own git worktree on `sprint/01-backend`, committing `test(red)` then `feat(green)` so the history shows TDD.
- Sprint 02: a second agent builds the substrate on `sprint/02-substrate`: harness stand-in agents, project agents, skills, commands, hooks (tested), `plugin.json`, `.mcp.json`, layered CLAUDE.md files, the Agent SDK script and CI files.
- Why parallel worktrees: the two touch different folders, so they cannot conflict, and each produces a real branch to merge like a PR.

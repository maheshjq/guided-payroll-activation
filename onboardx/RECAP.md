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

### Step 4. Merge the backend and substrate (PRs 2 and 3)

- Both agents started from `origin/main`, which has no `onboardx/` folder, so each fell back to cutting its branch itself. Recorded as PM-001 and KD-002. Lesson: an isolated worktree starts from the default branch, so the prompt must name the base branch explicitly.
- Backend result: 2,948 source lines, 261 tests (140 unit, 42 architecture, 79 AC-tagged), 96% coverage, 3 import-linter contracts kept.

### Step 5. Fix loops found by checking the agents' work (PRs 4, 5 and 7)

- FL-001: the immutability hook listed tables by hand and missed four append-only tables. Fix: derive the list from the `BEFORE UPDATE/DELETE` triggers in the migrations. Hook tests rose to 33, all passing with and without `jq` (KD-001).
- FL-002: `lint-imports` passed only because the agent's venv had an editable install. A fresh venv failed. Fix: pass `PYTHONPATH=src` in the architecture test and install the package in both CI files (KD-003). Lesson: run gates from a clean environment, now written into the reviewer agent.

### Step 6. Frontend (PR 6)

- An agent generated the React and TypeScript UI with Vitest unit tests and Playwright UI tests with snapshots.

### Step 7. Evaluator runs (PR 8)

- Ran the reviewer headless (`claude -p`) with Playwright MCP against the live app. It needed `--no-sandbox` because the container runs as root (PM-002, KD-004). It could not write its report in `dontAsk` mode, so I saved its output verbatim and used `acceptEdits` from then on (KD-005).
- Reviewer verdict: CHANGES REQUESTED (no AC-04 UI test, no design review), about $0.67. Design critic: 2 HIGH, 9 MEDIUM, 6 LOW findings (DC-01 to DC-17), about $0.75.

### Step 8. Docs and review fixes (PRs 9 and 10)

- PR 9: README quick start, PM-002, sprint contracts, and an AC audit by the Agent SDK script (44 of 44 criteria covered).
- PR 10: an agent added the AC-04 lifecycle UI test and fixed DC-01 to DC-11. After a clean reinstall: 89 Vitest tests (86.4% statements), 21 Playwright tests, build ok.

### Step 9. Re-review (PR 11) and this recap (PR 12)

- The reviewer re-walked the app with Playwright MCP: PASS, about $0.49. Its report and screenshots are in `specs/reviews/sprint-08-review.md` and `sprint-08-evidence/`.

## Final metrics

| Measure | Value |
| :-- | :-- |
| Backend source lines | 2,948 |
| Frontend source lines (excluding tests) | 3,092 |
| Backend tests | 261 in 34 files, 96% coverage |
| Frontend tests | 89 Vitest in 23 files, 21 Playwright in 5 specs |
| AC coverage | 44 of 44 |
| Substrate | 15 agents, 7 skills, 7 commands, 7 hooks (33 hook tests) |
| `--no-ff` merges | 12 |
| Evaluator spend | about $1.91 across three headless runs |

## Rubric self-check (evidence)

- Claude Code specs (40): `specs/`, layered `CLAUDE.md`, `AGENTS.md`, `.claude/` skills, commands, hooks and agents, `scripts/agent_sdk_ac_audit.py`, `plugin.json`, `docs/debugging/` post-mortems, `.mcp.json` with Playwright MCP.
- Business understanding (20): `docs/business-case.md`, `specs/app_spec.md`.
- Architecture (8): `backend/tests/architecture/`, import-linter contracts, `docs/tdd.md`.
- Implementation (26): `docs/architecture.md`, line counts above, Playwright snapshots, AC-tagged tests, coverage reports.
- CI/CD (6): `.gitlab-ci.yml` with a Claude review job, 12 `--no-ff` merges.

## Known gaps (be ready to explain these)

1. The Claude Harness Engine plugin is not in the plugin directory. A labelled local stand-in with the same seven roles replaces it.
2. CI has never run. The pipelines sit in a subfolder of the host repository, so neither GitLab nor GitHub picks them up until `onboardx/` becomes its own repository.
3. The "PRs" are local `--no-ff` merges, not hosted merge requests.
4. One recap commit (steps 1 to 3) went straight onto the integration branch, not through a sprint branch.
5. LOW design findings DC-12 to DC-17 are still open. DC-04, DC-06, DC-08, DC-10 and DC-11 were not fully re-verified.
6. The capstone brief exists only on the `spike/capstone_proj_selection_v1` branch.

## Recommended next steps (highest priority first)

1. Move `onboardx/` to its own repository so CI runs and real merge requests replace local merges.
2. Fix DC-12 (raw codes shown in document details and timelines), then the other LOW findings.
3. Replace the stand-in if the Harness Engine plugin becomes available.

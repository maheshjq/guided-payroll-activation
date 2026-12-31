# OnboardX capstone recap (learning and tracing log)

This file records, in order, what was done to deliver capstone BC-AINE-019 (OnboardX) and why. It is for the learner's own study and for tracing; it is not a capstone deliverable.

## 0. Starting point

- Source brief: `docs/learning/capstone-projects/AI Native Engineer Capstone - BC-019 OnboardX.md`, on branch `spike/capstone_proj_selection_v1` (it is not on main).
- Branch: `claude/capstone-bc-019-onboardx`, cut from `origin/main` at `9cc8cbd`.
- Location: everything lives in `onboardx/` so the existing payroll content stays untouched. It can be moved to its own repository later.
- Stack chosen: Python 3.13 with FastAPI and SQLite for the backend; React with TypeScript and Vite for the frontend; pytest, pytest-cov, import-linter, Vitest and Playwright for tests. The brief says the stack does not affect marks; this one matches the repository's existing `raa-demo/` and `tech-stack.md`.

## Log

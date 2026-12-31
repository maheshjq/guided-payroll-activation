# PM-001: Generator agents started in worktrees without the specs

- Date: 2026-12-31
- Severity: low (caught before any code was generated)
- Approach: environment first. Check where the agent is running and what it can see before suspecting the prompt or the code.

## What happened

Sprint 00 committed the specs to the integration branch `claude/capstone-bc-019-onboardx` (merge 6c3c87a). The supervising session then launched the backend and substrate generator agents, each in an isolated git worktree. Both agents found that their worktree had no `onboardx/` folder at all. A generator that cannot see `specs/` would have to invent the design, which breaks the Spec-Is-Truth rule.

## Diagnosis (environment first)

1. Checked the environment, not the prompt: `git log -1` in each worktree showed `9cc8cbd`, the head of `origin/main`.
2. Confirmed with `git log --oneline -1 worktree-agent-*`: both worktree branches point at `9cc8cbd`.
3. Root cause: the worktree tool creates the worktree from the repository's default branch, not from the session's currently checked-out branch. The specs existed only on the local integration branch.

## Resolution

Each agent prompt already carried a fallback: "if HEAD does not contain `onboardx/specs/app_spec.md`, branch from `claude/capstone-bc-019-onboardx`". Both agents took that path and branched from 6c3c87a, so they generated from the real specs. The sprint 03 prompt now branches from the integration branch explicitly as its first step.

## Lessons

- Never assume an isolated agent starts from your current branch. State the base branch in the first instruction, and give a check that proves the agent sees the right files.
- Recorded as KD-002 in `docs/knowledge-deposits.md`, and encoded in `sprint-contracts/TEMPLATE.md` as a "base branch" line.

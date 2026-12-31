---
description: Start a sprint (harness base command, local stand-in) - create the branch and contract, then plan tasks.
argument-hint: <NN-name, for example 03-frontend>
allowed-tools: Read, Grep, Glob, Write, Bash(git checkout:*), Bash(git status:*), Bash(git branch:*)
---

Start sprint `$ARGUMENTS`.

1. Run `git status` and stop if the tree is dirty.
2. Create branch `sprint/$ARGUMENTS` from the integration branch.
3. If `sprint-contracts/sprint-$ARGUMENTS.md` does not exist, copy `sprint-contracts/TEMPLATE.md` to it.
4. Use the planner agent to fill goal, scope, done-when criteria and reviewer checks from `specs/`.
5. Print the contract and the ordered task list with the owning agent for each task.

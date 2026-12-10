# Task 08.1, Engineering Harness Baseline Assessment and Architecture Planning

## Document control

- Task: Task 08.1 (Engineering Harness Baseline Assessment and Architecture Planning)
- Version: 0.1
- Status: DRAFT. Submitted for human review. Not accepted or approved.
- Approval record: None.
- Date: 2026-12-04
- Prompt: docs/prompts/task-08-1-engineering-harness-baseline-prompt.md
- Baseline: docs/repository/REPO-001-repository-architecture-and-maps.md, version 0.1 (working baseline, not approved)
- Note: The assessment was produced read-only and returned in the session. This file records it at the reviewer's request. It does not authorise Task 08.2, Task 09 or any implementation. All Task 06 open items and all Task 07 findings and review questions stay open. The file name deliberately uses no new identifier prefix, because prefix registration is still an open decision (Task 06 handover item 1).

Evidence codes: C confirmed, W working baseline, A assumption, G information gap, D decision requiring approval, P local proposed interpretation. Finding IDs H-NN and candidate IDs SK-NN and HK-NN are local to this document. They are not repository identifiers.

## Summary

The active workspace is the repository root that REPO-001 reports, and it has changed only slightly since REPO-001 was recorded. It has no project-level harness: no `.claude` folder, rules files, skills, hooks, agents, MCP configuration, validators or CI. The only harness controls in effect sit at user, organisation and session level, outside the repository. Task 08 is ready for design but not for implementation, because the permission policy, the permission modes and several Task 06 and Task 07 decisions remain open.

## 1. Executive baseline assessment

Identity (C). The root is `C:/Lahiru/AI/git/guided-payroll-activation` (from `git rev-parse`), which matches REPO-001. The branch is `claude/magical-mayer-itgbof`, HEAD is `a98b880`, and the working tree was clean at inspection. Git reported the branch as ahead 21 of its tracking ref, where REPO-001 reported ahead 20. No fetch was run, so that count is measured against a remote ref that may be out of date (G).

Changes since REPO-001 (C). The tree held 80 files at inspection. Since commit `34d9e02`, which added REPO-001, commit `92a188a` added the Task 08.1 prompt and modified README.md. Commit `45b3121` (the Task 8.1 learning guide) came before REPO-001 in history. These changes do not materially alter the REPO-001 baseline.

Existing capabilities (C). The repository holds governance in prose only: CLAUDE.md, README.md, docs/business/README.md, 12 task prompts and records in BIZ, SOL and REPO. Outside the repository, Claude Code provides user settings with no hooks or permissions keys, an organisation policy-limits file, organisation instructions in the session, synced Anthropic skills, one built-in plugin, and the MCP servers that the session exposes.

Major gaps (C). There are no repository rules files, skills, hooks, validators, schemas as files, tests, CI, authorisation register or approval records. R07-F-04 still holds: no check can be re-run from the repository.

Governance readiness. Human gates exist as stop-and-wait clauses in the prompts (C). Nothing in the repository or the user-level configuration enforces them technically (C). Whether they are followed depends on the agent reading the prompt.

Key risks, highest first:

1. Read-only tasks rely on prompt compliance. The session ran in auto mode, and no deny rules or hooks enforce read-only behaviour (C for the inspected session).
2. CLAUDE.md tells agents to push, which conflicts with the read-only prompts (C).
3. Session capabilities can publish content or reach external services, such as artifact publishing, Claude Docs and git push. No repository policy governs them (C).
4. Validation cannot be reproduced (R07-F-04, C).

Readiness conclusion (P). Task 08 is ready for design work on rules, skills, hooks and plugins. Implementation is blocked until the decisions in section 10 are made.

## 2. Existing capability inventory

| ID | Capability | Location | State | Class |
| :-- | :-- | :-- | :-- | :-- |
| H-01 | CLAUDE.md project rules (scope, style, diagrams, Git) | Repository root | Present. The harness loads it into context (seen in the session) | C |
| H-02 | Folder guidance (ID rules, status model, AIB-001 to AIB-012) | docs/business/README.md, BIZ-008 | Present as prose. Not loaded by the harness | C |
| H-03 | Per-task prompts with authorisation, evidence taxonomy and STOP | docs/prompts (authorisation block in 11 of 12, STOP in 11, evidence codes in 12) | Present as prose. Not enforced | C |
| H-04 | Organisation instructions (tone, markdown, cost focus) | Managed and injected into the session | Present. Applied by the model, not by a mechanism | C |
| H-05 | Organisation policy limits | ~/.claude/policy-limits.json, signed | Present. Only key names were read (restrictions, defaults, flags for computer use, remote control and connector uploads and downloads). Values were not read | C for presence, G for effect |
| H-06 | User settings | ~/.claude/settings.json | Keys: model, modelSettings, theme, autoCompactWindow. No hooks or permissions keys | C |
| H-07 | Local and project settings | ~/.claude/settings.local.json, repository .claude/ | Absent | C |
| H-08 | Remote settings | ~/.claude/remote-settings.json | Model key only | C |
| H-09 | Hooks | All inspected settings | None configured. No stop hook was observed in the session | C for these files, G for managed or cloud environments |
| H-10 | Skills (synced) | ~/.claude/skills/synced: 14 Anthropic skills (docx, pdf, pptx, xlsx, docs, deep-research, skill-creator and others) plus built-in skills listed in the session | Available. None is project-specific | C |
| H-11 | Plugins | ~/.claude/plugins: official marketplace registered, one built-in store entry (agents-md), synced folder empty | Installed or registered. Not checked for configuration or permissions | C for presence, G for the rest |
| H-12 | MCP servers | Session: claude-artifacts (publish), Claude Docs, claude-vscode. ~/.claude.json holds mcpServers and enabled or disabled lists (structure only) | Available in the session. None connected, authorised or tested by this task | C for availability, G for operation |
| H-13 | Agents and workflows | Session agent types (Explore, Plan, general-purpose and others) and the Workflow tool | Available. No project agents defined | C |
| H-14 | Memory | Project memory folder | Exists and is empty | C |
| H-15 | Validators, schemas, tests and CI | Repository | Absent. Tooling sits outside the repository (R07-F-04) | C |
| H-16 | Permission mode | Session | Auto mode was active. No recorded decision sets it (D) | C for the observation |
| H-17 | npx blocked in one environment | validation/task-01 and task-02 records, SOL-006 | Report-level evidence only | W |

## 3. Proposed engineering harness architecture (P)

```
 Human reviewer -- authorises task --> Task prompt (scope, mode, STOP)
        |                                   |
        |                                   v
        |      Rules layer: org > user > CLAUDE.md > folder rules > task prompt
        |                                   |
        |                                   v
        |      Agent session (permission mode per task class: D)
        |        +- Skills (repeatable procedures, declared permissions)
        |        +- Hooks (pre-tool guard, pre-Git guard, stop check)
        |        +- Plugins/MCP (allow-listed per task class)
        |                                   |
        |                                   v
        |      Evidence: committed validators -> validation/ records
        |                                   |
        +---- reviews evidence <-- Git governance (branch, commit, push only when authorised)
```

The order shown in the rules layer is a proposal. Only the precedence of organisation instructions over user preferences is established by the environment.

Responsibilities:

- Design time: rules authoring, skill definitions, hook scripts and validator code, each reviewed before it is committed.
- Execution time: hooks enforce boundaries, skills run procedures, validators produce evidence.
- Governance: humans authorise tasks and approve outputs. A future authorisation register would record those decisions. No register exists today (REPO-001 section 9).
- Failure handling: a hook block stops the action and reports it. It never retries by itself.
- Dependencies: Claude Code hook and permission support, and a runtime for validators (D, see section 10).

This proposal introduces no new approval role.

## 4. Rules architecture proposal

Existing rules (C): the organisation instructions (H-04), CLAUDE.md (H-01), the folder rules (H-02) and the task prompts (H-03). The harness establishes the order of only two of them: organisation instructions override user preferences, and CLAUDE.md is loaded as project instructions. Neither the repository nor the harness states an order among CLAUDE.md, the folder README files and the prompts (G).

Conflicts (C):

- CLAUDE.md says to push to the assigned branch, while the read-only prompts forbid Git writes.
- CLAUDE.md says the repository holds documents only, while REPO-001 option P3a would add the first code.
- The Task 06 prompt names docs/validation, but the actual folder is the root validation/.

Proposed categories (P): identity and scope; writing style; diagrams; AI boundary (AIB rules); evidence taxonomy; execution modes (read-only, design, implementation); Git policy per mode; external data and publishing. A possible organisation is a short CLAUDE.md that states the precedence order, plus a rules folder with one file per category. Whether to adopt it is D.

Decisions required (D): whether a task prompt overrides CLAUDE.md for its duration; whether to make the push rule conditional on the mode; and whether the AIB rules move into a rules file.

## 5. Skills architecture proposal

Existing skills: none in the project (C). The synced Anthropic skills are general purpose (C).

Candidate skills (all P):

| ID | Purpose, inputs and outputs | Permissions, governance and verification |
| :-- | :-- | :-- |
| SK-01 | Read-only assessment. Input: task prompt. Output: classified findings and a boundary statement | Read and Grep only, no writes. Verify by a dry run on a known task and a check that the tree is unchanged |
| SK-02 | Evidence classification. Input: draft text. Output: statements tagged C, W, A, G, D or P, with silent promotions flagged | No tools needed. Verify with test samples |
| SK-03 | Validation and completion record. Input: validator output. Output: a validation/ record | Write to validation/ only. Depends on committed validators (Task 06 item 3) |
| SK-04 | Authorisation block check. Input: prompt. Output: extracted scope and prohibitions, and the STOP point | Read only. Verify against all 12 prompts |
| SK-05 | Identifier check. Input: repository. Output: collisions of the kind in R07-F-06 to R07-F-11 | Read only. Depends on the prefix registry decision (Task 06 item 1) |

Required metadata for each skill (P): ID, version, owner, provenance, inputs, outputs, allowed tools, permitted task modes and a verification record. Adoption of any skill and its governance is D.

## 6. Hooks architecture proposal

Existing hooks: none in the user or project settings (C). The earlier cloud stop hook, which asked for untracked files to be committed and pushed, is not present in this environment (C for this environment). It may still apply in cloud sessions (G). Such a hook would conflict with read-only tasks, because it prompts for Git writes after a session that must not write.

State for every lifecycle point in the prompt (before an action, before file change, before command execution, before dependency installation, after file change, after validation, before Git operations, end of session or turn, evidence capture): documented concept, yes (in the prompts); configuration present, no; technically verified, no; execution tested, no.

Candidate hooks (all P):

| ID | Event | Objective | Failure behaviour and verification |
| :-- | :-- | :-- | :-- |
| HK-01 | PreToolUse (Edit, Write, NotebookEdit) | Block writes when the task mode is read-only | Block and report. Test in a disposable worktree |
| HK-02 | PreToolUse (Bash or PowerShell) | Block git add, commit, push and fetch, package installs and npx in read-only mode | Block and report. Shell parsing is error-prone and needs careful testing |
| HK-03 | PreToolUse (MCP publish tools) | Require explicit authorisation before external publishing | Block |
| HK-04 | PostToolUse (edits) | Run committed validators after a file changes | Report only. Depends on Task 06 item 3 |
| HK-05 | Stop | Confirm the working tree is unchanged in read-only mode. Replaces the commit-and-push stop pattern | Warn |
| HK-06 | SessionStart | Show the active task mode and branch, as evidence | Informational |

The task-mode signal that the hooks would read, for example an environment variable or a marker that the prompt declares, is itself D. Technical verification requires a separate authorisation for test execution.

## 7. Plugins and integration proposal

| Capability | State | Risk |
| :-- | :-- | :-- |
| claude-artifacts (publish pages) | Available in the session, not tested | Publishes content outside the repository. Needs a gate (HK-03) |
| Claude Docs (create, edit and export docs) | Available, not tested | External document storage |
| claude-vscode (diagnostics) | Available, not tested | Low risk, local |
| GitHub through git and gh | The remote origin exists (a GitHub repository). Authentication not tested | Push and pull-request capability |
| Web search and fetch, browser, computer use | Some listed. Policy flags exist, but their values were not read | External data access |
| agents-md built-in plugin, official marketplace | Registered | Plugin installation would need approval |

None of these capabilities is recorded as configured or operationally verified for governed use (G). Proposal (P): a per-mode allow-list. Read-only mode allows local read tools only. Design mode adds local writes to named paths. Implementation mode adds Git push after authorisation.

## 8. Governance and security assessment

- Least privilege: not established. The session ran in auto mode with no project deny rules (C). The policy is D.
- Human authorisation: gates exist in prompt text only. There is no authorisation register (C).
- Separation of inspection and implementation: it depends on how the model reads the prompt. Nothing enforces it technically (C).
- Agent permissions: subagents and workflows inherit session tools. No project limits exist (C).
- External data access: several connectors can send content out. Organisation policy flags exist but were not evaluated (G).
- Secrets and credentials: ~/.claude holds a credentials file and account data. Only names were inspected and no values were printed (C). The repository file list shows no secret files (C).
- Auditability: Claude Code session transcripts and file history are stored under ~/.claude/projects, outside the repository and outside governance (C).
- Configuration integrity: the policy files appear to be signed, judging from their file names (C for the names only). No project configuration exists to protect.
- Traceability: validation is not reproducible (R07-F-04), and DEC-022 is evidenced only in AI-authored documents (R07-F-05).

## 9. Task 06 and Task 07 dependency register (none resolved)

| Source | Item | Status | Task 08 relevance | Blocks |
| :-- | :-- | :-- | :-- | :-- |
| Task 06 item 1, REPO-001 Q1 | Prefix registration | Open D | SK-05, identifier validator | Implementation of SK-05 |
| Task 06 item 2, REPO-001 Q2 | Catalogue location, screen column (R07-F-01) | Open D | Validator scope | Implementation |
| Task 06 item 3, REPO-001 Q3 | Schema and validator placement, "documents only" identity | Open D | HK-04, SK-03 and every reproducible check | Implementation, and part of the design |
| Task 06 item 4 | Schemas for the eight upstream types | Open G | Validator coverage | Implementation |
| Task 06 item 5 | SPEC-001 0.2, SP-D-01 to SP-D-03 | Open D | Format of the validators | Implementation |
| SPEC-001 section 13, three HTML schema review points, R07-F-02 | Open items | Open | Schema validator rules | Implementation |
| PCR, EPC, SPC, IPC, DPC, DGC | Unapplied proposed changes | Open | None directly | No |
| BIZ-005 DEC-006, DEC-007, DEC-008 and others | Open business decisions | Open | None directly | No |
| R07-F-03 | V-09 matrix check not re-run | W, unverified | Candidate validator check | No |
| R07-F-04 | No reproducible validation | C | Core harness objective | Design input |
| R07-F-05 | DEC-022 lacks human sign-off | W | Approval register design | No |
| R07-F-06 to R07-F-09, R07-F-11 | Identifier collisions and local prefixes | C or P | SK-05 | No |
| R07-F-10, R07-F-12, REPO-001 Q6 | 0-byte JPEG, branch-pinned links | C | Possible validator checks | No |
| REPO-001 Q4, Q5 | PCR definer, approvals location | Open D | Approval register | Implementation |

The eight upstream specification types plus one integrated UISPEC remain the working direction, not an approved model.

## 10. Readiness and human decision register

| Issue | Classification |
| :-- | :-- |
| Permission policy (options: a deny list for read-only modes; allow-lists per mode; status quo with prompt-only control) | Requires human decision. Blocks implementation |
| Permission modes per task class (options: plan mode for inspection, default mode for design, auto mode for implementation after authorisation; or one mode with hooks) | Requires human decision. Blocks implementation |
| Precedence between CLAUDE.md and the task prompt, including the push rule | Requires human decision |
| Whether code (hooks, validators) may enter the repository (REPO-001 Q3) | Requires human decision. Blocks implementation |
| Task-mode signal for hooks | Requires human decision |
| Cloud stop hook behaviour | Requires technical verification |
| Organisation policy-limit values and their effect | Requires technical verification, with permission to read the values |
| MCP and connector operational state | Requires technical verification |
| Logical design of rules, skills and hooks | Ready for design |
| Task 06 content decisions | Outside Task 08.1 scope (preserved) |

## 11. Proposed Task 08 execution roadmap (not started)

Ordered by priority, highest first. Each step requires its own authorisation.

1. Gate 0, human decisions. Prerequisite: review of this document. Output: recorded decisions on the permission policy, permission modes, rule precedence and REPO-001 Q3. Approval: the reviewer.
2. Task 08.2, rules design. Prerequisite: Gate 0. Output: a precedence statement and rule categories, as a proposal. Approval: review before any rules file is written.
3. Hooks and permissions design. Prerequisite: step 2. Output: a specification for HK-01 to HK-03 and HK-05, the settings changes and a test plan. Approval: authorisation to implement and test in a disposable worktree.
4. Validator placement, HK-04 and SK-03. Prerequisites: Task 06 items 3 to 5. Output: committed validators that reproduce the earlier checks.
5. Skills SK-01, SK-02 and SK-04. Prerequisite: the rules design. Output: skill files with metadata.
6. Plugin allow-list and approval register. Prerequisite: a decision on REPO-001 Q5.

## 12. Execution-boundary and integrity statement

The assessment used read-only commands only: `pwd`, `git rev-parse`, `git status`, `git log`, `find`, `ls`, `wc`, `grep` and `sed`, plus reading the prompt file. User-level files were inspected for key names and directory structure only. No values were read from the credentials, policy-limits or remote-settings files or from `.claude.json`, and no secrets were printed.

Not inspected in full: the long documents (only the cited REPO-001 sections, plus targeted searches), the contents of the synced skills and plugins, the cloud environment, managed settings beyond the files listed, and the policy values.

During the assessment, no repository files were created, changed, moved or deleted, and no scratch files were written. No settings, permissions, dependencies or environment variables were changed. No hooks, plugins, builds or validators were run. No Git write or remote operation took place, including fetch, and Task 08.2 and Task 09 were not started. The CLAUDE.md push instruction was not followed, as the prompt requires. The Claude Code harness writes session transcripts and file history under ~/.claude as part of normal operation. Those writes are outside the task's control, so the environment cannot be certified as entirely unchanged.

Recording: after the assessment, at the reviewer's request, this one file was written to docs/harness/. No other repository file was changed, and nothing was committed or pushed.

## 13. Review questions

Ordered by priority, highest first.

1. Which permission policy and which permission modes apply to inspection, design and implementation tasks?
2. Should a task prompt take precedence over CLAUDE.md for the task's duration, and should the push rule depend on the task mode?
3. May hooks and validators be committed to the repository, which would change CLAUDE.md's "documents only" identity (REPO-001 Q3)?
4. Should the cloud stop hook be verified and, if confirmed, replaced by a read-only-safe stop check?
5. Is docs/harness/ the right location for Task 08 records, or should they sit in docs/repository/?

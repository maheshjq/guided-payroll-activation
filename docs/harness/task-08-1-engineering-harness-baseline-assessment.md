# Task 08.1, Engineering Harness Baseline Assessment and Architecture Planning: Cloud Re-run

## Document control

- Task: Task 08.1 (Engineering Harness Baseline Assessment and Architecture Planning)
- Version: 0.1
- Status: DRAFT. Submitted for human review. Not accepted or approved.
- Approval record: None.
- Date: 2026-12-10
- Prompt: docs/prompts/task-08-1-engineering-harness-baseline-prompt.md
- Baseline: docs/repository/REPO-001-repository-architecture-and-maps.md, version 0.1 (working baseline, not approved)
- Related: the earlier run on a local Windows machine, which this file replaced at this path at the reviewer's request. That earlier version remains in Git history at commit 4d8a136 (docs/harness/task-08-1-engineering-harness-baseline-assessment.md). It describes a different environment, so its environment findings are not superseded by this one; "the earlier Task 08.1 document" below refers to it.
- Run: executed by a Claude Code sub-agent (Opus, medium effort) at the repository owner's request, on branch claude/task-08-1-baseline-rerun at commit 4d8a136.
- Note: The assessment was produced read-only and returned in the session. This file records it at the reviewer's request, unchanged in substance. It does not authorise Task 08.2, Task 09 or any implementation. All Task 06 open items and all Task 07 findings and review questions stay open. Like the earlier run, this file uses no new identifier prefix in its name, because prefix registration is still an open decision (Task 06 handover item 1).

## Summary

The active workspace is a cloud-container clone of the repository at HEAD 4d8a136, on branch claude/task-08-1-baseline-rerun. It differs from both REPO-001 and the earlier Task 08.1 document in root path, branch, file count and harness configuration. The repository still holds no project-level harness. This environment does carry harness controls at user and session level that the earlier local run did not find: a configured Stop hook that asks for commit and push, a SessionStart hook, permission deny and ask lists, auto-mode configuration, and three synced plugins whose connectors fail to connect. Task 08 is ready for design but not for implementation.

Evidence codes: C confirmed, W working baseline, A assumption, G information gap, D decision requiring approval, P local proposed interpretation. Finding IDs E81-F-NN and candidate IDs E81-RC, E81-SK, E81-HK, E81-PL and E81-DR are local to this document. A search of the working tree found no existing use of the E81- prefix. The H-NN prefix is not used, because the Task 8.1 learning guide already uses H-01 and H-03.

## Deliverable 1. Executive baseline assessment

### Identity and differences

E81-F-01 (C). The working directory is /home/user/guided-payroll-activation (from pwd and git rev-parse). The branch is claude/task-08-1-baseline-rerun and HEAD is 4d8a136499c010bbe9de8bf241507357105f2b4e ("Add Engineering Harness Baseline Assessment document"). The branch tracks origin/claude/task-08-1-baseline-rerun and is level with it: 0 ahead, 0 behind. No fetch was run, so this holds only against local remote-tracking refs. The working tree is clean, and `git status --porcelain --ignored` returned nothing. Architectural relevance: this establishes the baseline for all later findings.

E81-F-02 (C). The REPO-001 root (C:/Lahiru/AI/git/guided-payroll-activation, branch claude/magical-mayer-itgbof, ahead 20) is not the active workspace. The differences are as follows.

- The platform is Linux in a cloud container, not Windows.
- The branch is a new re-run branch. The local claude/magical-mayer-itgbof and its origin ref both point at 4d8a136, and they are level.
- The tree tracks 82 files, against 78 reported in REPO-001. ls-tree counts 80 files at 34d9e02 (the commit that added REPO-001), 81 at 92a188a and 82 at 4d8a136.
- Since REPO-001, the tree has gained the Task 08.1 prompt (docs/prompts now holds 12 prompts), the docs/harness folder with the earlier Task 08.1 document, and an eleventh learning guide (Task_8_1).
- The README.md modification in 92a188a was not diffed (G).
- The two-file gap between REPO-001's 78 and the 80 at 34d9e02 is not reconciled (G). One likely explanation is the learning guide commit 45b3121, which precedes REPO-001 in history (A).

E81-F-03 (C). This run differs from the earlier Task 08.1 document in three ways. That document recorded HEAD as a98b880, which `git cat-file` reports as not a valid object in this clone. It also counted 80 files, against 81 at 92a188a here. The likely cause is local history that was rewritten or never pushed (A). Finally, that document found no hooks and no permissions keys, while this environment has both (see E81-F-10 and E81-F-11). The earlier document's environment findings therefore do not transfer to this environment.

E81-F-04 (C, from local refs only). origin/main (54010de, dated 2026-12-10) contains HEAD and 9 further commits. Eight of them merge pull requests #1 to #8 from claude/magical-mayer-itgbof. The ninth, 5df5b6b, deletes presentation-walkthrough.md. `git diff --stat HEAD origin/main` shows only that deletion. CLAUDE.md and README.md still list the file as a source document. Relevance: the default branch and the working branch disagree on the governed file set, and the refs were not fetched, so they may be stale (G).

### Capabilities, gaps and risks

Existing capabilities (C). In the repository, governance exists as prose only: CLAUDE.md, README.md, docs/business/README.md, 12 task prompts, and the BIZ, SOL, SPEC, REPO and harness records. Outside the repository, the environment provides the following:

- organisation instructions injected into the session
- a signed organisation policy-limits file
- a launcher settings file with hooks, permissions and autoMode keys
- one user-level skill and 14 synced skills
- three synced plugins with MCP definitions
- session MCP servers and tools, including remote-session control, Claude Docs, artifact publishing and app widgets
- the gh CLI and an agent network proxy.

Major gaps (C). The repository has no .claude folder, project settings, rules files, skills, hooks, agents, .mcp.json, validators, schema files, tests, CI or .gitignore. It has no authorisation register and no approval records. R07-F-04 still holds.

Governance readiness. The stop-and-wait gates exist only in the prompt text (C). The configured Stop hook works against read-only tasks rather than for them (P, from static reading).

Key risks, highest first:

1. The session runs in auto mode (C, from session instructions). The Task 8.1 learning guide's H-03 position excludes auto mode for governed work, so read-only enforcement depends on model compliance and on permission lists whose values were not read (G).
2. A Stop hook is configured that tells the agent to commit and push whenever the tree has uncommitted, untracked or unpushed changes (C for configuration, not executed). Together with the CLAUDE.md push rule, this pushes agents toward Git writes after read-only tasks.
3. The session exposes high-impact external capabilities with no repository policy: remote-session creation, environment and credential requests, scheduled tasks, artifact publishing, Claude Docs and GitHub through gh (C for availability).
4. Validation cannot be reproduced (R07-F-04, C).
5. The branch-level divergence over presentation-walkthrough.md (E81-F-04) is unresolved.

Readiness conclusion (P): ready for design of rules, skills, hooks and plugins. Implementation is blocked by the decisions in Deliverable 10.

## Deliverable 2. Existing capability inventory

| ID | Capability | Location and evidence | Verification status | Class |
| :-- | :-- | :-- | :-- | :-- |
| E81-F-05 | CLAUDE.md project rules (scope, sources, style, diagrams, Git push rule at line 46) | Repository root. The session loaded it as project instructions | Present and loaded. Not enforced technically | C |
| E81-F-06 | Folder governance: ID conventions, status model, "nothing in this folder is approved", no status above DRAFT without a named reviewer | docs/business/README.md (lines 3, 36, 42, 80) | Present as prose. Not loaded by the harness | C |
| E81-F-07 | AI boundary rules AIB-001 to AIB-012 | Defined in BIZ-007 (per docs/business/README.md line 62). Referenced from BIZ-008 | Present as prose | C |
| E81-F-08 | Task prompts as per-task rules | docs/prompts, 12 files. An explicit "AUTHORISATION" heading appears in task-02, task-03 and task-08-1 only. STOP appears in 11 of 12 (not in task-04-2). "Read-only" wording appears in 11 of 12. These are keyword counts, not semantic checks | Present as prose. Not enforced | C for the counts, P for their meaning |
| E81-F-09 | Organisation instructions (tone, formatting, cost focus, safety) | Injected into the session context | Applied by the model, not by a mechanism | C |
| E81-F-10 | Launcher settings with permissions.deny (10 entries), permissions.ask (1), autoMode.allow (2), autoMode.soft_deny (2), autoMode.environment (3), an empty enabledPlugins map and hooks for SessionStart and Stop | ~/.claude/launcher-settings.json. Only key names and list lengths were read | Present. Rule values and their effect not read | C for structure, G for effect |
| E81-F-11 | Stop hook calling stop-hook-git-check.sh. A static reading of the script shows it exits with code 2 and asks to "commit and push" when it finds uncommitted changes, untracked files, unpushed commits or unsigned commits on non-remote refs. It also bails out safely when there is no remote, no index or recursion | ~/.claude/launcher-settings.json and ~/.claude/stop-hook-git-check.sh | Configured. Not executed by this task | C for configuration, G for runtime behaviour |
| E81-F-12 | SessionStart hook calling session-start-setup-script-failure.sh, which reports a failed environment setup script and tells the agent to propose a fix through update_environment | ~/.claude | Configured. Not executed | C for configuration |
| E81-F-13 | user-prompt-submit-reply-reminder.py | ~/.claude | Present. Not referenced by the inspected hooks keys | G for its wiring |
| E81-F-14 | Organisation policy limits | ~/.claude/policy-limits.json, plus signature and stamp files. Keys: restrictions (remote control, quick web setup, connector file downloads and uploads, web-search MCP isolation, one opaque flag), compliance_taints, monitoring_notice and defaults.remote_control_at_startup | Values not read | C for structure, G for effect |
| E81-F-15 | Remote settings | ~/.claude/remote-settings.json with a model key only, signed | Present | C |
| E81-F-16 | Project-level and managed settings | Repository .claude/ is absent. /etc/claude-code is absent. A depth-limited search found no managed-settings.json | Absent | C for the paths searched |
| E81-F-17 | Skills | ~/.claude/skills/session-start-hook (1 user skill). ~/.claude/skills/synced holds 14 Anthropic skills (docx, pdf, pptx, xlsx, docs, deep-research, skill-creator, import-memory, morning, google-workspace, artifact-emulator, built-in-browser, chrome-browser, computer-use). The session also lists plugin skills and built-in skills | Available. None is project-specific. SKILL.md contents not read | C for presence, G for metadata |
| E81-F-18 | Plugins | ~/.claude/plugins/synced: design, engineering and productivity, from the Anthropic catalogue, with installationPreference "available". ~/.claude/plugins/store also has an agents-md entry | Synced and exposed in the session. enabledPlugins in the launcher settings is empty | C for presence, G for how they were enabled |
| E81-F-19 | Plugin MCP servers | design (9), engineering (10) and productivity (9) .mcp.json files name Slack, Figma, Linear, Asana, Atlassian, Notion, Intercom, GitHub, PagerDuty, Datadog, Monday, ClickUp, Google Calendar and Gmail | The session reports 11 servers failing with proxy 403 and Datadog needing authentication. None is a working integration | C |
| E81-F-20 | Session MCP and tools | claude-code-remote (sessions, environments, credentials, triggers, repositories, PR subscription), Claude Docs, app-widget tools, the Artifact tool and deferred tools (WebFetch, WebSearch, SendMessage, Cron, Monitor and others) | Available. None used or tested | C for availability, G for operation |
| E81-F-21 | Agents | This run is a subagent of a parent session. Agent types and workflows are available in the session. No project agents are defined | Available | C |
| E81-F-22 | CLIs | gh, jq, node 22, npx and python3 are on PATH | Installed. Not approved for governed use (principle 9) | C for presence |
| E81-F-23 | Git signing configuration | Global git config has key names for commit.gpgsign, gpg.format, a signing key and the user identity. `git log %G?` shows E (cannot verify) for two commits and N (no signature) for three others | Present | C for the key names |
| E81-F-24 | Network control | An agent proxy restricts outbound hosts, as shown by the 403 tunnel refusals | Observed through session messages. Not probed | C |
| E81-F-25 | Validators, schemas, tests and CI | Not in the repository (R07-F-04) | Absent | C |
| E81-F-26 | npx blocked in one environment | validation/task-02-validation-report.md lines 11 and 19 | Report-level evidence only. Not tested here, and npx is on PATH here | W |
| E81-F-27 | Session audit trail | ~/.claude/projects/-home-user-guided-payroll-activation holds the session transcript and this subagent's transcript | Written by the harness outside the repository | C |

## Deliverable 3. Proposed engineering harness architecture (P)

```
Human reviewer --authorises (task prompt: scope, mode, STOP)--+
      ^                                                       |
      |                                                       v
      |   Rules: org instructions > [order D] CLAUDE.md, folder rules, task prompt
      |                                                       |
      |                                                       v
      |   Agent session in permission mode per task class (D)
      |     +- Permission lists (deny/ask/allow per mode)  [exists at user level, values G]
      |     +- Hooks: PreToolUse guards, mode-aware Stop    [Stop hook exists, conflicts]
      |     +- Skills: governed procedures                  [none project-level]
      |     +- Plugins/MCP: allow-list per mode             [synced, failing]
      |     +- Subagents inherit the mode, never widen it
      |                                                       |
      |                                                       v
      |   Evidence: committed validators -> validation/ records -> boundary statement
      |                                                       |
      +------ review <-- Git governance (push only in authorised modes, branch per task)
```

Component responsibilities (P):

- Rules state what is allowed for each mode.
- Permission lists and hooks enforce those rules technically.
- Skills package repeatable governed procedures.
- Plugins provide external reach only when a mode allows it.
- Validators produce reproducible evidence.
- Humans authorise each task and approve each output.

At design time, the team authors rules, hook scripts, skill definitions and validators and reviews them before commit. At execution time, hooks block out-of-mode actions, skills run their procedures and validators emit records. On failure, a hook block stops the action and reports it. Nothing retries or escalates by itself.

The harness depends on the following:

- Claude Code hook and permission support, which this environment provides (C).
- A validator runtime, with node and python3 present (C) but not approved (D).
- A mode signal that hooks can read (D).
- Cloud environment settings outside the repository, such as the network allow-list and setup script.

This proposal introduces no new approval role. No authorisation register exists (REPO-001 section 9).

## Deliverable 4. Rules architecture proposal

The environment establishes only two levels of precedence. Organisation instructions override user preferences, according to their own text (C). CLAUDE.md is loaded as project instructions and says it overrides default behaviour (C). The relative order of CLAUDE.md, docs/business/README.md and the task prompts is not established (G). Claude Code supports CLAUDE.md files at directory level (A, general product behaviour), but none exist below the root (C).

Conflicts found:

- E81-F-28 (C). The CLAUDE.md push rule conflicts with the read-only prompts. The Stop hook (E81-F-11) reinforces the push side. This task did not follow the push rule.
- E81-F-29 (C). The learning guide records H-01 (a least-privilege policy accepted as a design decision) and H-03 (plan mode for inspection and design, auto mode excluded for governed work). The repository prompt and REPO-001 record no such decision. The session runs in auto mode. The authority of a learning guide as a decision record is G, so both items stay D.
- E81-F-30 (C). The Task 06 prompt names docs/validation, but the folder is the root validation/ (carried from REPO-001 item 3).
- E81-F-31 (C). CLAUDE.md and README.md treat presentation-walkthrough.md as a source, while origin/main deletes it (E81-F-04).

Proposed logical categories, all P:

- E81-RC-01 identity and scope
- E81-RC-02 sources of truth
- E81-RC-03 writing style
- E81-RC-04 diagrams
- E81-RC-05 AI boundary (AIB rules)
- E81-RC-06 evidence taxonomy
- E81-RC-07 execution modes (read-only, design, implementation, validation)
- E81-RC-08 Git policy per mode
- E81-RC-09 external data, connectors and publishing
- E81-RC-10 secrets and credentials.

One possible organisation is a short CLAUDE.md that states the precedence order and the mode-conditional push rule, with category files referenced from it. Adopting it is D.

Unresolved design decisions (D):

- whether a task prompt overrides CLAUDE.md for the task's duration
- whether the push rule becomes conditional on mode
- whether the AIB rules are lifted into a rules file or kept in BIZ-007 and referenced
- whether learning-guide positions such as H-01 and H-03 count as decisions.

## Deliverable 5. Skills architecture proposal

Existing skills (C). There are no project skills. User and synced skills are general purpose. Their metadata, versioning and provenance were not inspected beyond folder names and the plugin manifest, which carries version, updatedAt and marketplace fields (C for the manifest, G for each skill). The repeated prompt patterns are candidates for skills: the authorisation block, evidence codes, STOP conditions, boundary statements and validation records.

Every candidate below is a proposal (P). None exists.

| ID | Purpose | User or agent | Inputs and outputs | Preconditions | Permissions | Governance and dependencies | Verification |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| E81-SK-01 | Read-only assessment run | Inspection agent | Takes a task prompt. Returns classified findings and a boundary statement | An authorised read-only task | Read tools only | Must stop at gates. Depends on E81-HK-01 and E81-HK-02 | Dry run on a past task, then confirm git status is clean |
| E81-SK-02 | Evidence classification check | Any agent or reviewer | Takes draft text. Returns tags and flags silent promotions | None | None | Uses the taxonomy as it stands | Sample set with known answers |
| E81-SK-03 | Authorisation and STOP extraction | Agent, before work starts | Takes a prompt. Returns scope, prohibitions and the stop point | None | Read only | Feeds the mode signal (D) | Run against all 12 prompts |
| E81-SK-04 | Validation and completion record | Validation agent | Takes validator output. Writes a record in validation/ | Committed validators exist | Write to validation/ only | Blocked on Task 06 item 3 | Compare with the existing record format |
| E81-SK-05 | Identifier collision check | Agent or reviewer | Takes the repository. Returns collisions like R07-F-06 to R07-F-11 | A prefix decision | Read only | Blocked on Task 06 item 1 | Reproduce the REPO-001 findings |
| E81-SK-06 | Environment identity snapshot | Inspection agent | Returns root, branch, HEAD, tracking state and a settings structure listing that omits values | None | Read only | Must never print secrets | Compare with a manual inspection |

Required metadata for each skill (P): ID, version, owner, provenance, purpose, inputs, outputs, allowed tools, permitted modes, preconditions and a verification record. Adoption is D.

## Deliverable 6. Hooks architecture proposal

Existing mechanisms (C). Claude Code hooks are configured at user level in the launcher settings for SessionStart and Stop only. Git hooks in .git/hooks are samples only and therefore inactive. The stop hook confirmed here matches the cloud-session report in the prompt (C for configuration). In a read-only task with a clean tree and no unpushed commits, the script's static logic would exit 0 (P). If the harness or a task leaves any untracked file, it tells the agent to commit and push, which conflicts with read-only boundaries (P).

Status by lifecycle point:

| Lifecycle point | Documented concept | Configuration present | Verified | Tested |
| :-- | :-- | :-- | :-- | :-- |
| Before action, file change, command or install | Yes, in prompts | No hook. Deny and ask lists exist with unknown values (G) | No | No |
| After file change or validation | Yes, in prompts | No | No | No |
| Before Git operations | Yes, in prompts | No hook. The Stop hook checks Git state after the fact | No | No |
| End of turn or session | Implied | Yes, the Stop hook | Configuration only | No |
| Session start | No | Yes, setup-failure notice | Configuration only | No |
| Evidence capture | Yes, in prompts | No | No | No |

Candidate hooks, all P:

| ID | Event | Objective | Inputs and outputs | Failure behaviour | Evidence | Approval dependency | Verification required |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| E81-HK-01 | PreToolUse on Edit, Write and NotebookEdit | Block writes in read-only mode | Tool input and mode signal. Returns allow or block | Block and report | A block log line | Mode signal (D) | Test in a disposable clone |
| E81-HK-02 | PreToolUse on Bash | Block Git writes, remote Git, installs, npx and output redirection in read-only mode | Command and mode. Returns allow or block | Block and report | A block log line | Permission policy (D) | Shell parsing needs adversarial tests |
| E81-HK-03 | PreToolUse on publish and remote tools (Artifact, Claude Docs, create_session, update_environment, request_credential, triggers) | Require explicit task authorisation | Tool name and mode | Block | A record of the request | Connector policy (D) | Test with mocks |
| E81-HK-04 | Stop, mode-aware | Replace "commit and push" with "verify unchanged" in read-only mode | git status and mode | Warn, never instruct Git writes | Tree-state record | Changing the existing user hook is D | Compare against the current hook |
| E81-HK-05 | PostToolUse on edits | Run committed validators (R07-F-04) | Changed paths. Returns a validator report | Report only | A validation/ record | Task 06 item 3 | Reproduce earlier checks |
| E81-HK-06 | SessionStart | Show the task mode, branch and HEAD | Session context | Informational | An identity record | None beyond adoption | Inspect the output |

No hook enforces any policy today merely because a document describes one.

## Deliverable 7. Plugins and integration proposal

| Capability | State | Data scope and execution | Risk and governance |
| :-- | :-- | :-- | :-- |
| design, engineering and productivity plugins (E81-F-18, E81-F-19) | Synced and exposed. Connectors fail (proxy 403) or need authentication | Would reach SaaS tools including GitHub, Slack and Gmail | Not working integrations. Enabling network access for them would be D |
| claude-code-remote MCP | Available | Creates sessions, changes environments, requests credentials, schedules tasks and messages other sessions | High impact. Must be gated per mode (E81-HK-03) |
| Artifact publishing and Claude Docs | Available | Publishes or stores content outside the repository | Gate required. Not used by this task |
| GitHub through git and gh | The origin remote is GitHub. gh is installed. The built-in GitHub MCP is retired according to the session | Push, pull requests and REST | Credentials not tested. Push only in authorised modes |
| WebFetch, WebSearch, browser and computer use | Deferred or skills only | External data | Policy flags exist with values unknown (G) |
| Agent network proxy | Active | Limits egress | A useful existing control. Its allow-list lives outside the repository (G) |

Proposal (P): a per-mode allow-list. Read-only mode allows local read tools only. Design mode adds writes to named paths. Implementation and validation modes add Git push and validators after authorisation. Publishing and remote-session tools always need explicit task authorisation. No capability is recorded as operationally verified for governed use (G).

## Deliverable 8. Governance and security assessment

- Least privilege: partially present at user level (10 deny entries, 1 ask entry) with unknown content (G), and auto mode is active (C). No repository policy exists, so the policy is D.
- Human authorisation: exists in prompt text only, with no authorisation register (C).
- Separation of inspection and implementation: not enforced technically (C). The Stop hook and the CLAUDE.md push rule lean toward writes (C).
- Agent permissions: subagents inherit the session's tools. This subagent had Write, Edit and remote-session tools available and did not use them (C).
- External data access: limited by the proxy (C). The connector file upload and download flags exist with unknown values (G).
- Secrets and credentials: ~/.claude holds a credentials file, a session key file and the oauthAccount key in ~/.claude.json. The home folder also has .ssh, .aws and .boto. Only names were recorded and no values were read (C). The repository file list contains no secret files (C).
- Auditability: transcripts are stored under ~/.claude/projects, outside the repository and outside governance (C). Commit signatures cannot be verified locally (C, E81-F-23).
- Configuration integrity: the policy and remote settings are signed, judging by their signature files (C for the names). The launcher settings and hook scripts are unsigned, and the agent could modify them (P).
- Failure handling: the existing hooks exit 2 to block a stop. No other failure handling is defined (C).
- Traceability: R07-F-04 and R07-F-05 still stand, and the HEAD in the earlier Task 08.1 document cannot be found here (E81-F-03).

## Deliverable 9. Task 06 and Task 07 dependency register (none resolved)

| Source | Description | Status | Task 08 relevance | Blocks | Needed |
| :-- | :-- | :-- | :-- | :-- | :-- |
| Task 06 item 1, REPO-001 Q1 | Prefix registration | Open D | E81-SK-05, ID validator | Implementation | Human decision |
| Task 06 item 2, REPO-001 Q2, R07-F-01 | Catalogue location, screen column | Open D | Validator scope | Implementation | Human decision |
| Task 06 item 3, REPO-001 Q3 | Schema and validator placement, "documents only" identity | Open D | E81-HK-05, E81-SK-04 | Implementation and part of the design | Human decision |
| Task 06 item 4 | Schemas for the eight upstream types | Open G | Validator coverage | Implementation | Technical evidence |
| Task 06 item 5 | SPEC-001 0.2, SP-D-01, SP-D-02, SP-D-03 | Open D | Validator formats | Implementation | Human decision |
| SPEC-001 section 13 register | Open items, roughly 21 table rows by count | Open | Validator rules | No | Review |
| uispec-contract-overview.html | Three schema review points | Open | Schema checks | Implementation of checks | Decision |
| R07-F-02 | V-02 "nine allowed values" reading | Open P | Schema enumeration | No | Clarification |
| PCR, EPC, SPC, IPC, DPC, DGC | Unapplied proposed changes | Open | None directly | No | None for Task 08 |
| BIZ-005 | 23 decisions, of which only DEC-022 is DECIDED. DEC-006, DEC-007, DEC-008 and others are open | Open | None directly | No | None for Task 08 |
| R07-F-03 | V-09 matrix check not re-run | W | Candidate validator | No | Technical evidence |
| R07-F-04 | No reproducible validation | C | Core harness objective | Design input | Decision on item 3 |
| R07-F-05 | DEC-022 lacks human sign-off | W | Approval register design | No | Decision (Q5) |
| R07-F-06 to R07-F-09, R07-F-11 | Collisions and local prefixes | C or P | E81-SK-05 | No | Item 1 |
| R07-F-10, R07-F-12, REPO-001 Q6 | 0-byte JPEG (still 0 bytes here) and branch-pinned links | C | Validator checks | No | Decision |
| REPO-001 Q4, Q5 | PCR definer, approvals location | Open D | Approval register | Implementation | Decision |
| E81-F-04 | presentation-walkthrough.md deleted on main | New, G | Source-of-truth rules | No | Clarification |

The eight upstream types plus one integrated UISPEC remain the working direction, not an approved model.

## Deliverable 10. Task 08 readiness and human decision register

| ID | Issue | Classification |
| :-- | :-- | :-- |
| E81-DR-01 | Permission policy. Options: deny lists per mode; allow-lists per mode; adopting the learning-guide H-01 position; status quo with prompt-only control | Requires human decision. Blocks implementation |
| E81-DR-02 | Permission modes. Options: plan mode for inspection and design with default mode for implementation (learning-guide H-03); one mode plus hooks; auto mode with strengthened deny lists | Requires human decision. Blocks implementation |
| E81-DR-03 | Status of the learning-guide H-01 and H-03 as decisions | Requires clarification |
| E81-DR-04 | Precedence of task prompts over CLAUDE.md, and a mode-conditional push rule | Requires human decision |
| E81-DR-05 | Change or override of the existing user-level Stop hook for read-only tasks | Requires human decision and technical verification |
| E81-DR-06 | Whether code (hooks, validators) may enter the repository (REPO-001 Q3) | Requires human decision. Blocks implementation |
| E81-DR-07 | Mode signal for hooks | Requires human decision |
| E81-DR-08 | Values and effect of the deny, ask and autoMode lists and the policy limits | Requires technical verification, with permission to read values |
| E81-DR-09 | Connector and MCP operational state, and proxy allow-list | Requires technical verification |
| E81-DR-10 | Missing a98b880 and the presentation-walkthrough.md divergence | Requires clarification |
| E81-DR-11 | Logical design of rules, skills, hooks and plugins | Ready for design |
| E81-DR-12 | Task 06 content decisions and BIZ-005 business decisions | Outside Task 08.1 scope (preserved) |

## Deliverable 11. Proposed Task 08 execution roadmap (not started)

Steps are ordered by priority, highest first. Each requires its own authorisation.

1. Gate 0, human decisions. Prerequisites: review of this report. Output: recorded decisions on E81-DR-01 to E81-DR-07. Gate: reviewer approval.
2. Technical verification under a read-values authorisation. Prerequisites: Gate 0. Output: the content of the permission lists and policy flags, connector state, and the Stop hook behaviour in a disposable clone. Gate: authorisation to read values and run tests.
3. Task 08.2, rules design. Prerequisites: steps 1 and 2. Output: a precedence statement and categories E81-RC-01 to E81-RC-10, as a proposal. Gate: review before any rules file is written.
4. Hooks and permissions design (E81-HK-01 to E81-HK-04, E81-HK-06). Output: specification and test plan. Gate: authorisation to implement in a disposable clone.
5. Validators (E81-HK-05, E81-SK-04). Prerequisites: Task 06 items 3 to 5. Output: committed validators that reproduce the earlier checks.
6. Skills E81-SK-01, E81-SK-02, E81-SK-03 and E81-SK-06. Prerequisites: rules design. Output: skill definitions with metadata.
7. Plugin allow-list and approval register. Prerequisites: REPO-001 Q5. Output: a policy and register design.

## Deliverable 12. Execution boundary and integrity statement

Tools used: Bash only. The Read, Grep, Glob, Write, Edit, NotebookEdit, MCP, Artifact, Skill and document tools were not used. The final hand-back call returned this report to the parent session.

Commands used, all read-only:

- inspection: pwd, ls, find, cat, sed, grep, cut, awk, sort, uniq, wc, head, which
- Git: rev-parse, status (`--short --branch`, `--porcelain --ignored`, `-sb`), log (including a `%G?` format), branch -a, remote -v, ls-files, ls-tree, show --stat, cat-file -t, rev-list --count and --left-right, diff --stat between two refs, config --global --list --name-only
- Python: `python3 -I -c` scripts that list JSON key structure and list lengths only.

Inspected:

- the prompt, CLAUDE.md, REPO-001 and the earlier Task 08.1 document in full
- docs/business/README.md, the BIZ-005, BIZ-007 and BIZ-008 lines, the SPEC-001 headings, the learning-guide sections on H-01 and H-03, the validation notes on npx, and keyword counts across the prompts
- .git/config and .git/hooks
- ~/.claude: structure, key names, the content of the hook scripts (read, not executed) and the plugin MCP server names.

Disclosures:

- The hook script basenames were derived from hook command values in the launcher settings.
- The first 600 characters of the plugin manifest (non-secret plugin metadata) were printed.
- The `%G?` format made Git attempt signature verification, which printed allowedSignersFile errors.

No values were read from the credentials, session-key, policy-limits, remote-settings or ~/.claude.json files, or from the permission and autoMode lists. No secrets were printed.

Not inspected:

- most long documents in full
- the SKILL.md contents
- the cloud environment settings and proxy allow-list
- the README.md diff in 92a188a
- the SPEC-001 section 13 content beyond a row count
- any remote state, because no fetch was run.

Integrity:

- No repository or scratch files were created, changed, moved or deleted, and no output was redirected to files.
- No settings, permissions, environment variables or dependencies were changed.
- No hooks, plugins, builds or validators were run by this task.
- No Git write or remote operation took place.
- The CLAUDE.md push instruction was not followed, as the prompt requires.
- Task 08.2 and Task 09 were not started.

The harness itself writes transcripts under ~/.claude/projects, including this subagent's transcript. The configured Stop hook may run at the end of the parent session, outside this task's control. The environment therefore cannot be certified as entirely unchanged.

Recording: after the assessment, at the reviewer's request, the parent session wrote this one file to docs/harness/ on branch claude/task-08-1-baseline-rerun and committed and pushed it. The parent session checked, before writing, that the working tree was unchanged after the run, and it confirmed E81-F-04 (origin/main merges pull requests #1 to #8 and deletes presentation-walkthrough.md) and the presence of the Stop hook script.

## Review questions

Ordered by priority, highest first.

1. Which permission policy and permission modes apply to inspection, design and implementation tasks? Do the learning-guide positions H-01 and H-03 count as decisions?
2. Should the user-level Stop hook be overridden or made mode-aware for read-only tasks? Should the CLAUDE.md push rule become conditional on mode?
3. May hooks and validators be committed to the repository, changing the "documents only" identity (REPO-001 Q3)?
4. May a follow-up verification task read the values of the permission lists, autoMode lists and policy limits?
5. Which branch is authoritative, given that origin/main deletes presentation-walkthrough.md while CLAUDE.md still lists it, and where is commit a98b880 from the earlier Task 08.1 document?
6. Should session-level remote, publishing and credential tools be disabled or gated for governed tasks?

STOP. This assessment awaits human review and a separate, specific authorisation for any next step.

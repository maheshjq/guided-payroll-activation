# Task 8.1 — Engineering Harness Baseline Assessment (session response, preserved)

| Attribute | Value |
|---|---|
| Task | Task 08 — Engineering Harness: Rules, Skills, Hooks and Plugins; activity 8.1 (baseline assessment and architecture planning) |
| Status | DRAFT — historical evidence for human review. Not VALIDATED or APPROVED (README §3). |
| Original date | 2026-12-02 (response timestamp 2026-12-02T10:48:49.383Z) |
| Recorded | 2026-12-03 under AUTH-038 (decision HRD-025) |
| Original authorisation | Reviewer's in-chat reply 'authorised' (2026-12-02) to the Task 8.1 brief: read-only inspection, response-only output. Recorded retrospectively in HRD-025 and AUTH-038. |
| Source | Claude Code session transcript `4110c889-b344-4d88-9f9b-25d5e1f192ac.jsonl`, assistant message `a53b4165-bce0-46bd-bc76-527090154eba` (kept outside the repository, under the user's Claude Code project folder) |
| Body integrity | SHA-256 of the body below (UTF-8, from the line after the marker comment to the end of the file, excluding the single final newline added when saving): `29969fcd5f73d5b6081df6a0b16b5b909eb1663e83d8fb924ceaf9870d66e336` |
| Prepared by | Claude Code (AI-assisted, for human review) |

**How to read this file.** Everything below the marker is the 2026-12-02 response, reproduced unchanged. It reflects the environment and governance records on that date, and the labels in it (F-, SK-, HK-, H8-) are local to that response. Later corrections are **not** made in place. Known later developments:

- The response says the 8.1 authorisation was "not recorded in GOV-001". It is now recorded retrospectively (HRD-025, AUTH-038).
- H-01 and H-03 are noted in HRD-025 as stated in the brief. They are **not** recorded as decisions.
- The Task 07 outputs now exist: `validation/task-07-reconnaissance-report.md` and `docs/repository/REP-001`, `REP-002` (AUTH-037). That resolves H8-13 in part; PCR-035 (REP prefix) is PROPOSED.
- REP-001 and REP-002 don't yet list this file.
- Task 8.2 and any harness implementation remain unauthorised.

<!-- BEGIN VERBATIM TASK 8.1 RESPONSE (2026-12-02) -->
# Task 8.1: Engineering Harness Baseline Assessment and Architecture Plan

You authorised this in chat ("authorised"). That authorisation is not recorded in GOV-001: the latest entry is AUTH-036, which excludes Task 08. I made no changes. Everything below is in this response only, and every "F-", "SK-", "HK-" and "H8-" label exists only here.

**Two boundary issues you should know first:**
1. **The session was still in auto mode.** The environment context for this session says auto mode is active, which conflicts with your H-03 direction (no auto mode for governed work). Nothing was written, but I couldn't switch modes myself.
2. **I couldn't fully honour "do not execute hooks".** A company-managed hook configuration fires on every tool call (F-D01), whether I want it or not.

## Deliverable 1: Executive Baseline Assessment

**Identity:** the reported root is the active workspace. The repository is on branch `main` at `4e9a21f`, the same commit recorded in the Task 06 report. The working tree is unchanged since Task 06/07: GOV-001 modified; SAD-011, SAD-012 and the Task 06 report untracked.

**Existing harness:** almost none at project level.
- **Rules:** the only rule source is `CLAUDE.md`. There is no `.claude/` folder in the repository, so no project settings, hooks, skills or agents, and no `.mcp.json`. There are no Git hooks and no CI.
- **Settings:** the controls that do exist are user-level and company-managed (details in Deliverable 2).

**Findings that matter most**
1. **H-01 (least privilege) isn't technically enforced.** There are no deny or ask rules anywhere. Protection depends on the session mode and permission prompts.
2. **The H-03 "environment mismatch" is real and visible.** The user settings' `autoMode.environment` describes a different repository (`…\2026\Wiley`, "no remotes", "0 tracked files"). This repository has a remote and tracked files.
3. **The managed Zscaler hooks point to an executable that doesn't exist** at the configured path, so their actual behaviour can't be determined.
4. **Validators still live in a temp scratchpad** (risk G-05). Their hashes were not re-checked this turn.

**Readiness:** **ready for design; not ready for implementation.** Implementation is blocked by:
- an unrecorded Task 8 authorisation and unrecorded H-01/H-03;
- the auto-mode and environment mismatch;
- open Task 6 location decisions (D-T6-03, D-T6-05);
- the unknown behaviour of the managed hooks.

## Deliverable 2: Existing Capability Inventory

Evidence classes: C confirmed (directly inspected), W working baseline, A assumption, G information gap, D decision, P proposal.

**Repository and environment findings (Workstream A)**

| ID | Observation | Method | Class | Limitation / relevance |
|---|---|---|---|---|
| F-A01 | Top level is `C:/Users/LBALASURIYA/Documents/2026/ai-native-customer-onboarding-banking`, which is the session's working directory | `git rev-parse --show-toplevel` | C | — |
| F-A02 | Branch `main`, HEAD `4e9a21f`. Remote `origin` = git.virtusa.com project URL. | Read-only git, `--no-optional-locks` | C | No fetch, so divergence from the remote is unknown (G) |
| F-A03 | Status: ` M` GOV-001; `??` SAD-011, SAD-012, `validation/task-06-validation-report.md`. No other changes. | Same | C | Matches the Task 06/07 baseline |
| F-A04 | Folders: `docs/{architecture,business,diagrams,governance,operations,solution}`, `tools/task-02/templates`, `validation`. No `.claude/`, `.mcp.json`, `.gitignore`, `.github/`, nested CLAUDE.md or pre-commit config. | `find` | C | No project-level harness |
| F-A05 | `.git/hooks` holds only `*.sample` files. Local git config has no hooks path. | `ls`, `git config --local` | C | No Git-level control |
| F-A06 | **No Task 7 repository map exists as a file.** Task 7 was response-only (AUTH-036). | `find`; GOV-001 | C | The Task 7 baseline exists only in conversation history; this turn has a summary of it, not the full report (G) |
| F-A07 | Missing records: completion records for Tasks 03, 04 and 06; a Task 05 validation report | `ls validation` | C | Evidence gaps |
| F-A08 | Task status documents disagree. CLAUDE.md §3 says Tasks 05–15 are "Not authorised", but GOV-001 has AUTH-031 to 036. §11 lists only SAD-001 to 007. README §2 ends at the Task 04 report; README §7 covers Task 01 only. | Read | C | Rule-consistency gap |
| F-A09 | Tooling: Claude Code 2.1.334, git 2.55.0, Python 3.13.2 (PyYAML in user site-packages), Node 26.13.0 | `--version` | C | Installed does not mean approved |
| F-A10 | User `autoMode.environment` names the trusted repository as `C:\Users\LBALASURIYA\Documents\2026\Wiley`, with "no remotes" and "0 tracked files" | Read `~/.claude/settings.json` | C | **This is the H-03 environment mismatch.** Auto mode's safety judgement is calibrated to the wrong repository. |
| F-A11 | This session ran in auto mode | Session environment context | C (self-observed) | Conflicts with H-03 |

**Capabilities**

| Mechanism | Item | Evidence | State | Verified? |
|---|---|---|---|---|
| Rules | `CLAUDE.md` (project, 12 sections, DRAFT), SHA `86f955fe…` | Read | Present, loaded | Loaded into the session (C); human review pending |
| Rules | `~/.claude/CLAUDE.md` | `ls` | Present, 0 bytes (empty) | C |
| Rules | Auto memory (`MEMORY.md` and 2 notes) | Read | Loaded each session | C. It's agent-written, so not a governed rule. |
| Rules | README §3 status model, §5 ID conventions | Read | Documented policy | C |
| Permissions | User `allow`: `Bash(git status)`, `Bash(git diff:*)`, `Read`, `Glob`, `Grep`. **No `deny` or `ask` rules.** | Read | Configured | Effect not tested (G) |
| Permissions | Project `allowedTools: []` (`~/.claude.json`); no project settings file | python (selected keys only) | Configured, empty | C |
| Settings | User `env.LAB_LAYER_USER = "user-global"` | Read | Present | Purpose unknown; looks like a lab leftover (A) |
| Policy | `policy-limits.json`: remote control, connector upload/download, computer use and web-search MCP isolation all `allowed: false` | Read | Org policy present | Enforcement not tested |
| Hooks | Managed `C:\Program Files\ClaudeCode\managed-settings.json`: Zscaler AI Protect hook on **27 events** with matcher `""` (all), including PreToolUse, PostToolUse, UserPromptSubmit, SessionStart, ConfigChange and FileChanged. `required: true`, `allowDisable: false`. | Read | Configured | **The executable `zscaler-ai-protect.exe` is not in `C:\Program Files\ZscalerAIProtect`.** Behaviour unknown (G). |
| Hooks | Project or user hooks | Read | None | C |
| Skills | Project skills | `find` | None | C |
| Skills | User-synced Anthropic skills (docs, docx, pdf, pptx, xlsx, skill-creator, deep-research, morning, import-memory, browser and computer-use helpers) | `ls`, manifest | Available | Not project-governed |
| Skills | Built-in session skills (code-review, simplify, update-config, fewer-permission-prompts, ship, steward, loop, schedule…) | Session listing | Available | Several write settings or Git (update-config, fewer-permission-prompts, ship) |
| Plugins | `playwright@claude-plugins-official`, scope **project**, path `…\2026\WF-TXN - AI Native` | `installed_plugins.json` | Installed for **another project only** | Not enabled here. CLAUDE.md §10 isolation applies. |
| Plugins | Marketplace `claude-plugins-official` (GitHub `anthropics`) | `known_marketplaces.json` | Known | — |
| MCP | Global `mcpServers: []`; project `[]`; no `.mcp.json` | python | None configured | C |
| Session tools | Artifact (claude.ai publishing), WebSearch, web-fetch agent, Agent subagents, Workflow, Chrome/browser skills | Harness tool list | Available to the agent | These are external data paths, and no project rule restricts them (except CLAUDE.md §10 and this brief) |
| Integration | Git remote via Git Credential Manager (`credential.helper=manager`) | Global config (secrets filtered) | Configured | A push is technically possible (not tested) |
| Agents | Main session plus subagent types (Explore, Plan, general-purpose…) | Harness | Available | No project agent definitions |
| Generator | `tools/task-02/build_task02.py` and template (HRD-010, AUTH-020) | `ls` | Present, governed | Not run |
| Validators | `validate_task01.py`, `validate_task02.py` in scratchpad `…\Temp\claude\8169f20ddbc8a86c\3e433338-…\scratchpad\recovered\` | `find` | Present outside the repository (CLAUDE.md §10) | Hashes **not** re-checked this turn (G). No Task 03–06 validators exist. |
| Evidence | `validation/` reports; GOV-001 hashes; session transcripts and file history in `~/.claude/projects`, `~/.claude/file-history` | `ls` | Present | Transcripts are outside governance |

## Deliverable 3: Proposed Engineering Harness Architecture (P)

```text
 L0  ORGANISATION-MANAGED (outside project authority, observe only)
     managed-settings.json (Zscaler hooks, required) · policy-limits.json
          │ constrains
 L1  HUMAN GOVERNANCE AUTHORITY ── GOV-001 (HRD/AUTH) · GOV-002 (PCR)
          │ authorises (an AUTH per activity)        ▲ evidence for review
 L2  RULES ── CLAUDE.md (binding) → [P] scoped rule files / sections
          │ informs                                   │
 L3  PERMISSIONS ── [P] project .claude/settings.json: deny > ask > allow
          │ technically bounds                        │
 L4  HOOKS ── [P] project hooks (pre-write, pre-bash, post-write, stop)
          │ enforce / record                          │
 L5  SKILLS ── [P] reviewed procedures (preflight, ID check, hash check…)
          │ invoked by                                │
 L6  AGENTS ── main session (Plan mode → inspection; Default → authorised
          │     implementation, per H-03) · subagents inherit bounds
          │ may call (default: none)                  │
 L7  PLUGINS / MCP / EXTERNAL ── none enabled; each needs its own AUTH
          ▼                                           │
 L8  EVIDENCE ── validation/ reports · hash register · completion records
```

| Layer | Design-time role | Execution-time role | Human approval boundary |
|---|---|---|---|
| L1 | Defines the scope of each task | — | All authorisations |
| L2 | States what agents may do | Loaded every session | Changes go through CLAUDE.md §8 |
| L3 | Least privilege (H-01) | Blocks or prompts on each tool call | Changes need a recorded decision |
| L4 | Encodes the checks | Runs on events, fails closed for protected paths | Each hook needs authorisation and testing |
| L5 | Repeatable procedures | Run on request only | Skill review before use |
| L6 | — | Does the work inside L3/L4 | Mode choice (H-03) |
| L7 | — | External calls | One authorisation per integration |
| L8 | Evidence format | Outputs captured, hashes recorded | Human sets VALIDATED/APPROVED (README §3) |

**Principles (P)**
- Enforcement belongs in **permissions first** (deterministic), hooks second, rules third (advisory).
- When a hook fails, it should block. It shouldn't allow by default.
- L0 is never modified from the project.
- Engineering-time controls stay separate from runtime AI (CLAUDE.md §6).
- **Where harness files live** is a D item tied to D-T6-03 and D-T6-05, and to CLAUDE.md §10 ("validators outside the project"). It's left open here.

## Deliverable 4: Rules Architecture Proposal

**Rule order as configured in this environment:**
- Managed settings, then user settings. There is no project settings file.
- For instructions: user `CLAUDE.md` (empty), then project `CLAUDE.md`, then auto memory.
- No directory-level instructions exist.

The precedence among these is Claude Code's documented behaviour. I didn't test it here (A).

**Gaps**

| Gap | Detail | Class |
|---|---|---|
| R-G01 | CLAUDE.md §3 and §11 and README §2 and §7 lag GOV-001 | C |
| R-G02 | CLAUDE.md §6 describes hooks "blocking edits to baselined artifacts" that don't exist | C (documented concept only) |
| R-G03 | No rule restricts external publishing or search tools (Artifact, WebSearch); only §10 (isolation) and the task briefs do | C |
| R-G04 | H-01 and H-03 aren't recorded anywhere in the repository | C |
| R-G05 | Auto memory influences behaviour but is agent-written and ungoverned | P risk |
| R-G06 | No rule says how to treat the uncommitted state (GOV-001 entries since HRD-021) | C |

**Proposed categories (P):**
- RC-1 project identity and isolation;
- RC-2 task authorisation gates;
- RC-3 governance writes (GOV-001/002 add-only);
- RC-4 evidence and status (README §3);
- RC-5 banking and AI boundaries (AIB);
- RC-6 tool and external-data use;
- RC-7 Git operations;
- RC-8 validators and tooling location.

**Organisation options (D):**
- (a) keep a single CLAUDE.md with sections per category;
- (b) CLAUDE.md as an index plus scoped rule files.

**Questions for you:**
- Does GOV-001 or CLAUDE.md win when they conflict? Today GOV-001 does in practice; that's in my memory, not in a rule.
- Should auto memory be allowed for governed work?

## Deliverable 5: Skills Architecture Proposal

**Existing:** no project skills. The available general-purpose skills aren't governed for this project. Procedures that already behave like skills:
- the CLAUDE.md §9 protocol;
- the validator-recovery procedure in my memory;
- `build_task02.py`.

**Metadata every skill would need (P):** id, version, owner, purpose, inputs, outputs, preconditions, the permissions it needs, whether it may write, the evidence it produces, the source authority it relies on, and a review status.

| ID (P) | Purpose | Inputs → outputs | Preconditions | Permissions | Governance constraints / dependencies | Verification |
|---|---|---|---|---|---|---|
| SK-01 Task preflight | Confirm an authorisation exists, the mode, git state and baseline hashes | GOV-001, git → readiness note | — | Read, git read | Read-only | Compare against a manual check |
| SK-02 ID integrity | Check that every cited ID exists | Artefact → missing-ID list | — | Read | Replaces the ad-hoc V-01 checks | Seeded test cases |
| SK-03 Hash register check | Compare artefacts against GOV-001 hashes | GOV-001 → mismatches | — | Read, sha256 | — | Known-hash fixture |
| SK-04 Governance-entry drafter | Draft HRD/AUTH text **in the response only** | Decision → YAML text | Human decision given | None (no write) | Add-only rule | Human review |
| SK-05 PCR drafter | Draft GOV-002 entries | Change → PCR text | — | None | CLAUDE.md §8 | Human review |
| SK-06 Validation-report composer | Assemble the report from check outputs | Results → markdown | An AUTH that allows writes | Write to `validation/` | Never claims a pass it didn't observe | Diff review |
| SK-07 Task 6 reference check | Check UISPEC → upstream references | SAD-012 → findings | **D-T6-05, J-5** | Read | Blocked until those decisions | — |

None of these exists, is installed or is approved.

## Deliverable 6: Hooks Architecture Proposal

**State of each lifecycle point.** Every point has the managed hook configured (state 2) but no project hook, and none is technically verified, tested or established:

| Lifecycle point | State |
|---|---|
| Before an engineering action | Configured (managed hooks: SessionStart, UserPromptSubmit) |
| Before a file is changed | Configured (PreToolUse, all tools) |
| Before a command runs | Configured (PreToolUse) |
| Before a dependency install | Configured (PreToolUse); no install-specific logic seen |
| After a file is changed | Configured (PostToolUse, FileChanged) |
| After validation | Configured (generic PostToolUse) |
| Before Git operations | Configured (PreToolUse); no `.git/hooks` |
| Evidence and governance checks | Configured (generic) |

**Why the managed hooks are only configured, not verified.** The executable they call is missing, so whether they no-op, error or block is unknown (G). Nothing visibly blocked any call this session. That suggests non-blocking behaviour, but it's an inference (A). The hooks also likely send tool inputs to a third-party security agent (A). That has data-handling implications, and the organisation owns them.

| ID (P) | Event / matcher | Control objective | Fails by | Evidence produced | Human dependency | Verification needed |
|---|---|---|---|---|---|---|
| HK-01 | PreToolUse: Write, Edit | Block edits to baselined or approved paths unless an active AUTH names them | Block | Denial log | AUTH lists paths | Test in an isolated worktree |
| HK-02 | PreToolUse: Bash | Block package installs, git write commands and network tools | Block | Denial log | Exceptions via AUTH | Command corpus test |
| HK-03 | PostToolUse: Write, Edit | Record path and SHA-256 of each changed file | Warn | Hash log | — | Compare against manual hashes |
| HK-04 | Stop | Remind of the CLAUDE.md §9 stop gate; flag unreported changes | Warn | Summary | — | Scenario test |
| HK-05 | SessionStart | Show the latest AUTH and its scope | Warn | Context note | — | — |
| HK-06 | PreToolUse: WebFetch, WebSearch, Artifact | Block external data paths during governed work | Block | Denial log | Per-task allowance | Test |
| HK-07 | ConfigChange | Flag settings drift | Warn | Drift note | — | Test |

Open questions:
- How project hooks interact with the required managed hooks (ordering, combined behaviour) is unverified (G).
- HK-01, HK-02 and HK-06 could be done more reliably as **permission deny rules** (D).

## Deliverable 7: Plugins and Integration Proposal

| Capability | Installed | Available | Configured | Connected | Permissioned | Verified working | Risk |
|---|---|---|---|---|---|---|---|
| Playwright plugin | Yes, for another project | — | Not for this repository | No | No | No | Cross-project leakage (§10) |
| Official marketplace | — | Yes | — | — | — | — | Supply chain |
| MCP servers | None | — | None | — | — | — | — |
| Git remote (git.virtusa.com) | — | — | Yes | Not tested | Credential manager | No | Accidental push |
| Artifact / WebSearch / web-fetch | Built-in | Yes | No project rule | Not used this task | Per prompt | No | Sends data externally |
| Zscaler AI Protect | Partially (binary missing) | — | Managed | Unknown | Required | No | Unknown behaviour; data to a security agent |
| IDE integration (`~/.claude/ide`) | Present | — | Not inspected (G) | — | — | — | — |

**Proposal (P):**
- **Deny by default.** No plugin or MCP server for Task 8 unless a separate authorisation names it, with its data scope, permissions and a removal path.
- **Don't reuse or enable the Playwright plugin from the other project.**
- A later "integration register" in the harness would record each item's state using the columns above.

## Deliverable 8: Governance and Security Assessment

No compliance is claimed.

| Area | Finding | Class |
|---|---|---|
| Least privilege (H-01) | Accepted as a design decision only. The technical state is allow-only with no deny rules. `Write`, `Edit` and arbitrary Bash are governed by mode and prompts. | C gap |
| Human authorisation | Strong on paper (GOV-001). The Task 8.1 authorisation and H-01/H-03 are unrecorded. | C gap |
| Inspection vs implementation (H-03) | Not enforced. The session ran in auto mode. | C deviation |
| Agent permissions | Subagents and Workflow are available with no project restriction | C |
| External data access | Publishing, web and browser tools are available. Org policy blocks remote control, connector file transfers and computer use. Nothing blocks Artifact or WebSearch. | C |
| Secrets | `~/.claude/.credentials.json` exists (**not read**). Git credentials sit in Credential Manager. There's no secrets rule in CLAUDE.md. | C / G |
| Auditability | GOV-001 hashes plus `validation/` reports. Session transcripts sit outside the repository and are ungoverned. Six GOV-001 entries are uncommitted. | C |
| Configuration integrity | Settings files aren't hashed or recorded. `autoMode.environment` describes the wrong repository. | C gap |
| Failure handling | Managed hooks are configured but their failure behaviour is unknown. Validators live in temp (G-05). | G |

## Deliverable 9: Task 6 and Task 7 Dependency Register

All of these stay open. None is resolved here.

| Source | Description | Status | Task 8 relevance | Blocks |
|---|---|---|---|---|
| D-T6-02 | ID registration | Open; not located as a defined item | The ID-check skill (SK-02) and README §5 prefixes | Implementation of SK-02 |
| D-T6-03 | Where specification artefacts live | Open | Hook path scopes (HK-01) | Hook implementation |
| D-T6-05 | Where schemas and validators live | Open | SK-07; conflicts with CLAUDE.md §10 | Validator and skill implementation |
| D-T6-07 | Upstream payload schemas | Open | None directly (WD-02 is reference-only) | — |
| D-T6-08 | Adoption of v0.2 corrections | Open | Which Task 6 version the harness checks | SK-07 |
| J-5 / J-6 / J-7 / J-8 | Disposition vocabulary; AI content representation; correction mechanism; remaining decisions | Open | J-7 decides whether CR fixes come through the harness | Task 6 checks |
| CR-01 to CR-15 | SAD-011/012 corrections (including CR-10 false parser claim, CR-11 temp files, CR-12 SAD-006) | Recorded, not applied | Evidence-quality lessons for the harness | — |
| T6-OI-01 to 12, C-01/02/05, DEC-006/007, LOCAL-Q-03 | Carry-forwards | Open | None directly | — |
| T6-F01 to F07, T6-Q-01/02, G-T6R-01/02 (P-T6R-02 is a proposal only), U-R04, the "v0.2 model" | **Not located in the inspected scope** | Kept as you reported them | Unknown | — |
| Eight-plus-one direction, WD-01 to WD-04 | Working direction; SAD-011/012 still use the 9-family model, v0.1.0 DRAFT | Not recorded (J-1) | The harness must not assume either model is approved | — |
| Task 7 findings and maps | Your working reconnaissance baseline, response-only, no file | Accepted by you, not recorded | The harness map source | Design (the map must be re-created or recorded) |
| H-01, H-03 | Your accepted design decisions | Not in GOV-001; not technically implemented | Core | Implementation |
| Uncommitted state | GOV-001 (HRD-021 to 023, AUTH-034 to 036) and the Task 06 files | Uncommitted | Baseline for hash checks | Implementation |
| CLAUDE.md §3/§11 lag | Status drift | Open | Rules layer | — |

## Deliverable 10: Task 8 Readiness and Human Decision Register

| # | Issue | Classification |
|---|---|---|
| H8-01 | Record Task 8 (and 8.1) authorisation, H-01 and H-03 in GOV-001 | Requires human decision; blocks implementation |
| H8-02 | Fix the `autoMode.environment` text, or stop using auto mode | Requires human decision (user settings, outside the repository); blocks implementation |
| H8-03 | Managed Zscaler hook behaviour and the missing binary | Requires technical verification (organisation IT); outside Task 8.1 scope to fix |
| H8-04 | Where harness and validator files live (D-T6-03, D-T6-05, CLAUDE.md §10) | Requires human decision; blocks implementation |
| H8-05 | Rules organisation, option (a) or (b) | Requires human decision; ready for design |
| H8-06 | Permission baseline (deny/ask list) | Ready for design; blocks implementation until approved |
| H8-07 | Candidate hooks HK-01 to 07 | Ready for design; requires technical verification |
| H8-08 | Candidate skills SK-01 to 06 (SK-07 blocked) | Ready for design |
| H8-09 | Plugin and MCP policy (deny by default) | Requires human decision |
| H8-10 | Commit the outstanding governance and Task 06 files | Requires human decision |
| H8-11 | Move validators out of temp (risk G-05) | Requires human decision |
| H8-12 | Source of the Task 6 labels I couldn't locate | Requires clarification |
| H8-13 | Task 7 map not stored in the repository | Requires human decision |
| H8-14 | Whether auto memory may be used for governed work | Requires human decision |

## Deliverable 11: Proposed Task 8 Execution Roadmap (P, nothing executed)

| Step | Activity | Prerequisites | Output | Gate |
|---|---|---|---|---|
| 8.2 | Governance record: authorise Task 8, record H-01/H-03, decide H8-02, H8-10, H8-11 | Your decisions | GOV-001 HRD/AUTH entries | Your approval |
| 8.3 | Fix the environment yourself: the `autoMode.environment` text and the mode choice; ask IT about H8-03 | 8.2 | Confirmed environment | Your confirmation |
| 8.4 | Harness design document: rules, permissions, hooks, skills, integrations; location per H8-04 | 8.2, H8-04 | DRAFT design artefact | Review |
| 8.5 | Implement the permission baseline (project `.claude/settings.json`) | 8.4 approved; a write AUTH | Settings file plus hash | Default mode with prompts; review |
| 8.6 | Hooks: build and test in an isolated worktree, then adopt | 8.5 | Hook scripts, test evidence | Test evidence reviewed |
| 8.7 | Skills: SK-01 to 06 | 8.4 | Skill files | Review |
| 8.8 | Validation and completion record | 8.5 to 8.7 | `validation/task-08-*` | Your acceptance |

Task 9 stays out of scope.

## Deliverable 12: Execution Boundary and Integrity Statement

**Inspected**
- Repository: git identity, status, remote and local config; the folder tree; `.gitattributes`; README headings and §2, §3 and §7; GOV-001 by search; GOV-002 PCR statuses; the `tools/` and `validation/` listings.
- Outside the repository, read-only:
  - `~/.claude` (listing, `settings.json`, the `.bak-lab` file, remote settings, policy limits, the plugin registries, the skills manifest);
  - selected keys of `~/.claude.json`;
  - the managed settings file;
  - the `ZscalerAIProtect` folder listing;
  - global git config, with credential values filtered out;
  - a search of temp for validators.

**Not inspected**
- `~/.claude/.credentials.json` (deliberately), the `daemon`, `ide` and `sessions` folders, and plugin cache contents.
- The full CLAUDE.md beyond what's already in context, and the full Task 7 report text.
- How hooks or permissions actually behave, and the validator hashes.

**Methods:** Bash with `pwd`, `ls`, `find`, `cat`, `sed`, `grep`, `sha256sum`, `git --no-optional-locks` (read-only), `--version` checks, and `python -B -E -P` with inline code that printed selected keys only. Grep tool. No setup scripts, generators, validators or network calls.

**Changes:** none.
- No files were created, changed or deleted, inside or outside the repository. No scratch files.
- Hashes unchanged:
  - GOV-001 `3308713b…`
  - GOV-002 `52468506…`
  - CLAUDE.md `86f955fe…`
  - README `04333f2b…`
- No changes to settings, permissions, dependencies or environment variables. No Git write, fetch or remote access. Memory was not updated.

**Boundary exceptions (disclosed)**
1. The managed hooks are configured to fire on every tool call, so they almost certainly ran during this inspection without my choosing. Whether they did anything is unverified.
2. The session ran in auto mode, contrary to H-03.
3. The authorisation for this task exists only in chat.

**Could not verify**
- Hook behaviour and permission enforcement.
- Remote divergence.
- Validator integrity.
- The Task 7 report details.
- The Task 6 labels I couldn't locate.

Task 8.2 and Task 9 were not started. I've stopped here for your review.

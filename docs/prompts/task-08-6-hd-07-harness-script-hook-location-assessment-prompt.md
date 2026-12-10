# HD-07: Harness Script and Hook Location Assessment

## Human authorisation

I authorise a read-only assessment, for the guided-payroll-activation repository, of where future Claude Code harness Hooks and any supporting scripts for the Repository Assurance Assistant (RAA) should be located, and whether they are needed at all, subject to these restrictions:

1. Read-only inspection of the repository, the installed Claude Code version and its locally available documentation, in Plan mode. Do not use Auto mode (HRD-003).
2. Reading hook configuration (event names, matchers, command paths) in project, user and managed settings is permitted. Do not print environment variables, tokens, credentials or the contents of hook scripts. Name a script by its path only.
3. Response-only reporting in the Claude Code session. No report is written to the repository (RAA-D5).
4. No file creation, modification, deletion, movement or renaming, and no scratch or temporary files.
5. No .claude/ directory, Hook configuration, Skill, script or validator file is created.
6. No change to CLAUDE.md, GOV-001, README.md, REPO-001, settings, permissions or operating mode.
7. No hook or script is executed or tested, and no dependency, package or plugin is installed, including through npx.
8. No network fetch of documentation. If behaviour cannot be verified from local sources, record it as an information gap.
9. No Git write or remote Git operations.
10. No implementation and no Task 08.3 activity.

This authorisation covers this assessment only. Stop if the inspection cannot be done within these boundaries.

---

## Objective

Assess whether the approved RAA design needs Hooks or executable supporting scripts, compare where they could live, and recommend a disposition for HD-07.

HD-07 is the learning guide's label for this question. No HD-07 record exists in this repository. The disposition you propose is a recommendation for the reviewer, not a decision.

## Governing context

Use the current repository state as the source of truth. The learning guide cites identifiers from another project. Use these equivalents:

| Guide reference | Use in this repository |
| :-- | :-- |
| HRD-027, HRD-028 (H-01, H-03, Auto-mode restriction) | GOV-001 HRD-002 and HRD-003 |
| HRD-029 (RAA-D1 to RAA-D6) | GOV-001 HRD-010, with HRD-011 and AUTH-002 |
| HRD-030 (HD-05 deferred) | GOV-001 HRD-012 and AUTH-003: the Active-Scope Manifest is deferred; GOV-001 is the single source of authority for scope |
| HRD-031 (HD-06 Option C) | GOV-001 HRD-013 and AUTH-004: root CLAUDE.md only, unchanged; RAA constraints live in SKILL.md procedures and cite GOV-001 |
| AUTH-044 | AUTH-004. It covers only its GOV-001 update and does not authorise this assessment's outcome |
| CLAUDE.md sections 6, 8, 9 and 10 | CLAUDE.md has no numbered sections and no governance, tooling or validator-location section. Use "What this repository is" (documents and diagrams only, no application code, build or tests), "Diagrams" (the SVG is a standalone generated file) and "Git". Record the missing section as a gap |
| D-T6-05 (specification, schema and validator location) | REPO-001 review question 3 (should validators and schemas be committed to the repository, changing its documents-only identity) and E81-DR-06 (whether code may enter the repository). Both are open |
| HD-08 (evidence-log location) | No record. Consider RAA-D5 (session-only reports) and REPO-001 R07-F-04 (validation evidence exists only as reports) |
| HD-12 (GOV-001 versus CLAUDE.md precedence) | No record. Consider E81-DR-04 (precedence of task prompts over CLAUDE.md) and HRD-012 |
| GOV-002 and PCRs | There is no GOV-002. PCRs live in the documents that define them, for example validation/task-01-completion-record.md and ARC-007 |
| REP-001, REP-002 | docs/repository/REPO-001-repository-architecture-and-maps.md |
| Task 8.2 assessment report | None exists. The Task 08.2 work here is the HD-01 reconciliation recorded in GOV-001 |

Also use the Task 08.1 assessment (docs/harness/task-08-1-engineering-harness-baseline-assessment.md): E81-F-10, E81-F-11 (the user-level Stop hook that asks for commit and push), E81-F-16, E81-F-28 and E81-DR-05, E81-DR-06, E81-DR-07 (mode signal for hooks) and E81-DR-11. HRD-012 and HRD-013 record managed hooks from zscaler-ai-protect, including an InstructionsLoaded event, whose effect is unknown.

The RAA design is limited to reviewed, text-only Skills and Rules in the main session (RAA-D1, RAA-D3). RAA-D3 excludes validator and check scripts from the initial scope.

## Pre-checks

1. Confirm the session mode, and stop if it is Auto mode.
2. Confirm the repository path, and run a read-only Git status. Record any files already modified or untracked.
3. Confirm that GOV-001 holds HRD-002, HRD-003, HRD-010 to HRD-013 and AUTH-002 to AUTH-004. If any is missing, stop and report.
4. Record the Claude Code version and where you ran. HRD-013 notes the CLI on PATH is 2.1.332 and the VS Code extension bundles 2.1.335. Note which one you are, and any difference.

## Assessment activities

### A. Existing requirements

Read CLAUDE.md, GOV-001, REPO-001 (sections 9 to 14 and the review questions), the Task 08.1 assessment and README.md. Identify the exact constraints on scripts, Hooks, validators, tooling and repository-local files. Do not decide REPO-001 question 3 or E81-DR-06.

### B. Installed Claude Code environment

From the installed version and local documentation only, determine: supported Hook mechanisms and event types; whether a Hook can run without a script file (an inline command); how Hook commands are configured and at which levels (project, user, managed); whether external script paths are supported and under what constraints; and how permissions and operating mode affect Hook execution. List the Hooks already configured at each level, by event and command path. Do not assume a capability because another version or environment has it. Mark each point C, W, A, G, D or P.

### C. Compare location options

1. External tooling location: scripts outside the repository.
2. Project-local tooling location: scripts in a controlled repository directory.
3. Hook configuration without supporting scripts, where technically feasible.
4. Hybrid: Hook configuration in the project, scripts outside the repository.

For each, assess compliance with the CLAUDE.md documents-only rule, compatibility with the open REPO-001 question 3 and E81-DR-06, security and least privilege (HRD-002), portability and maintainability, version and change control, evidence and auditability, whether it creates another source of scope or authority beside GOV-001 (HRD-012), and whether it supports the approved RAA design. Note that a project-level Hook configuration would sit under .claude/, which HRD-012 and HRD-013 do not create. Do not assume any option is approved.

### D. Unresolved dependencies

Assess explicitly, without resolving any of them:

- Whether the current RAA design needs executable scripts or Hooks at all, given RAA-D3.
- Whether HD-07 can be decided independently of REPO-001 question 3 and E81-DR-06.
- Whether the evidence-log question (RAA-D5, R07-F-04) affects the recommendation.
- Whether precedence (E81-DR-04, HRD-012) affects the recommendation.
- How the existing user-level Stop hook and the managed zscaler-ai-protect hooks interact with any option (E81-DR-05, E81-DR-07).
- Whether any option would need a change to CLAUDE.md, which RAA-D2 and HRD-013 say is not needed for the current scope.

### E. Recommendation

Recommend the simplest arrangement that respects existing governance, adds no second authority, supports the approved RAA design, introduces no unauthorised scripts or execution, and can be verified before implementation. State whether HD-07 should be decided now, deferred pending REPO-001 question 3 and E81-DR-06, or split into separate decisions for Hook configuration and supporting scripts.

## Report format

1. Executive recommendation.
2. Verified repository and governance evidence.
3. Verified Claude Code capabilities, version and environment.
4. Location options comparison.
5. Security and governance implications.
6. Dependencies and information gaps, in priority order.
7. Proposed HD-07 disposition, for the reviewer to decide.
8. Exact decisions requiring human approval.
9. Confirmation that no files, settings, permissions or Git state were changed.

## Governance rules

- Do not create an HRD, AUTH or PCR record, and do not edit GOV-001.
- Do not close HD-07, REPO-001 question 3, E81-DR-05, E81-DR-06 or E81-DR-07, and do not present a recommendation as an approved decision.
- Do not assume unsupported Claude Code behaviour.
- Keep Task 08.3 unauthorised.

## Stop condition

Return the report in the session and stop. The reviewer decides HD-07, and any record of that decision is a separate, authorised GOV-001 update.

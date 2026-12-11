# HD-05: Active-Scope Manifest Necessity Assessment

## Human authorisation

I authorise a read-only assessment, for the guided-payroll-activation repository, of whether the proposed Active-Scope Manifest (.claude/harness/active-scope.yaml) is necessary for the Repository Assurance Assistant (RAA), subject to these restrictions:

1. Read-only inspection of the repository and the accessible Claude Code configuration, in Plan mode. Do not use Auto mode (HRD-003).
2. Response-only reporting, in the Claude Code session. No report is written to the repository (RAA-D5).
3. Reading permission rule values (allow, ask and deny lists, default mode and autoMode settings) in project, user and managed settings is permitted, to answer E81-DR-08 as far as the values allow. Do not print environment variables, tokens, credentials, connector secrets or the contents of hook scripts. Name a hook script by its path only.
4. No file creation, modification, deletion, movement or renaming, and no scratch or temporary files.
5. No change to CLAUDE.md, GOV-001, settings, permissions, Rules, Skills or Hooks. No .claude directory is created.
6. No dependency, package, plugin or tool installation, including through npx.
7. No Git write or remote Git operations.
8. No implementation of the manifest, and no Task 08.3 activity.

This authorisation covers this assessment only. Stop if the inspection cannot be done within these boundaries.

---

## Objective

Determine whether the proposed Active-Scope Manifest would give the RAA meaningful protection beyond the existing Claude Code permission controls and the GOV-001 authorisation records, and recommend a disposition for HD-05.

HD-05 is the learning guide's label for this question. No HD-05 record exists in this repository. The disposition you propose is a recommendation for the reviewer, not a decision.

## Governing context

Use the current repository state as the source of truth. The learning guide cites banking identifiers (HRD-027, HRD-028, HRD-029). They do not exist here. Use these records instead:

- GOV-001 HRD-002: least-privilege policy (H-01), accepted as a design decision. Enforcement pending.
- GOV-001 HRD-003: operating-mode policy (H-03), including no Auto mode for governed work until the environment mismatch is resolved. Verification pending.
- GOV-001 HRD-010: RAA-D1 to RAA-D6. The RAA runs as engineering-time capabilities in the main session, uses reviewed Rules and text-only SKILL.md procedures, writes session-only reports, cannot create or change PCRs, and is not an application or Agent SDK work.
- GOV-001 HRD-011 and AUTH-002: the RAA reconciliation and its narrow authorisation, which does not authorise implementation.
- Task 08.1 assessment (docs/harness/task-08-1-engineering-harness-baseline-assessment.md): E81-F-10, E81-F-11, E81-F-16, E81-F-28 and E81-DR-01, E81-DR-02, E81-DR-05, E81-DR-07, E81-DR-08 and E81-DR-11.
- CLAUDE.md. It has no governance, permission or harness section. Its relevant rules are "What this repository is" and "Git". Record the missing section as a gap, as HRD-010 does.

There is no GOV-002 and no separate Task 08.2 harness design report. The Task 08.2 work in this repository is the HD-01 reconciliation recorded in GOV-001. Confirm both facts and report them. Do not substitute guide content.

## Pre-checks

1. Confirm the session mode, and stop if it is Auto mode.
2. Confirm the repository path, and run a read-only Git status. Record any files already modified or untracked.
3. Confirm that GOV-001 parses and holds HRD-002, HRD-003, HRD-010, HRD-011 and AUTH-002. If any is missing, stop and report.
4. Confirm whether .claude/ exists in the repository, and whether .claude/harness/active-scope.yaml exists. Do not create either.
5. Record the Claude Code version and where you ran: local machine or cloud session. Configuration differs between them (Task 08.1 found user-level hooks and autoMode settings in the cloud environment).

## Assessment questions

### 1. Existing permission controls

Determine what permissions exist at project, user and managed level; whether deny and ask rules are configured and what they contain; whether the current model can enforce the RAA read-only boundary; and what risks remain with permission controls alone, including the user-level Stop hook that asks for commit and push (E81-F-11). Mark each point C, W, A, G, D or P.

### 2. Necessity of a manifest

Assess whether a manifest would usefully identify the authorised task, the applicable AUTH record, permitted paths and permitted operation types, and whether it could prevent work exceeding scope. Do not assume that a file describing restrictions enforces them. Assess whether it would add complexity or create a second source of authority beside GOV-001.

### 3. Governance consistency

Check the proposal against HRD-002, HRD-003, HRD-010, AUTH-002, CLAUDE.md and the Task 08.1 decision requests. Check it against the CLAUDE.md "What this repository is" rule and RAA-D3, and against the open question whether code may enter the repository (E81-DR-06). Identify conflicts or missing decisions. Do not resolve them.

### 4. Alternatives

Compare:

- A. Existing Claude Code permissions and GOV-001 authorisation records only.
- B. A manifest as an additional scope declaration, without claiming it enforces permissions.
- C. Defer the manifest, and revisit only if a demonstrated control gap needs it.

Compare benefits, limitations, governance implications and implementation complexity.

### 5. Recommendation

Recommend one option. Explain why it suits the RAA, whether it gives enough least-privilege protection, what residual risk remains, and whether a further human decision is needed. If you recommend deferring or rejecting the manifest, explain how the read-only boundary is still maintained.

## Report format

1. Executive conclusion.
2. Verified current configuration, with the environment and version.
3. Existing permission-control assessment.
4. Manifest necessity assessment.
5. Options comparison (A, B and C).
6. Recommended approach.
7. Residual risks and unresolved questions, in priority order.
8. Proposed HD-05 disposition, for the reviewer to decide.
9. Confirmation that no files, settings, permissions or Git state were changed.

## Governance rules

- Do not create an HRD or AUTH record, and do not edit GOV-001.
- Do not close HD-05, and do not present a recommendation as an approved decision.
- Do not assume the manifest is necessary.
- Do not claim that documentation alone enforces a technical control.
- Keep Task 08.3 unauthorised.

## Stop condition

Return the report in the session and stop. The reviewer decides HD-05, and any record of that decision is a separate, authorised GOV-001 update.

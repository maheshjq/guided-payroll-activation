# HD-06: Rules Mechanism Assessment

## Human authorisation

I authorise a read-only assessment, for the guided-payroll-activation repository, of the most suitable mechanism for organising governance Rules for the Repository Assurance Assistant (RAA), subject to these restrictions:

1. Read-only inspection of the repository, the installed Claude Code version and its locally available documentation, in Plan mode. Do not use Auto mode (HRD-003).
2. Response-only reporting in the Claude Code session. No report is written to the repository (RAA-D5).
3. No file creation, modification, deletion, movement or renaming, and no scratch or temporary files.
4. No .claude/ directory, nested CLAUDE.md file or Rules file is created.
5. No change to CLAUDE.md, GOV-001, settings, permissions, Rules, Skills or Hooks.
6. No dependency, package, plugin or tool installation, including through npx.
7. No network fetch of documentation. If behaviour cannot be verified from local sources, record it as an information gap.
8. No Git write or remote Git operations.
9. No implementation of any Rules mechanism, and no Task 08.3 activity.

This authorisation covers this assessment only. Stop if the inspection cannot be done within these boundaries.

---

## Objective

Compare three ways to organise and apply governance Rules for the RAA, and recommend one for the current RAA scope:

- A. Nested CLAUDE.md files in subdirectories.
- B. Separate files under .claude/rules/.
- C. The existing root CLAUDE.md sections only.

HD-06 is the learning guide's label for this question. No HD-06 record exists in this repository. The disposition you propose is a recommendation for the reviewer, not a decision.

## Governing context

Use the current repository state as the source of truth. The learning guide cites banking identifiers (HRD-027 to HRD-030). They do not exist here. Use these GOV-001 records instead:

- HRD-002: least-privilege policy (H-01), accepted as a design decision. Enforcement pending.
- HRD-003: operating-mode policy (H-03). No Auto mode for governed work until the environment mismatch is resolved.
- HRD-010: RAA-D1 to RAA-D6. The RAA runs as engineering-time capabilities in the main session, uses reviewed Rules and text-only SKILL.md procedures, needs no change to CLAUDE.md (RAA-D2), writes session-only reports and cannot create or change PCRs.
- HRD-011 and AUTH-002: the RAA reconciliation and its narrow authorisation.
- HRD-012 and AUTH-003: HD-05 decided as Option C. The Active-Scope Manifest is deferred, and GOV-001 stays the single source of authority for authorised scope.
- Task 08.1 assessment (docs/harness/task-08-1-engineering-harness-baseline-assessment.md): E81-F-10, E81-F-11, E81-F-16, E81-F-28 and E81-DR-04 (precedence of task prompts over CLAUDE.md), E81-DR-06 and E81-DR-11 (logical design of rules, skills, hooks and plugins).
- CLAUDE.md. It has no governance, permission or harness section (HRD-010 limitation). Its sections are "What this repository is", "Source of truth", "Project rules to keep consistent", "Writing style", "Diagrams" and "Git".
- Unresolved Task 06 decisions: SPEC-001 section 13 (open items) and the Task 06 handover item on a repository-wide identifier prefix registry.

There is no GOV-002 and no separate Task 08.2 harness design report. Confirm both and report them. Do not substitute guide content.

Do not read HRD-010 or HRD-012 as authorisation to implement Rules or Skills.

## Pre-checks

1. Confirm the session mode, and stop if it is Auto mode.
2. Confirm the repository path, and run a read-only Git status. Record any files already modified or untracked.
3. Confirm that GOV-001 holds HRD-002, HRD-003, HRD-010, HRD-011, HRD-012, AUTH-002 and AUTH-003. If any is missing, stop and report.
4. Record the Claude Code version and where you ran: local machine or cloud session. HRD-012 records Claude Code 2.1.332 on Windows for the Task 08.4 run, and managed hooks from zscaler-ai-protect whose effect is unknown. Note any difference.

## Assessment questions

### 1. Existing repository structure

Determine where CLAUDE.md resides, whether .claude/ exists, whether any nested CLAUDE.md or .claude/rules/ file exists, and whether any user-level or managed instruction files apply (name their paths only; do not print secrets). Identify the conventions in CLAUDE.md and README.md that any Rules mechanism must preserve. Mark each point C, W, A, G, D or P.

### 2. Claude Code Rules capabilities

From the installed version and its local documentation only, determine support for root CLAUDE.md, nested CLAUDE.md files, .claude/rules/ files, path-specific Rules through frontmatter or configuration, and loading and precedence behaviour. Do not assume that a capability exists because an external or different-version reference describes it. Record anything you cannot verify as an information gap.

### 3. Governance requirements

Determine which instructions must stay in the root CLAUDE.md, which could move into reusable Rules, whether nested files would duplicate or contradict instructions, how Rules should relate to GOV-001 AUTH records, and whether any option would create a second source of governance authority beside GOV-001 (HRD-012). Check each option against RAA-D2 (no change to CLAUDE.md for the narrow RAA scope) and E81-DR-04. Do not resolve existing governance conflicts; list them.

### 4. Compare the alternatives

- Option A: scope and inheritance, maintainability, risk of duplication, suitability for the RAA.
- Option B: supported structure and format, path-specific Rules, reusability, coexistence with the root CLAUDE.md, compatibility with the verified version.
- Option C: simplicity, preservation of the current baseline, maintainability as Rules grow, sufficiency for the current RAA scope.

Compare benefits, limitations, risks, governance implications and implementation complexity.

### 5. Recommendation

Recommend one option for the current RAA scope. Explain why it fits, how it keeps CLAUDE.md as the governing project instruction file and GOV-001 as the authority for scope, how it avoids duplicated or conflicting instructions, how it allows later growth without premature complexity, and what behaviour still needs verification. If the option would need a change to CLAUDE.md, say so, since RAA-D2 states none is needed.

## Report format

1. Executive conclusion.
2. Verified repository structure.
3. Verified Claude Code Rules capabilities, with version and environment.
4. Governance requirements and constraints.
5. Options comparison (A, B and C).
6. Recommended approach.
7. Residual risks and information gaps, in priority order.
8. Proposed HD-06 disposition, for the reviewer to decide.
9. Confirmation that no files, settings, permissions or Git state were changed.

## Governance rules

- Do not create an HRD or AUTH record, and do not edit GOV-001.
- Do not close HD-06, and do not present a recommendation as an approved decision.
- Do not assume unsupported Claude Code behaviour.
- Do not introduce governance authority outside GOV-001.
- Keep Task 08.3 unauthorised.

## Stop condition

Return the report in the session and stop. The reviewer decides HD-06, and any record of that decision is a separate, authorised GOV-001 update.

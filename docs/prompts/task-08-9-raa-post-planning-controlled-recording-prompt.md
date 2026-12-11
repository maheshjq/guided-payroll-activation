# Task 08.3 Implementation, Post-Planning: Controlled Review and Optional Outcome Recording for the RAA Skills

This prompt follows the Task 08.8 plan-only run. It mirrors the post-planning guide (`docs/learning/Task_8.9_Post_Planning_Implementation_Guide.docx.md`). That guide moves from an approved plan to the controlled creation and review of the four Repository Assurance Assistant (RAA) Skills. In this repository the Skills already exist, and GOV-001 already holds a retrospective record of them (HRD-016 and AUTH-007). This run therefore reviews the existing Skills read-only, checks the wording of that record, and, only if the reviewer confirms, adds one further HRD and AUTH pair that records the review outcome. It does not create or change the Skills.

Send the confirmation message below in a Claude Code session in Default (manual) mode with permission prompts, after the four reviewer clarifications are completed.

## Confirmation message

Default mode is on. Proceed with the approved Task 08.3 post-planning sequence below and the four reviewer clarifications. Request permission individually for every authorised write. Stop if any permission or scope check fails.

Reviewer clarifications. The reviewer completes or edits these before sending. They are proposals, not decisions.

1. Layout. The four Skills and the manifest stay where they were found, under `raa-plugin/` (HRD-015, Option B), unless the reviewer states another location. Moving them is not authorised.
2. Existing record. HRD-016 and AUTH-007 already record, retrospectively, that the Plugin and Skills exist. They do not approve or validate them. This run does not repeat or amend them.
3. Dangling references. The Skills cite HRD-015 to HRD-019. HRD-017, HRD-018 and HRD-019 do not exist in GOV-001, and HRD-019 is cited as the basis for session-only reports. They are reported as missing. No record is numbered to match the citations, and the Skills are not edited.
4. Outcome record. The reviewer states "record the outcome: yes" or "no" before sending. If yes, Step 4 adds one HRD and one AUTH record at the next free numbers (expected HRD-017 and AUTH-008). If no or blank, no repository write occurs and the run is entirely read-only.

## 1. Current position

Planning and read-only baseline inspection are complete as far as this repository shows. The following is what the last repository inspection found. Verify it. Do not assume it.

- The Plugin manifest and four Skills exist at `raa-plugin/.claude-plugin/plugin.json` and `raa-plugin/skills/{repository-inspector,governance-auditor,specification-analyst,assurance-reporter}/SKILL.md`.
- GOV-001 ends at HRD-016 and AUTH-007, added retrospectively and merged. HRD-016 records that the Plugin manifest and four text-only Skills exist as the HD-11 Option B implementation (HRD-015). It does not approve them. AUTH-007 states that it was drafted in Auto mode, which HRD-003 says is not used for governed work.
- The four Skills cite HRD-015 to HRD-019. HRD-017 to HRD-019 are not in GOV-001. HRD-016 now resolves to wording the Skill authors did not write.
- The existing root CLAUDE.md is authoritative and must not be modified.
- There is no GOV-002 and no `.claude/` directory.
- The Task 08.8 plan and the reviewer's responses were session-only (RAA-D5). They are not in the repository. These are observations, not evidence that any step has been recorded.

## 2. Preconditions before the first write

1. Switch Claude Code to Default (manual) mode with permission prompts (HRD-003). Press Shift+Tab until the interface visibly shows the mode. Do not select Auto-accept or Auto mode.
2. Send the confirmation message above.
3. Claude Code confirms the mode independently from the session record where one is available. The transcript alone is not a substitute for the visible mode. If the mode cannot be established, stop before any change.
4. Every authorised write triggers an individual permission prompt. Approve only the specific write, using Yes or allow once. Do not choose Always allow.
5. If the mode cannot be confirmed, a permission prompt is absent, a write is accepted without the expected permission decision, or a material scope conflict appears, stop and report.

## 3. Controlled implementation sequence

### Step 1: Read-only pre-flight

Inspect, using read-only commands only:

- The session mode.
- Git HEAD, branch and working-tree status. Record modified and untracked files and preserve them.
- That GOV-001 parses as YAML, holds HRD-002, HRD-003, HRD-010 to HRD-016 and AUTH-002 to AUTH-007, and has no HRD or AUTH record after HRD-016 and AUTH-007. Record the highest existing numbers and, if Step 4 runs, use the next free ones. Do not reuse or guess a number.
- That GOV-002 does not exist.
- SHA-256 hashes, before any write, of CLAUDE.md, README.md, REPO-001, GOV-001, `raa-plugin/.claude-plugin/plugin.json` and the four SKILL.md files.
- That no `.claude/` directory exists.

If a precondition fails, stop and report.

### Step 2: Confirm the four existing Skills

Do not create any Skill. Confirm that the manifest and each of the four SKILL.md files exists at its path and matches the Step 1 hashes. If a file is missing, differs from the description in HRD-016, or sits in a location that conflicts with HRD-015, stop and report.

### Step 3: Review the Skills and the record

Read all four files back. Check:

- The nine required sections: name and purpose, invocation conditions, inputs and evidence, operating procedure, output structure, evidence and provenance, safety and governance boundaries, limitations and human review, references.
- The evidence classes (C, W, A, G, D, P) and the severity and confidence scales are used consistently.
- Repository-grounded references. Verify every cited path, identifier and CLAUDE.md section name against repository evidence. Report each reference that does not resolve, including HRD-017 to HRD-019.
- The safety boundaries: read-only, no PCR creation (RAA-D6), session-only reports (RAA-D5).
- No `allowed-tools` field and no pre-approved tool.
- Whether each file duplicates the project governance framework rather than citing GOV-001.
- Whether the Assurance Reporter defines a prescribed closing statement.
- Whether each Skill's use of HRD-016 and AUTH-007 matches what HRD-016 and AUTH-007 actually say. Report each mismatch.

Report defects only. Correcting a Skill or amending HRD-016 or AUTH-007 is not authorised by this run and needs a separate authorisation.

### Step 4: Optional, record the review outcome in GOV-001

Run this step only if clarification 4 is "yes". Otherwise skip to Step 6.

Add one HRD record and one AUTH record using additions-only edits, following the HRD-016 and AUTH-007 pattern and the GOV-001 field set and status values. The records:

- State that the Skills were reviewed read-only on the stated date, list the defect identifiers from Step 3, and state that no Skill was changed.
- Cite the evidence: the Step 1 hashes and the session-only review report (RAA-D5).
- State the scope as recording only. They do not validate the Skills or approve any artefact.
- Carry the exclusions: no Hooks, MCP servers, scripts, validators or dependencies; no change to CLAUDE.md, settings, permissions or mode; no PCR; no persistent reports; no Git writes.
- State the limitations: Plugin enablement at project scope is unverified; the layout depends on REPO-001 question 3 and E81-DR-06; the dangling HRD-017 to HRD-019 references remain open.
- Do not decide any other record, and do not ratify HD-07a, HD-07b, HD-08 or H-01 beyond their recorded text.
- Use decided_by "the repository owner, as reviewer", never a personal name.

Each edit needs its own permission prompt.

### Step 5: Verify the GOV-001 edit

Run this step only if Step 4 ran. The session record must show the individual permission decision where it is available. Check that the new blocks are insert-only: no earlier line changed, the file parses as YAML, IDs are unique and sequential, and every cross-reference resolves. If this proof fails, stop.

### Step 6: Final read-only checks

Verify that CLAUDE.md, README.md, REPO-001, the manifest and the four Skills are unchanged against the Step 1 hashes. If Step 4 ran, verify the insert-only proof. Inspect Git status without making any Git change. Confirm that no `.claude/` directory, Hook, script, setting or other file was created.

### Step 7: Produce the report

Report the checks performed with their evidence, the Skill review findings, any records added, any deviation, the limitations, and the proposed evaluation demonstration. The report is session-only (RAA-D5). It is not saved to the repository unless separately authorised.

## 4. Implementation boundaries

The only authorised repository write is optional and limited to GOV-001: one HRD record and one AUTH record, as additions, and only if clarification 4 is "yes". The Plugin manifest and the four SKILL.md files already exist and are read-only in this run, and HRD-016 and AUTH-007 are not amended.

The following are not authorised:

- Any modification to CLAUDE.md, README.md, REPO-001, settings, existing GOV-001 records, the manifest, the Skills or any existing user file.
- Hooks, Hook scripts, MCP servers, validator scripts, dependency installation, application code, specifications or other artefacts.
- Enabling, installing, updating or syncing the Plugin, and any `claude plugin` command.
- PCR creation, registration, approval or status change, and approval or ratification of any other decision.
- Git staging, commits, reset, revert, cleanup or other Git writes.
- Changing Claude Code permissions or operating mode, or bypassing or modifying company-managed controls (the zscaler-ai-protect hooks).

## 5. How the Skills should behave

All four Skills are read-only by default and must use evidence from the actual repository. They must not invent files, identifiers, line numbers, hashes, approvals, decisions or relationships.

The common evidence classes are C (Confirmed), W (Working baseline), A (Assumption), G (Information gap), D (Decision requiring approval) and P (Proposed interpretation).

A material finding includes an identifier, description, repository path, file and line or record reference where available, supporting excerpt or hash where available, inspection method, evidence class, confidence, severity, implication and suggested next action. The Skills keep evidence status, artefact lifecycle, readiness, human approval and implementation authorisation separate.

## 6. What this run does not prove

- It does not prove that Claude Code discovers and loads the Skills correctly. The evaluation tests that.
- It does not establish that the Skills are validated or production-ready.
- It does not resolve the open Auto-mode mismatch (HRD-003) or upgrade H-01 beyond its recorded status (HRD-002).
- It does not authorise persistent reports, always-on CLAUDE.md rules, Hooks, further Plugin changes or any other repository change.
- It does not verify that Plugin enablement works at project scope.
- It does not include a Git commit.

## 7. What to do when Claude Code asks for permission

Read each permission request before approving it. Confirm that the requested action matches the approved sequence and the exact authorised path. Use the one-time approval option only. Do not approve broader commands, additional files, settings changes or unrelated work.

Stop and bring the request back for review if:

- The target path is not `docs/governance/GOV-001-decision-and-baseline-log.yaml`, or any write is requested when clarification 4 is not "yes".
- The requested operation would alter CLAUDE.md, README.md, settings, the manifest, a Skill or another existing artefact.
- Claude requests a Hook, Plugin command, script, dependency, Python execution or Git write.
- The permission prompt offers only a persistent or always-allow grant.
- Claude cannot demonstrate the expected permission evidence or reports an unexpected change.

## 8. Completion checklist

- Default mode was visibly confirmed before the first write.
- If clarification 4 was "yes", one HRD and one AUTH record were added to GOV-001 as additions at the next free numbers, each write had an individual permission prompt, and nothing else was written. Otherwise nothing was written.
- HRD-016 and AUTH-007 are unchanged.
- All four Skills were read back and reviewed, and their defects reported.
- CLAUDE.md, README.md, REPO-001, the manifest and the Skills match their Step 1 hashes.
- No unrelated files or user changes were overwritten or removed.
- No Hooks, scripts, dependencies, PCR changes, Plugin commands or Git writes occurred.
- Final Git status and integrity checks were reported.
- Limitations and the proposed evaluation demonstration were stated.

## 9. Transition to the evaluation

After this run is reported, the evaluation planning prompt, `docs/prompts/task-08-10-raa-practical-verification-evaluation-plan-prompt.md`, applies. It plans the tests of the four Skills against the live repository. Those are evaluation activities, not further implementation writes.

Keep the work focused: review the Skills against the existing record, and move to practical testing. Do not reopen settled design decisions unless an actual conflict or safety issue requires it.

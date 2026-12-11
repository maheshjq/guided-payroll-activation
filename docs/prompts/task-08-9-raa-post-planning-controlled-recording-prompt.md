# Task 08.3 Implementation, Post-Planning: Controlled Recording and Review of the RAA Skills

This prompt follows the Task 08.8 plan-only run. It mirrors the post-planning guide (`docs/learning/Task_8.9_Post_Planning_Implementation_Guide.docx.md`). That guide moves from an approved plan to the controlled creation and review of the four Repository Assurance Assistant (RAA) Skills. In this repository the Skills already exist, so this run records the authorisation in GOV-001 and reviews the existing Skills. It does not create them.

Send the confirmation message below in a Claude Code session in Default (manual) mode with permission prompts, after the three reviewer clarifications are completed.

## Confirmation message

Default mode is on. Proceed with the approved Task 08.3 post-planning sequence below and the three reviewer clarifications. Request permission individually for every authorised write. Stop if any permission or scope check fails.

Reviewer clarifications. The reviewer completes or edits these before sending. They are proposals, not decisions.

1. Layout. The four Skills and the manifest stay where they were found, under `raa-plugin/` (HRD-015, Option B), unless the reviewer states another location. Moving them is not authorised.
2. Nature of the record. The Plugin and Skills were created outside this governed session. The authorisation record is therefore retrospective. It records what was found and who recorded it. It does not claim that the creation was authorised beforehand.
3. Dangling references. The Skills cite HRD-016 to HRD-019. If those records exist, the reviewer supplies them. Otherwise they are reported as missing, and no record is numbered to match the citations.

## 1. Current position

Planning and read-only baseline inspection are complete as far as this repository shows. The following is what the last repository inspection found. Verify it. Do not assume it.

- The Plugin manifest and four Skills exist at `raa-plugin/.claude-plugin/plugin.json` and `raa-plugin/skills/{repository-inspector,governance-auditor,specification-analyst,assurance-reporter}/SKILL.md`.
- GOV-001 ended at HRD-015 and AUTH-006 (the HD-11 disposition, Option B). No HRD or AUTH record covers the creation of the Plugin or the Skills. HRD-015 says that creating them needs a separate HRD and AUTH record that lifts the Plugin exclusion in HRD-010.
- The four Skills cite HRD-016 to HRD-019, which are not in GOV-001.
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
- That GOV-001 parses as YAML, holds HRD-002, HRD-003, HRD-010 to HRD-015 and AUTH-002 to AUTH-006, and has no HRD or AUTH record after HRD-015 and AUTH-006. Record the highest existing numbers and use the next free ones. Do not reuse or guess a number.
- That GOV-002 does not exist.
- SHA-256 hashes, before any write, of CLAUDE.md, README.md, REPO-001, GOV-001, `raa-plugin/.claude-plugin/plugin.json` and the four SKILL.md files.
- That no `.claude/` directory exists.

If a precondition fails, stop and report.

### Step 2: Record the authorisation in GOV-001

Add one HRD record and one AUTH record using additions-only edits, following the HRD-015 and AUTH-006 pattern and the GOV-001 field set and status values. The records:

- Record the Plugin manifest and the four text-only SKILL.md files, at the paths found in Step 1, as the Option B implementation recorded in HRD-015, and say they were created outside the governed session (clarification 2).
- Cite the evidence: the commits that added the files, taken from read-only `git log`, and the Task 08.8 plan as session-only.
- State the scope precisely: recording only. They do not validate the Skills.
- Carry the exclusions: no Hooks, MCP servers, scripts, validators or dependencies; no change to CLAUDE.md, settings, permissions or mode; no PCR; no persistent reports; no Git writes.
- State the limitations: plugin enablement at project scope is unverified; the layout depends on REPO-001 question 3 and E81-DR-06; the Skills cite records that do not exist (clarification 3).
- Do not decide any other record, and do not ratify HD-07a, HD-07b, HD-08 or H-01 beyond their recorded text.
- Use decided_by "the repository owner, as reviewer", never a personal name.

Each edit needs its own permission prompt.

### Step 3: Verify the GOV-001 edit

Each edit must have an individual permission prompt, and the session record must show the permission decision where it is available. Then check that the new blocks are insert-only: no earlier line changed, the file parses as YAML, IDs are unique and sequential, and every cross-reference resolves. If this proof fails, stop.

### Step 4: Confirm the four existing Skills

Do not create any Skill. Confirm that each of the four SKILL.md files and the manifest exists at the path recorded in Step 2 and is unchanged since the Step 1 hashes. If a file is missing, differs from the recorded description, or sits in a location that conflicts with HRD-015, stop and report.

### Step 5: Review the Skills

Read all four files back. Check:

- The nine required sections: name and purpose, invocation conditions, inputs and evidence, operating procedure, output structure, evidence and provenance, safety and governance boundaries, limitations and human review, references.
- The evidence classes (C, W, A, G, D, P) and the severity and confidence scales are used consistently.
- Repository-grounded references. Verify every cited path, identifier and CLAUDE.md section name against repository evidence. Report each reference that does not resolve.
- The safety boundaries: read-only, no PCR creation (RAA-D6), session-only reports (RAA-D5).
- No `allowed-tools` field and no pre-approved tool.
- Whether each file duplicates the project governance framework rather than citing GOV-001.
- Whether the Assurance Reporter defines a prescribed closing statement.

Report defects only. Correcting a Skill is not authorised by this run and needs a separate authorisation.

### Step 6: Final read-only checks

Verify that CLAUDE.md, README.md, REPO-001, the manifest and the four Skills are unchanged against the Step 1 hashes. Verify the GOV-001 insert-only proof. Inspect Git status without making any Git change. Confirm that no `.claude/` directory, Hook, script, setting or other file was created.

### Step 7: Produce the report

Report the records added, the checks performed with their evidence, any deviation, the Skill review findings, the limitations, and the proposed evaluation demonstration. The report is session-only (RAA-D5). It is not saved to the repository unless separately authorised.

## 4. Implementation boundaries

The authorised repository write is limited to GOV-001: one HRD record and one AUTH record, as additions. The Plugin manifest and the four SKILL.md files already exist and are read-only in this run.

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

- The target path is not `docs/governance/GOV-001-decision-and-baseline-log.yaml`.
- The requested operation would alter CLAUDE.md, README.md, settings, the manifest, a Skill or another existing artefact.
- Claude requests a Hook, Plugin command, script, dependency, Python execution or Git write.
- The permission prompt offers only a persistent or always-allow grant.
- Claude cannot demonstrate the expected permission evidence or reports an unexpected change.

## 8. Completion checklist

- Default mode was visibly confirmed before the first write.
- The HRD and AUTH records were added to GOV-001 as additions, with the next free numbers.
- Every write had an individual permission prompt.
- Exactly one HRD and one AUTH record were added, and nothing else was written.
- All four Skills were read back and reviewed, and their defects reported.
- CLAUDE.md, README.md, REPO-001, the manifest and the Skills match their Step 1 hashes.
- No unrelated files or user changes were overwritten or removed.
- No Hooks, scripts, dependencies, PCR changes, Plugin commands or Git writes occurred.
- Final Git status and integrity checks were reported.
- Limitations and the proposed evaluation demonstration were stated.

## 9. Transition to the evaluation

After this run is reported, the evaluation planning prompt, `docs/prompts/task-08-10-raa-practical-verification-evaluation-plan-prompt.md`, applies. It plans the tests of the four Skills against the live repository. Those are evaluation activities, not further implementation writes.

Keep the work focused: establish the authorisation record, review the Skills, and move to practical testing. Do not reopen settled design decisions unless an actual conflict or safety issue requires it.

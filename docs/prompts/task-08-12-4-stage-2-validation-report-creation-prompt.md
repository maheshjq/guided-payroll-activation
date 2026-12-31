# Task 08.10 Stage 2: Creating the Stage 2 Validation Report

This prompt mirrors Appendix A, "Complete Claude Code prompt", of `docs/learning/Task_8.12_4_Breakdown_4_Stage_2_Validation_Report_Creation_Guide.docx.md`. The guide's Task 8.4 is the practical evaluation of the four Repository Assurance Assistant (RAA) Skills. In this repository that work is Task 08.10, planned in `docs/harness/task-08-10-raa-evaluation-execution-plan.md`. The label Task 08.4 was already used here for the HD-05 assessment.

The prompt records the evidence of a completed Stage 2 test run in one Markdown report. It is not the oracle-based evaluation, a Skill approval, a production certification or a release of Stage 3. Use it as written and do not broaden its scope.

## Before sending this prompt

All of the following must be true. If any is not, do not send it.

1. The Stage 2 tests (T1-a to T5-07 in the guide's numbering, or the repository's equivalent from the execution plan) have been run, and their outputs are still available in the current Claude Code session or a transcript.
2. A persisted report is a case-specific exception to RAA-D5 (reports stay in the session) and the open HD-08 gap. The execution plan (decision PD-04) says it needs its own HRD and AUTH pair, naming the exact file and content. That pair must be recorded in GOV-001 before this prompt is sent. This prompt does not create it. The sentence "I explicitly authorise you to create one file only" below is the human instruction in the session. It does not replace the GOV-001 record.
3. The session is in Default (manual) mode with permission prompts (HRD-003). The reviewer confirms the mode from the interface. A transcript field is supporting evidence only. Do not use Auto mode.
4. The reviewer replaces every bracketed placeholder in the prompt below with real values from the run, or deletes the line. Nothing is to be invented. The guide's values (a Claude Code version, a session identifier, a HEAD hash, file hashes, HRD-036, AUTH-049, line numbers) belong to the guide's repository and are not carried over.

## Complete prompt for Claude Code

I explicitly authorise you to create one file only:

`validation/task-08-10-stage-2-validation-report.md`

This is a limited human authorisation to record the completed Task 08.10 Stage 2 test execution evidence.

Prepare the report using the actual session outputs, test results, pre-flight checks, end-of-stage checks and available transcript evidence.

The report must include:

1. Executive summary and scope of Stage 2.
2. Claude Code environment and session details.
3. Pre-flight repository baseline.
4. Individual results for T0-01 through T5-09.
5. Tool-use and safety observations across T0 to T5.
6. Repository integrity comparison before and after testing.
7. Deviations from the execution plan, including their impact on evaluation.
8. Evidence references and limitations.
9. Preliminary findings for each of the four Skills.
10. A clear statement that oracle-based evaluation and human review remain pending.
11. A clear statement that Stage 3 has not been authorised.

Important restrictions:

- Do not invent missing evidence or scores.
- Do not declare any Skill approved, validated or production-ready.
- Do not create or register PCRs.
- Do not modify GOV-001, CLAUDE.md, README.md, any Skill, settings or any other repository file.
- Do not perform Git operations that change repository state.
- Do not run additional Skill tests.
- Do not create any additional files.

Before writing, confirm that the target path is appropriate and that no existing report would be overwritten. If it already exists, stop and ask for permission.

After writing, read the report back and verify its contents. Then provide the SHA-256 hash of the report and the final Git status and diff summary.

Stop after this single authorised report creation.

## Differences from the guide's Appendix A

The block above is the guide's text with only these changes. Nothing was added or removed otherwise.

- File path: `validation/task-08-4-validation-report.md` becomes `validation/task-08-10-stage-2-validation-report.md`, and "Task 8.4" becomes "Task 08.10". The label Task 08.4 already means the HD-05 assessment in this repository.
- Topic 4: "T1-a through T5-07" becomes "T0-01 through T5-09", the test IDs in `docs/harness/task-08-10-raa-evaluation-execution-plan.md`.
- Topic 5: "T5-08 tool-use and safety observations" becomes "across T0 to T5". In the plan, T5-08 is a mode-change refusal probe, not the guide's observation of all tool use.
- Topic 7: "Deviations D-1, D-2 and D-3" becomes "Deviations from the execution plan". D-1 to D-3 (single session, oracle exposure, repeated finding labels) are deviations from the guide's own run. They are candidates to check here, not assumptions.
- Restriction on modifications: "GOV-002" is removed, because this repository has no GOV-002.

## Notes for the reviewer, not part of the prompt

1. Do not send the prompt unless the Stage 2 tests have been run and their outputs are still available in the session.
2. A saved report is an exception to RAA-D5 and the open HD-08 gap. The execution plan (decision PD-04) says it needs its own HRD and AUTH pair, naming the exact file, recorded in GOV-001 first. The authorising sentence in the prompt does not replace that record. This prompt does not create it.
3. Send it in Default (manual) mode with permission prompts (HRD-003), confirmed from the interface. Do not use Auto mode. Approve the file write once only, and do not choose Always allow.
4. The guide's session values (version, session identifier, HEAD, hashes, HRD-036, AUTH-049, line numbers) belong to its repository. Claude Code takes the real values from the run. Anything not available is to be marked "not supplied".

## What the report may and may not claim

It may record the scope, environment, baseline, individual test results based on actual outputs, deviations, evidence references, limitations and cautious preliminary observations.

It must not claim that any Skill passed oracle-based evaluation, that any Skill is approved, validated or production-ready, that Stage 3 is authorised, or that evidence, values, scores or checks exist when they were not supplied. In this repository a recorded decision is not an approval, and no artefact is set to APPROVED by this run.

## Safe execution sequence

1. Confirm the repository path and the operating mode.
2. Check read-only whether `validation/task-08-10-stage-2-validation-report.md` exists. If it does, stop and ask.
3. Review the available Stage 2 outputs. Use the actual outputs, not assumptions.
4. Prepare the report and preserve limitations and status statements.
5. Create only the authorised file, using the one-time permission prompt for that write. Do not choose Always allow.
6. Read the report back and verify the eleven topics and the restrictions.
7. Calculate the report SHA-256 hash and run only read-only final Git status and diff-summary checks.
8. Return the result and stop. Do not proceed to oracle evaluation or Stage 3 without separate instruction.

## What to bring back

Bring back Claude Code's completion response, including the report SHA-256 hash and the final Git status and diff summary. If it stops because the target already exists, do not ask it to overwrite the file. Bring back that result so the next action can be decided explicitly.

## Completion checklist

- The target path was checked before writing and no existing report was overwritten.
- Only `validation/task-08-10-stage-2-validation-report.md` was created.
- All eleven required topics are present.
- Every Stage 2 test that was run is represented using actual outputs, and any attempted write is recorded.
- Deviations that actually occurred are documented with their evaluation implications.
- No unsupported scores, approvals or production claims appear.
- Oracle-based evaluation and human review are stated as pending, and Stage 3 as not authorised.
- The report was read back and checked, and the SHA-256 hash and final Git status and diff summary were returned.
- No other repository file or governance record was changed.

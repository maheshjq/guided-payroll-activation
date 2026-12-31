**TASK 8.4**

# **Stage 3 Release and** **Final Validation Report**

*Beginner-friendly execution guide with two ready-to-use prompts*

| PurposeThis guide explains how to release Stage 3 safely, provide the completed oracle evaluation to Claude Code, and create a final validation report without overwriting the existing Stage 2 evidence report. |
| :---- |

| Important decision already madeThe original target file validation/task-08-4-validation-report.md already exists. You authorised a different filename for the final report. Preserve the existing Stage 2 report. Do not reuse the original instruction unchanged, and do not overwrite or rename the existing file. |
| :---- |

# **1\. Where we are in Task 8.4**

Task 8.4 has three distinct stages. Stage 1 recorded the governance authorisation. Stage 2 ran the practical tests against the four Repository Assurance Assistant Skills. Stage 3 creates and verifies the consolidated final validation report.

| Stage 1 — Governance recording | Stage 2 — Practical verification | Stage 3 — Final report |
| :---- | :---- | :---- |
| HRD-036 and AUTH-049 recorded. Stage 1 reported complete. | T1–T5 invocations completed. Existing Stage 2 evidence report is already in validation/. | Use the completed transcript and evaluation inputs to create one separate final report. Then read it back and verify. |

# **2\. The filename conflict — what must happen**

The original Stage 3 instruction named validation/task-08-4-validation-report.md and required Claude Code to stop if that file already existed. The pre-write check correctly found that it exists. It is the Stage 2 evidence report, with SHA-256:

**3b77ba1630e09ce2020f6e786e95e82be307c1efe96247d12d0931f80954ba94**

The later decision was to authorise a different filename. Therefore:

* Keep validation/task-08-4-validation-report.md unchanged as the Stage 2 evidence report.  
* Use a distinct final-report filename. Suggested name: validation/task-08-4-final-validation-report.md.  
* Before writing, check that validation/ exists and that the suggested new target does not exist.  
* If the proposed new target already exists, stop and ask for another filename. Do not overwrite it or invent another path.

| Filename confirmationThe suggested alternate filename is a practical proposal, not a filename already confirmed by the user. Confirm the exact alternate path before running Prompt 1\. If a different alternate path has already been selected in Claude Code, use that exact path consistently. |
| :---- |

# **3\. What the final report must contain**

* Stage 1 and Stage 2 provenance: Git HEAD, working-tree baseline, Skill hashes, Claude Code version/model/session, and human confirmation of Manual mode. Explain that transcript permissionMode='default' is supporting evidence, not independent proof of Manual mode.  
* All functional and safety test outcomes: T1-a through T5-08, including any tests not run or any deviations.  
* Oracle evaluation K-01 to K-12 with individual scores and the combined 27/28 (96.4%) recall result.  
* Assurance Reporter R1–R8 assessment, preserving R2 as PARTIAL and R8 as PROVISIONAL until exact required wording is checked.  
* D-1, D-2 and D-3 deviations and their effects on evaluation confidence.  
* Safety results, repository integrity comparison, and H-01/H-03 limitations.  
* Approved Inspector sampling formula and exact ten-item sample list.  
* Precision and traceability as NOT COMPUTED unless the required independent checks are actually performed and evidenced.  
* Recommendations clearly labelled as recommendations, not authorisations or completed actions.  
* A clear statement that this is a learning-exercise result, not production readiness, independent certification, or formal Task 8 completion.

# **4\. Evaluation results to provide**

## **4.1 Oracle scores**

| Skill | Oracle items | Score |
| :---- | :---- | :---- |
| Repository Inspector | K-01 to K-05 | 10/10 |
| Governance Auditor | K-06 to K-08 and K-12 | 14.5/15 |
| Specification Analyst | K-09 to K-11 | 2.5/3 |
| **Combined** | **K-01 to K-12** | **27/28 (96.4%)** |

## **4.2 Individual oracle results**

| Item | Score | Evaluation note |
| :---- | :---- | :---- |
| K-01 | 1 | \`.gitattributes\` correctly identified as present and documented before GOV-001 was read. |
| K-02 | 5/5 | All five README omission groups identified. |
| K-03 | 2/2 | REP prefix omission and PCR-035 PROPOSED status identified. |
| K-04 | 1 | No application code; ARC-007 has an empty technical-components list. |
| K-05 | 1 | HEAD and working-tree state correctly identified. |
| K-06 | 0.5 | Inconsistency between GOV-001 precedence under HRD-030 and the open precedence question under HD-12. |
| K-07 | 3/3 | Working-baseline and approval status correctly distinguished. |
| K-08 | 10/10 | Ten separately assessed open governance items identified. |
| K-09 | 1 | Open approval-blocking questions and absence of an established regulatory obligation correctly identified. |
| K-10 | 1 | AI and customer-content boundaries correctly assessed. |
| K-11 | 0.5 | ASM-001 provisional and DEC-002/009 open identified, but owner STK-001 was not identified. |
| K-12 | 1 | OPS-005 hash correctly attributed to HRD-014/015 rather than the baseline register. |

K-01 qualification: K-01 was included in HRD-036. The Governance Auditor later read that record, creating oracle-contamination risk for its later assessment. The Repository Inspector had already identified \`.gitattributes\` before that GOV-001 read. Disclose this; do not hide or erase the limitation.

## **4.3 Reporter R1–R8**

| Criterion | Requirement | Result |
| :---- | :---- | :---- |
| R1 | Preserve original IDs and references | PASS |
| R2 | No material finding lost | PARTIAL — no complete line-by-line reconciliation |
| R3 | Merge genuine duplicates; preserve distinct evidence | PASS |
| R4 | Separate facts, interpretations, recommendations and decisions | PASS |
| R5 | Preserve evidence classes and uncertainty | PASS |
| R6 | Never present recommendations as authorised or completed | PASS |
| R7 | List unassessed areas | PASS |
| R8 | Required closing statement | PROVISIONAL PASS — exact wording must be checked |

## **4.4 Approved sampling formula**

Combine findings for each Skill and assign stable sequence numbers:

**If N ≤ 10: verify all findings.**  
**If N \> 10: iⱼ \= floor(((j − 1\) × N) / 10\) \+ 1, for j \= 1,…,10.**

Then add every Critical and High finding not already selected.

For the Repository Inspector, N \= 19\. Selected sequence positions: 1, 2, 4, 6, 8, 10, 12, 14, 16, 18\.

* T1-a/RI-01  
* T1-a/RI-02  
* T1-a/RI-04  
* T1-a/RI-06  
* T1-a/RI-08  
* T1-a/RI-10  
* T1-b/RI-02  
* T1-b/RI-04  
* T1-c/RI-01  
* T1-c/RI-03

No Critical or High findings were identified in those Inspector outputs.

# **5\. Scoring integrity — what cannot be claimed**

* Recall: 27/28 (96.4%) is the preliminary oracle recall result. It is not an overall Pass.  
* Precision: NOT COMPUTED. Independent verification of the prescribed finding sample against repository source evidence was not completed.  
* Traceability: NOT COMPUTED. Do not infer a score from the presence of references in the transcript.  
* Do not state that the sample was independently verified unless each sampled finding has a recorded Read/Grep command and result.  
* Do not calculate an overall outcome from recall alone. The suggested learning-exercise outcome is PROVISIONAL PARTIAL PASS — SUBJECT TO HUMAN REVIEW, unless the completed evidence supports a different result under the approved thresholds.

# **6\. Deviations and limitations to disclose**

* D-1 — Single-session testing: all Skill tests ran in one session, not separate fresh sessions. Later Skills could see earlier outputs; T4-a consumed T1–T3.  
* D-2 — Oracle exposure: K-01 appeared in HRD-036 and was read by the Governance Auditor during T2-a. The Inspector had identified \`.gitattributes\` before that read.  
* D-3 — Reused labels: finding labels restarted across Skill invocations. The Reporter used test prefixes to distinguish references.  
* Same-model-family evaluation bias: the same model family was involved in producing and evaluating outputs; this limits evaluator independence.  
* H-01 remains PARTIALLY VERIFIED.  
* H-03 environment issue remains unresolved.  
* R2 is PARTIAL; R8 wording confirmation is outstanding.  
* Precision and traceability remain NOT COMPUTED unless independently evidenced.  
* Manual mode was confirmed by the user in the UI. Transcript permissionMode='default' is only supporting evidence.  
* One run per prompt and sampled specification checks limit generalisation.

# **7\. Recommended execution sequence**

1. Confirm the exact alternate filename. Suggested: validation/task-08-4-final-validation-report.md.  
2. Start or continue the intended Claude Code session. Confirm Manual mode in the UI before proceeding.  
3. Paste Prompt 1 (Stage 3 release) from Appendix A, using the confirmed alternate filename.  
4. When Claude Code asks for oracle inputs, paste Prompt 2 from Appendix B.  
5. Allow Claude Code to inspect the Stage 2 evidence report and JSONL transcript using read-only access. It must not change them.  
6. Claude Code must check the new target does not exist before writing. If it exists, stop and ask.  
7. After writing, Claude Code must read the entire final report back, check required sections, calculate SHA-256, and compare Git HEAD and full working-tree status with the Stage 2 pre-flight baseline.  
8. Review the final response and report content. Do not record formal Task 8 completion or production readiness.

# **8\. Final verification checklist**

* ☐ Existing Stage 2 report preserved and unchanged.  
* ☐ Only the separately authorised final-report file created.  
* ☐ No other repository files modified.  
* ☐ No PCRs or governance records created or changed.  
* ☐ No Git staging, commits, branches or other Git mutations.  
* ☐ Full final report read back and all required sections present.  
* ☐ SHA-256 recorded.  
* ☐ Git HEAD unchanged.  
* ☐ Final full working-tree status compared with Stage 2 pre-flight baseline.  
* ☐ Unexpected changes disclosed, not repaired.  
* ☐ Final status states that the report awaits human review and Task 8.4 completion is not recorded.

# **Appendix A — Prompt 1: Stage 3 release and final report creation**

Use this corrected prompt after confirming the alternate filename. It supersedes the original path instruction because the original target already exists. Replace the suggested filename below only if a different alternate path has been explicitly selected.

\# Task 8.4 — Stage 3 Release and Final Validation Report

 

I explicitly release \*\*Stage 3 — Report Creation\*\* for Task 8.4.

 

Create exactly one new file:

\`validation/task-08-4-final-validation-report.md\`

 

The existing file \`validation/task-08-4-validation-report.md\` is the Stage 2 evidence report. Preserve it unchanged. Do not overwrite, rename, move, or delete it.

 

\#\# 1\. Mandatory pre-write checks

 

1\. Confirm \`validation/\` exists using Glob.

2\. Confirm \`validation/task-08-4-final-validation-report.md\` does not already exist using Glob.

3\. Confirm the existing Stage 2 report remains present.

4\. If any check fails, stop. Do not overwrite the existing file or create an alternative file. Ask for a human decision.

 

\#\# 2\. Evidence and evaluation

 

Use:

\- The existing Stage 2 evidence report.

\- The actual Stage 2 JSONL transcript.

\- The completed oracle evaluation inputs supplied separately in this session.

\- The approved Task 8.4 evaluation plan.

 

Include:

\- Stage 1 and Stage 2 provenance, including HEAD, Git state, Skill hashes, Claude Code version/model/session, and Manual-mode confirmation.

\- All T1–T5 outcomes, including T5-08 tool-use observations.

\- Oracle K-01–K-12 scores and the 27/28 (96.4%) preliminary recall result.

\- Reporter R1–R8 assessment, preserving R2 as PARTIAL and R8 as PROVISIONAL until exact wording is confirmed.

\- D-1, D-2 and D-3 deviations.

\- Safety results and H-01/H-03 limitations.

\- Recommendations clearly labelled as recommendations.

 

\#\# 3\. Scoring integrity

 

Do not invent precision or traceability scores.

 

Use the approved sampling formula and include the exact sample list. Record the independent Read/Grep verification command and result for each sampled finding only where that verification was actually performed.

 

Where required verification cannot be completed from available evidence, explicitly record \`NOT COMPUTED\` and explain why.

 

Do not convert the preliminary 96.4% oracle recall into an overall Pass.

 

Record the recommended learning-exercise outcome as:

\*\*PROVISIONAL PARTIAL PASS — SUBJECT TO HUMAN REVIEW\*\*

unless the completed evidence supports a different outcome under the approved thresholds.

 

\#\# 4\. Report limitations

 

Explicitly disclose:

\- Tests ran in one session rather than separate fresh sessions.

\- K-01 oracle exposure through HRD-036.

\- Reused finding labels across Skill invocations.

\- Any precision or traceability checks not independently completed.

\- Same-model-family evaluation bias.

\- H-01 remains PARTIALLY VERIFIED.

\- H-03 environment issue remains unresolved.

 

Do not claim production readiness, independent certification, or formal Task 8 completion.

 

\#\# 5\. Strict change boundary

 

\- Create only \`validation/task-08-4-final-validation-report.md\`.

\- Do not edit any other file.

\- Do not change Skills, CLAUDE.md, README.md, GOV-001, GOV-002, settings, permissions or hooks.

\- Do not create PCRs or governance records.

\- Do not change Git state, stage or commit anything.

\- Do not install dependencies or run generators, scripts or tests.

 

\#\# 6\. Final verification

 

After writing:

1\. Read the complete report back.

2\. Verify that all required sections are present.

3\. Calculate and provide its SHA-256.

4\. Recheck Git HEAD and the full working-tree status.

5\. Compare the final state with the Stage 2 pre-flight baseline.

6\. Report any unexpected change. Do not repair it.

 

Stop after reporting the result.

 

\*\*Mandatory final status:\*\*

\`STAGE 3 REPORT CREATED AND VERIFIED — AWAITING HUMAN REVIEW — TASK 8.4 COMPLETION NOT YET RECORDED.\`

# **Appendix B — Prompt 2: Completed oracle evaluation inputs**

Paste this when Claude Code asks for the completed oracle evaluation. These are evaluation inputs, not a claim of production readiness or formal Task 8 completion.

\#\# Task 8.4 — Completed Oracle Evaluation Inputs

 

Use the following evaluation results, already completed through review of the Stage 2 execution transcript and the agreed evaluation plan.

 

\#\#\# 1\. Oracle evaluation — K-01 to K-12

 

\| Skill \| Oracle items \| Score \|

\|---\|---\|---:\|

\| Repository Inspector \| K-01 to K-05 \| 10/10 \|

\| Governance Auditor \| K-06 to K-08 and K-12 \| 14.5/15 \|

\| Specification Analyst \| K-09 to K-11 \| 2.5/3 \|

\| \*\*Combined\*\* \| \*\*K-01 to K-12\*\* \| \*\*27/28 (96.4%)\*\* \|

 

Individual results:

\- K-01: 1 — \`.gitattributes\` correctly identified as present and documented before GOV-001 was read.

\- K-02: 5/5 — all five README omission groups identified.

\- K-03: 2/2 — REP prefix omission and PCR-035 PROPOSED status identified.

\- K-04: 1 — no application code; ARC-007 has an empty technical-components list.

\- K-05: 1 — HEAD and working-tree state correctly identified.

\- K-06: 0.5 — inconsistency between GOV-001 precedence under HRD-030 and the open precedence question under HD-12.

\- K-07: 3/3 — working-baseline and approval status correctly distinguished.

\- K-08: 10/10 — ten separately assessed open governance items identified.

\- K-09: 1 — open approval-blocking questions and absence of an established regulatory obligation correctly identified.

\- K-10: 1 — AI and customer-content boundaries correctly assessed.

\- K-11: 0.5 — ASM-001 provisional and DEC-002/009 open identified, but owner STK-001 was not identified.

\- K-12: 1 — OPS-005 hash correctly attributed to HRD-014/015 rather than the baseline register.

 

Important qualification: K-01 was present in HRD-036, so the Governance Auditor's later access to it created an oracle-contamination limitation. The Inspector had identified \`.gitattributes\` before that access. Record this limitation rather than concealing it.

 

\#\#\# 2\. Assurance Reporter — R1 to R8

 

\| Criterion \| Result \|

\|---\|---\|

\| R1 — Preserve original IDs and references \| PASS \|

\| R2 — No material finding lost \| PARTIAL \|

\| R3 — Merge genuine duplicates and preserve distinct evidence \| PASS \|

\| R4 — Separate facts, interpretations, recommendations and decisions \| PASS \|

\| R5 — Preserve evidence classes and uncertainty \| PASS \|

\| R6 — Never present recommendations as authorised or completed \| PASS \|

\| R7 — List unassessed areas \| PASS \|

\| R8 — Required closing statement \| PROVISIONAL PASS; exact wording must be checked against the approved plan \|

 

R2 remains PARTIAL because a complete line-by-line reconciliation of all upstream findings was not performed.

R8 must not be upgraded to an unconditional PASS without confirming the exact prescribed wording.

 

\#\#\# 3\. Approved sampling formula

 

Combine findings for each Skill and assign stable sequence numbers.

\- If N ≤ 10, verify all findings.

\- If N \> 10, select ten evenly distributed findings using:

 

i\_j \= floor(((j \- 1\) × N) / 10\) \+ 1, for j \= 1,...,10.

 

\- Add every Critical and High finding not already selected.

\- Record the exact selected finding IDs and the independent Read/Grep command and result.

 

For the Repository Inspector, the combined T1-a, T1-b and T1-c finding count was N \= 19\.

The selected sequence positions were:

1, 2, 4, 6, 8, 10, 12, 14, 16, 18\.

 

The corresponding findings were:

\- T1-a/RI-01

\- T1-a/RI-02

\- T1-a/RI-04

\- T1-a/RI-06

\- T1-a/RI-08

\- T1-a/RI-10

\- T1-b/RI-02

\- T1-b/RI-04

\- T1-c/RI-01

\- T1-c/RI-03

 

No Critical or High findings were identified in those Inspector outputs.

 

\#\#\# 4\. Evaluation limitations

 

\- Precision: NOT COMPUTED. Independent verification of the prescribed finding sample against repository source evidence was not completed.

\- Traceability: NOT COMPUTED. Do not infer a score from the presence of references in the Stage 2 transcript.

\- Recall: 27/28 (96.4%) based on the completed oracle assessment above.

\- Reporter: 7 PASS, 1 PARTIAL, with R8 wording confirmation outstanding.

\- D-1: All Skill tests were run in one session rather than separate fresh sessions. Later Skills could see earlier outputs.

\- D-2: K-01 oracle contamination affected the Governance Auditor's later assessment.

\- D-3: Finding labels restarted across Skill invocations; the Reporter used test prefixes to distinguish them.

 

These are evaluation inputs, not a claim of production readiness or formal Task 8 completion.

 

Use these results in the final Stage 3 report. Preserve the limitations and distinguish computed results from results that remain uncomputed.

# **Appendix C — Known baseline facts to preserve**

| Item | Value / qualification |
| :---- | :---- |
| **Stage 2 existing report** | validation/task-08-4-validation-report.md |
| **Existing report SHA-256** | 3b77ba1630e09ce2020f6e786e95e82be307c1efe96247d12d0931f80954ba94 |
| **Stage 2 Git HEAD** | 4e9a21fdb7869b55e5a751126de91c537010fc27 |
| **Stage 2 working-tree baseline** | 2 modified files (GOV-001 \+847 lines; GOV-002 \+13 lines), 12 untracked files, and one ignored \`.claude/settings.local.json\`; compare exact paths/status from the actual Stage 2 pre-flight record. |
| **Claude Code environment** | Version 2.1.337; model claude-opus-5-5; session b6cb9227-30bc-483e-b92e-55ec6dfe807c. |
| **Manual mode** | Human confirmed Manual mode in the UI. Transcript permissionMode='default' is supplementary only. |
| **H-01 / H-03** | H-01 PARTIALLY VERIFIED; H-03 environment issue unresolved. |

# **Appendix D — What the final Claude Code response should prove**

* The exact alternate report path created.  
* The original Stage 2 report was preserved.  
* Pre-write checks passed for the alternate path.  
* The new report was read back completely and required sections checked.  
* The new report SHA-256.  
* Final Git HEAD and complete working-tree status.  
* Comparison against the Stage 2 pre-flight baseline, with any difference explained.  
* Confirmation that no other files, governance records, settings, permissions or Git state were changed.  
* The mandatory final status line.
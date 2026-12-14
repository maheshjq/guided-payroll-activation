**TASK 8.4**

# **Stage 4 — Governance Closure Recording**

*Beginner-Friendly Step-by-Step Execution Guide*

| PurposeRecord the human approval of the Task 8.4 final validation report and consolidate the Stage 2 and Stage 3 completion evidence in GOV-001. This is a narrowly authorised governance-recording activity—not permission to modify other repository files or to declare broader Task 8 complete. |
| :---- |

# **1\. Where Stage 4 fits**

Task 8.4 has progressed through its execution stages:

| Stage | What it did | Position before Stage 4 |
| :---- | :---- | :---- |
| Stage 1 | Recorded the authorised governance items and corrections. | Reported complete. |
| Stage 2 | Practically tested the four Repository Assurance Assistant Skills. | Reported complete; limitations retained. |
| Stage 3 | Created and verified the final validation report. | Reported complete; awaiting human review. |
| Stage 4 | Records human approval and the evidence in GOV-001. | Now authorised for this specific update. |

# **2\. What you are authorising**

The permitted write target is GOV-001 only. The authorised action is to record approval of the final validation report and the relevant Stage 2/Stage 3 evidence.

* Claude Code may inspect other files where needed for preflight and evidence verification.  
* Claude Code may write only to GOV-001.  
* No other repository file may be modified.  
* The approval is not an unconditional Pass, production-readiness approval, or broader Task 8 completion.

# **3\. Key information Claude Code must verify**

| Item | Expected reference / meaning |
| :---- | :---- |
| **Final report path** | validation/task-08-4-final-validation-report.md |
| **Expected report SHA-256** | c176ace4d7a07e800e763fd89cb9f3ff1ca2306218175e6d32883361ca2e70cf |
| **Evaluation outcome** | PROVISIONAL PARTIAL PASS — SUBJECT TO HUMAN REVIEW |
| **Permitted write target** | GOV-001 only |
| **Git operations** | No add, commit, push, reset or checkout |
| **Task boundary** | Do not record broader Task 8 completion |

# **4\. Step-by-step: what Claude Code will do**

## **Step 1 — Check the starting state**

Claude Code records the current Git HEAD and working-tree status. This provides a before-state to compare against after the update.

## **Step 2 — Confirm Manual mode**

You must visually confirm Manual mode in the Claude Code UI. A transcript field such as permissionMode is supporting evidence only; it does not replace checking the UI.

## **Step 3 — Inspect GOV-001**

Claude Code reads the relevant governance sections and checks the existing entry numbering, headings and recording conventions. It must not invent an identifier or append content in an unsuitable location.

## **Step 4 — Verify the final report**

Claude Code checks that the final report exists at the exact path and recalculates its SHA-256 hash. The calculated value must match the expected hash shown above.

## **Step 5 — Record the governance decision**

Only after all preflight checks pass, Claude Code adds the approval and Stage 2/Stage 3 evidence to GOV-001, preserving every known qualification.

## **Step 6 — Read back and verify**

Claude Code rereads the new entry, recalculates the GOV-001 hash, and compares Git HEAD and working-tree status with the preflight.

## **Step 7 — Stop and report**

Claude Code returns the requested execution report and stops. It must not start another task.

# **5\. Qualifications that must remain visible**

The governance record must preserve the following limitations. Recording approval does not erase or resolve them:

* Sampling formula discrepancy: GOV-001 / HRD-036 / D-84-3 uses the ceil-interval rule, while the revised A–K plan contains the floor-based formula. Do not silently choose one or rewrite either source.  
* RI-09: the main claim was confirmed, but its exact ID range was not independently confirmed.  
* Assurance Reporter R2 remains PARTIAL.  
* Assurance Reporter R8 remains provisional.  
* Precision and traceability remain NOT COMPUTED where recorded.  
* H-01 remains partially verified.  
* H-03 remains unresolved.  
* Same-model-family evaluation bias remains disclosed.

# **6\. What must not happen**

* Do not create new PCRs or change PCR statuses.  
* Do not modify GOV-002, CLAUDE.md, Skills, validation reports or any other file.  
* Do not run tests or invoke the RAA Skills.  
* Do not perform Git add, commit, push, reset or checkout operations.  
* Do not claim production readiness or an unconditional Pass.  
* Do not record broader Task 8 completion.  
* Do not attempt to repair unexpected changes. Stop and report them.

# **7\. How to judge the execution result**

A successful Stage 4 execution report should provide all of the following:

* Governance entry identifier and location in GOV-001.  
* Exact content recorded, including the outcome and qualifications.  
* Final GOV-001 SHA-256 hash.  
* Final Git HEAD.  
* Before-and-after working-tree status.  
* Confirmation that only GOV-001 was modified by this authorised operation.  
* Any unresolved discrepancy or failed verification.

If a preflight check fails, Claude Code must stop without writing. If an unexpected file change is detected after the write, it must report the discrepancy and must not attempt an unauthorised repair.

# **8\. Required closing status**

| TASK 8.4 GOVERNANCE APPROVAL RECORDED — PROVISIONAL PARTIAL PASS — BROADER TASK 8 COMPLETION NOT RECORDED. |
| :---- |

This closing status is appropriate only if the governance recording and verification actually succeed. Do not treat the prompt itself as evidence that the work has been completed.

# **Appendix A — Complete Claude Code execution prompt**

Copy the complete prompt below into the existing Claude Code session. Do not shorten or remove its restrictions.

| \# Task 8.4 — Stage 4: Governance Closure Recording\#\# AuthorisationThe human reviewer has explicitly authorised a narrowly scoped governance-recording update to \`GOV-001\`.\*\*Permitted write target:\*\* \`GOV-001\` only.\*\*No other repository file may be modified.\*\*\#\# ObjectiveRecord the human approval of the completed Task 8.4 final validation report and consolidate the Stage 2 and Stage 3 completion evidence in \`GOV-001\`.\#\#\# 1\. Mandatory preflightBefore making any changes:1\. Confirm the current Git HEAD.2\. Confirm the working-tree status.3\. Confirm Manual mode is active in the Claude Code UI. Do not rely solely on transcript metadata.4\. Read the relevant sections of \`GOV-001\`.5\. Verify that the final report exists at:   \`validation/task-08-4-final-validation-report.md\`6\. Recalculate its SHA-256 hash and compare it with the reported hash:   \`c176ace4d7a07e800e763fd89cb9f3ff1ca2306218175e6d32883361ca2e70cf\`7\. Inspect existing governance entries to determine the correct location and identifier conventions for the new recording.If any check fails, stop and report the discrepancy. Do not improvise.\#\#\# 2\. Governance recordingRecord the following, using the existing GOV-001 structure and conventions:\- Human approval of the Task 8.4 final validation report.\- Exact report path and verified SHA-256 hash.\- Stage 2 practical verification completion evidence.\- Stage 3 final report creation and verification evidence.\- The existing Stage 2 and Stage 3 release history and authorisation references, where supported by the repository evidence.\- The final evaluation outcome: \*\*PROVISIONAL PARTIAL PASS — SUBJECT TO HUMAN REVIEW\*\*.\- The outstanding qualifications and limitations, including:  \- Sampling formula discrepancy between the approved GOV-001 wording and the revised A–K plan.  \- RI-09 exact ID range not independently confirmed.  \- Reporter R2 remains PARTIAL.  \- Reporter R8 remains provisional.  \- Precision and traceability remain NOT COMPUTED where recorded.  \- H-01 remains partially verified.  \- H-03 remains unresolved.  \- Same-model-family evaluation bias.Do not silently resolve, remove or downgrade any qualification.\#\#\# 3\. Governance boundaries\- Do not create new PCRs.\- Do not change PCR status.\- Do not modify GOV-002.\- Do not modify CLAUDE.md, Skills, validation reports or any other file.\- Do not perform Git add, commit, push, reset or checkout operations.\- Do not execute tests or invoke the RAA Skills.\- Do not claim production readiness or unconditional Pass.\- Do not record broader Task 8 completion.\#\#\# 4\. Write and verificationAfter completing the update:1\. Read back the newly recorded section.2\. Verify that the entry is complete and consistent with the evidence.3\. Recalculate the final \`GOV-001\` SHA-256 hash.4\. Compare the Git HEAD and working-tree status with the preflight.5\. Confirm that only \`GOV-001\` was modified by this authorised operation.6\. Report any unexpected changes without attempting to repair them.\#\#\# 5\. Required execution reportReturn:\- Governance entry identifier and location.\- Exact content recorded.\- Final GOV-001 SHA-256 hash.\- Final Git HEAD.\- Before-and-after working-tree status.\- Confirmation of files modified.\- Any unresolved discrepancies.\*\*Required closing status:\*\*\`TASK 8.4 GOVERNANCE APPROVAL RECORDED — PROVISIONAL PARTIAL PASS — BROADER TASK 8 COMPLETION NOT RECORDED.\`Stop after reporting the result. Do not perform any subsequent task. |
| :---- |

# **Appendix B — After Claude Code finishes**

Save or copy Claude Code's complete execution report and bring it back for review. The report should be checked against the scope and evidence above. A successful write should not be assumed until the read-back, hash and working-tree checks are reported.

Remember: this stage records the approved Task 8.4 validation outcome. It does not close the wider Task 8 programme.
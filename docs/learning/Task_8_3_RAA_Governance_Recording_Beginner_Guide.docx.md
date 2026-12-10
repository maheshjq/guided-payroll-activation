**Task 8 — Governance Recording**

**RAA Design Decisions and Superseded Landing-Page Items**

*Beginner-friendly explanation \+ complete Claude Code prompt*

# **1\. What this task is about**

This task asks Claude Code to add a formal record of six Repository Assurance Assistant (RAA) design decisions and reconcile the old landing-page decisions as superseded or obsolete. The update is deliberately limited to one governance file: GOV-001.

The six decisions have already been approved by the human reviewer in the conversation. This step preserves those approvals in the project's governance register. It is a governance-recording task—not permission to build the RAA.

# **2\. Key terms in simple language**

| RAA — Repository Assurance Assistant | A set of reusable engineering-time capabilities that help a human inspect repository governance, specifications, traceability and gaps. In the approved initial scope, it is not a standalone application or autonomous agent. |
| :---- | :---- |
| **GOV-001** | The project's decision and baseline log. Formal governance decisions and authorizations are recorded here. |
| **GOV-002** | The project's change/control register. This task reads it for context but does not authorize changing it. |
| **HRD entry** | A human decision record. It captures what the human reviewer decided and the supporting context. |
| **AUTH entry** | An authorization record. It defines exactly what work is permitted and what remains outside permission. |
| **Additions-only update** | New records may be appended, but existing records must not be edited, deleted or rewritten. |
| **Superseded** | An earlier decision has been replaced by a newer direction. The old record remains in history. |
| **Obsolete** | An earlier requirement no longer applies to the current project direction. Its historical record is preserved. |
| **Default mode with permission prompts** | The required Claude Code mode for governed writes under H-03. If the mode cannot be confirmed, stop before editing. |
| **PCR** | A Project Change Request. The RAA may recommend human consideration but cannot create, register, approve or change its status. |
| **Task 8.3 authorization** | Separate permission to implement the Harness design. Recording design decisions does not grant this permission. |

# **3\. The six approved RAA decisions**

These decisions define what the first version of the RAA is allowed to be. They are approved design boundaries, not implementation authorization.

**RAA-D1 — Scope**

The RAA is a set of engineering-time Harness capabilities using reviewed Rules and Skills. It operates inside the main Claude Code session. It is not a standalone application or autonomous agent.

**RAA-D2 — CLAUDE.md §4**

No exception to §4 is required for this narrow RAA scope. Existing implementation and traceability restrictions continue to apply.

**RAA-D3 — Implementation form**

Use text-only SKILL.md procedures. Do not add validator scripts or check scripts in the initial scope.

**RAA-D4 — Governance traceability**

CLAUDE.md §8 and §9, together with H-01 and H-03, provide the accepted governance justification for this engineering-time tooling.

**RAA-D5 — Output**

Assurance reports remain in the Claude Code session. Do not write persistent reports into the repository.

**RAA-D6 — PCR authority**

The RAA may identify findings that could warrant a PCR and recommend human consideration. It must not create, register, approve or change PCR status.

# **4\. Reconciliation of the old landing-page decisions**

The practical project changed from a landing page to the Repository Assurance Assistant. The original Task 8.2 design record must remain intact for audit history.

| Item | Reconciliation |
| :---- | :---- |
| **HD-03** | Superseded by RAA-D1, RAA-D2 and RAA-D4. No landing-page location or §4 exception is required. |
| **HD-04** | Superseded by RAA-D3. The original landing-page demo-stack decision no longer applies. |
| **HD-09** | Obsolete — accessibility standard for the landing page. |
| **HD-10** | Obsolete — responsive breakpoints for the landing page. |
| **HD-15** | Obsolete — landing-page copy approval. |

Do not close unrelated HD items or unresolved Task 6 decisions. Do not delete or rewrite the original Task 8.2 design record.

# **5\. Why the authorization boundary matters**

The AUTH entry created by this task must authorize only the GOV-001 update. It must not be interpreted as permission to implement the RAA or make other repository changes.

* No Task 8.3 implementation.  
* No creation or storage of .claude/skills/ files.  
* No Rules, Hooks, Plugins or settings changes.  
* No validator scripts or dependency installation.  
* No Agent SDK work (Task 9).  
* No application implementation (Tasks 10–12).  
* No Git staging, commits or other Git write operations.

In short: the design decisions are approved, but implementation is not yet authorized.

# **6\. What Claude Code must check before editing**

**Confirm the session mode:** The active session must be in Default mode with permission prompts. If it cannot be confirmed, stop without changing anything.

**Read the latest governance files:** Read GOV-001 and GOV-002 so the new records fit the current structure and do not conflict with existing entries.

**Check identifiers:** Find the next valid HRD and AUTH identifiers. Never guess or reuse an identifier.

**Capture the starting hash:** Calculate GOV-001's SHA-256 hash before editing. This provides a reference for comparison.

**Make only the permitted update:** Append the new decision and authorization records to GOV-001. Do not alter existing entries or other files.

# **7\. How to understand the validation report**

| Check | What it means |
| :---- | :---- |
| **YAML parses** | The GOV-001 file remains valid YAML and can be read by a YAML parser. |
| **No duplicate IDs** | New HRD/AUTH identifiers do not duplicate existing identifiers. |
| **Cross-references work** | The new HRD and AUTH entries refer to each other correctly and referenced records exist. |
| **Existing records unchanged** | The update adds new content without rewriting earlier governance decisions. |
| **Only GOV-001 changed** | No other repository file was modified during this task. |
| **Git status reported** | Claude Code reports modified and untracked files, but does not stage or commit anything. |

# **8\. Complete Claude Code prompt**

Copy the complete prompt below into Claude Code. It is preserved in full for reuse.

\# Task 8 — Record RAA Design Decisions and Reconcile Superseded Items

 

Perform one narrowly scoped, additions-only governance update.

 

\#\# 1\. Preconditions

 

\- Confirm the active Claude Code session is in \*\*Default mode with permission prompts\*\*.

\- If the mode cannot be confirmed, STOP without making changes.

\- Read the latest GOV-001 and GOV-002 before editing.

\- Check existing identifiers and follow the established YAML structure.

\- Do not assume the next HRD/AUTH identifiers; verify them first.

 

\#\# 2\. Record the six human-approved RAA decisions

 

Record the user's approvals from this conversation as formal decision evidence:

 

\- \*\*RAA-D1 — Scope:\*\* Repository Assurance Assistant is a set of engineering-time Harness capabilities using reviewed Rules and Skills, operating within the main Claude Code session. It is not a standalone application or autonomous agent.

\- \*\*RAA-D2 — CLAUDE.md §4:\*\* No §4 exception is required for this narrowly defined RAA scope. Existing implementation and traceability restrictions remain applicable.

\- \*\*RAA-D3 — Implementation form:\*\* Text-only \`SKILL.md\` procedures. No validator scripts or check scripts in the initial scope.

\- \*\*RAA-D4 — Governance traceability:\*\* CLAUDE.md §8 and §9, H-01 and H-03 provide the accepted governance justification for this engineering-time tooling.

\- \*\*RAA-D5 — Output:\*\* Assurance reports remain session-only. No persistent repository output.

\- \*\*RAA-D6 — PCR authority:\*\* RAA may identify findings that could warrant a PCR and recommend human consideration. It cannot create, register, approve or change PCR status.

 

Record these as human-approved design decisions, preserving their approval provenance. Do not invent approval dates or additional approvals.

 

\#\# 3\. Reconcile superseded landing-page items

 

Add a clear reconciliation record:

 

\- \*\*HD-03:\*\* Superseded by RAA-D1, RAA-D2 and RAA-D4. No landing-page location or §4 exception is required.

\- \*\*HD-04:\*\* Superseded by RAA-D3. The original landing-page demo-stack decision no longer applies.

\- \*\*HD-09:\*\* Obsolete — accessibility standard for the landing page.

\- \*\*HD-10:\*\* Obsolete — responsive breakpoints for the landing page.

\- \*\*HD-15:\*\* Obsolete — landing-page copy approval.

 

Preserve the historical Task 8.2 design record. Do not delete or rewrite its original decisions, identifiers or content.

 

Do not close unrelated HD items or Task 6 decisions.

 

\#\# 4\. Authorization boundary

 

The new AUTH entry must authorize only this GOV-001 update.

 

Explicitly state that this update does NOT authorize:

 

\- Task 8.3 implementation.

\- Creation or storage of \`.claude/skills/\` files.

\- Rules, Hooks, Plugins or settings changes.

\- Validator scripts or dependency installation.

\- Agent SDK work (Task 9).

\- Application implementation (Tasks 10–12).

\- Git staging, commits or other Git write operations.

 

The six RAA decisions are approved design decisions, not implementation authorization.

 

\#\# 5\. File and change restrictions

 

\- Modify only \`docs/governance/GOV-001-decision-and-baseline-log.yaml\`.

\- Add entries only; do not alter existing records.

\- Do not modify GOV-002, CLAUDE.md, REP-001, REP-002 or any other file.

\- Do not stage or commit anything.

\- Do not change user-level or company-managed settings.

 

\#\# 6\. Validation and completion report

 

Before and after the update:

 

1\. Capture the GOV-001 SHA-256 hash.

2\. Validate YAML parsing and duplicate identifiers.

3\. Confirm all new cross-references are valid.

4\. Confirm existing records remain unchanged.

5\. Confirm only GOV-001 changed during this operation.

6\. Report the Git status without performing Git writes.

 

Return:

 

\- New HRD/AUTH identifiers.

\- The recorded RAA decisions and reconciliation.

\- Before/after hashes.

\- Validation results.

\- Git status.

\- Explicit confirmation that Task 8.3 remains unauthorised.

 

If any precondition or validation fails, stop and report the issue without attempting unrelated repairs.

# **9\. Completion checklist**

☐ I confirmed Claude Code is in Default mode with permission prompts.

☐ Claude Code checked the latest GOV-001 and GOV-002.

☐ The next HRD and AUTH identifiers were verified, not guessed.

☐ Only GOV-001 was modified.

☐ The six RAA decisions were recorded with correct approval provenance.

☐ HD-03, HD-04, HD-09, HD-10 and HD-15 were reconciled without deleting historical records.

☐ The AUTH entry authorizes only the GOV-001 update.

☐ YAML, duplicate-ID and cross-reference checks passed.

☐ Before-and-after hashes were reported.

☐ Git status was reported; nothing was staged or committed.

☐ Task 8.3 remains unauthorised.

# **10\. What to do after Claude Code finishes**

Review the completion report: check the identifiers, file path, hashes, validation results and Git status. Share the report for review before moving to the next Task 8 decision. A successful GOV-001 update does not authorize creating Skill files or beginning Task 8.3.
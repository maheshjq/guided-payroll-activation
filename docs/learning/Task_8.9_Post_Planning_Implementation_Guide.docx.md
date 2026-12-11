# **Task 8.3 — Post-Planning** **Implementation Guide**

**Purpose:** A practical guide for moving from Claude Code’s approved implementation plan to the controlled creation and review of the four Repository Assurance Assistant (RAA) Skills in the existing banking-customer-domain repository.

| CURRENT POSITIONPlanning and read-only baseline inspection are complete. Implementation has not yet started. Claude Code reported that the session was still in Plan mode and correctly stopped before the first repository write. |
| :---- |

# **1\. What Task 8.3 implements**

Task 8.3 implements the initial Repository Assurance Assistant inside the existing banking-customer-domain repository. The RAA is an engineering-time capability used within the main Claude Code session. It is not a standalone application or a separate agent.

The implementation consists of exactly four text-only SKILL.md files:

* .claude/skills/repository-inspector/SKILL.md — examines repository structure, artefacts, implementation evidence and relationships.  
* .claude/skills/governance-auditor/SKILL.md — examines governance instructions, decisions, authorisations, status and evidence.  
* .claude/skills/specification-analyst/SKILL.md — examines specification quality, business-to-implementation traceability, ambiguity and gaps.  
* .claude/skills/assurance-reporter/SKILL.md — consolidates the other Skills’ findings into a traceable Repository Assurance Report.

# **2\. What has already happened during planning**

Claude Code completed a read-only baseline inspection in Plan mode and prepared the implementation plan. It reported:

* The session was in Plan mode; therefore, no repository writes were possible.  
* No GOV-001 authorisation entry or Skill files had been created.  
* The working tree already contained user changes: GOV-001 and GOV-002 were modified, with eight untracked files reported. These must be preserved.  
* The existing root CLAUDE.md is authoritative and must not be modified.  
* The proposed .claude/skills/ location has no existing project Skills or identified name conflicts.  
* The plan is to record HRD-035/AUTH-048 in GOV-001 before creating the four Skills.

These are observations reported by Claude Code during planning. They are not evidence that implementation has occurred.

# **3\. Preconditions before the first write**

1. Switch Claude Code to Manual mode. Press Shift+Tab until the interface explicitly displays “Manual mode on”. Do not select Auto-accept or Auto mode.  
2. Send the implementation confirmation prompt in Section 8 below.  
3. Claude Code must independently check the current session record as supporting evidence. The transcript alone is not a substitute for the visible Manual-mode confirmation.  
4. Every authorised write must trigger an individual permission prompt. Approve only the specific write using “Yes” / allow once. Do not choose “Always allow”.  
5. If Manual mode cannot be confirmed, a permission prompt is absent, a write is accepted without the expected user\_temporary permission decision, or a material scope conflict appears, Claude Code must stop and report.

# **4\. Controlled implementation sequence**

## **Step 1 — Record the authorisation in GOV-001**

Claude Code adds HRD-035 and AUTH-048 using additions-only edits, following the existing HRD-034/AUTH-047 pattern. The entry records the Task 8.3 authorisation and its precise scope. It must not silently ratify or expand other decisions. HD-11 and H-01 are noted only as stated in the Task 8.3 brief, not separately decided.

## **Step 2 — Verify the GOV-001 edit**

Each edit must have an individual permission prompt and the resulting permission evidence must show user\_temporary. Claude Code then checks that the new blocks are insert-only and that the pre-existing GOV-001 content is otherwise preserved. If this proof fails, stop.

## **Step 3 — Create the four Skills**

Create only the four specified SKILL.md files under .claude/skills/. Each file is created separately and each write requires its own permission prompt. The files are text-only, with name and description frontmatter; no allowed-tools field.

## **Step 4 — Review the Skills**

Read all four files back. Check their required sections, consistent evidence classes and severity/confidence scales, repository-grounded references, safety boundaries, and absence of pre-approved tools. Verify cited paths, identifiers and CLAUDE.md section references against repository evidence. Corrections are permitted only within the four authorised Skill files and require individual prompts.

## **Step 5 — Perform final read-only checks**

Verify that CLAUDE.md, GOV-002 and settings.local.json remain unchanged using the planned hash checks; verify the GOV-001 insert-only proof; inspect Git status without making Git changes; and inspect the permitted transcript evidence to confirm the expected permission decisions.

## **Step 6 — Produce the implementation report**

Claude Code reports the exact files created, checks performed, evidence and limitations, any deviations, and the proposed Task 8.4 demonstration. The report is session-only by default; it is not saved into the repository unless separately authorised.

# **5\. Implementation boundaries**

The authorised repository writes are limited to:

* GOV-001: additions HRD-035 and AUTH-048, as the authorisation record.  
* Four new files: the four SKILL.md paths listed in Section 1\.

The following are not authorised by Task 8.3:

* Any modification to CLAUDE.md, GOV-002, settings, existing governance records beyond the specified GOV-001 additions, or existing user files.  
* Hooks, Hook scripts, Plugins, validator scripts, dependency installation, application code, specifications or other artefacts.  
* PCR creation, registration, approval or status changes; approval or ratification of governance decisions.  
* Git staging, commits, reset, revert, cleanup or other Git writes.  
* Changing Claude Code permissions or operating mode, or bypassing/modifying company-managed security controls.

# **6\. How the Skills should behave**

All four Skills are read-only by default and must use evidence from the actual repository. They must not invent files, identifiers, line numbers, hashes, approvals, decisions or relationships.

The common evidence classes are:

* C — Confirmed  
* W — Working baseline  
* A — Assumption  
* G — Information gap  
* D — Decision requiring approval

A material finding should include an identifier, description, repository path, file/line or record reference where available, supporting excerpt or hash where available, inspection method, evidence class, confidence, severity, implication and suggested next action. The Skills must keep evidence status, artefact lifecycle, readiness, human approval and implementation authorisation separate.

# **7\. What Task 8.3 does not prove**

* It does not prove that Claude Code discovers and loads the Skills correctly; that is tested during Task 8.4.  
* It does not establish that the Skills are validated or production-ready.  
* It does not resolve the open H-03 environment mismatch or upgrade H-01 from PARTIALLY VERIFIED.  
* It does not authorise persistent reports, always-on CLAUDE.md rules, Hooks, Plugins or future repository changes.  
* It does not include a Git commit.

# **8\. Exact prompt to send after switching to Manual mode**

Once the Claude Code interface visibly displays “Manual mode on”, send the following message exactly. It confirms the implementation gate and retains the individual-permission and stop conditions.

| Manual mode is on. Proceed with the approved Task 8.3 implementation plan and the three clarifications. Request permission individually for every authorised write. Stop if any permission or scope check fails. |
| :---- |

# **9\. What to do when Claude Code asks for permission**

Read each permission request before approving it. Confirm that the requested action matches the approved sequence and the exact authorised path. Use the one-time approval option only. Do not approve broader commands, additional files, settings changes or unrelated work.

Stop and bring the request back for review if:

* The target path is not GOV-001 or one of the four authorised Skill paths.  
* The requested operation would alter CLAUDE.md, GOV-002, settings or another existing artefact.  
* Claude requests a Hook, Plugin, script, dependency, Python execution or Git write.  
* The permission prompt offers only a persistent/always-allow grant.  
* Claude cannot demonstrate the expected permission evidence or reports an unexpected change.

# **10\. Completion checklist**

**☐** Manual mode was visibly confirmed before the first write.

**☐** HRD-035/AUTH-048 were added to GOV-001 before Skill creation.

**☐** Every write had an individual permission prompt and the expected user\_temporary evidence.

**☐** Exactly four intended SKILL.md files were created.

**☐** All four Skills were read back and reviewed.

**☐** CLAUDE.md, GOV-002 and settings.local.json were not changed.

**☐** No unrelated files or user changes were overwritten or removed.

**☐** No Hooks, Plugins, scripts, dependencies, approvals, PCR changes or Git writes occurred.

**☐** Final Git status and integrity checks were reported.

**☐** Limitations and Task 8.4 test plan were clearly stated.

# **11\. Transition to Task 8.4**

After Task 8.3 is reported complete, Task 8.4 should test the Skills by invoking them against the live banking-customer-domain repository. The planned known-answer cases include the missing .gitattributes reference, the lag between CLAUDE.md §3 and GOV-001, the unregistered REP prefix, and README §2 omissions. The evaluation should compare actual findings with the expected conditions, check evidence quality and traceability, and observe H-01/H-03 permission behaviour. These are evaluation activities, not additional Task 8.3 implementation writes.

# **12\. Practical operating principle**

Keep the work focused: establish the authorisation record, create the four Skills, verify the result, and move to practical testing. Do not reopen settled design decisions unless an actual implementation conflict or safety issue requires it.
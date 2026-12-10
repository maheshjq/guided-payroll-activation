**TASK 8 — HD-07**

# Harness Script and Hook Location Assessment

*Beginner-Friendly Learning & Execution Guide*

Purpose: help you understand what HD-07 is investigating, why the location decision matters, how to run the read-only assessment in Claude Code, and how to interpret the resulting report.

# **1\. What is HD-07 about?**

HD-07 asks where future Claude Code Harness Hooks and any supporting scripts should be located. A Hook is an automation mechanism that Claude Code can run in response to a supported event. A supporting script is a separate executable file that a Hook may call to perform a check or action.

The decision is not simply about which folder looks convenient. The location affects security, permissions, portability, auditability, repository change control and compliance with the existing project rules—especially CLAUDE.md §10 and the unresolved Task 6 decision D-T6-05.

Important: the current RAA design is limited to reviewed, text-only Skills and Rules in the main Claude Code session. The assessment must establish whether executable scripts are actually needed. Do not assume that Hooks or scripts are required just because they are part of the broader Harness design.

# **2\. Key concepts in simple terms**

* **Harness —** The controlled engineering environment and its mechanisms for guiding and governing work.  
* **Hook —** A configured action that Claude Code can invoke when a supported event occurs. Its exact behaviour depends on the installed version and configuration.  
* **Supporting script —** A separate program or command that a Hook may call. It can perform checks, but it also introduces executable-code and permission considerations.  
* **External tooling location —** A location outside the project repository where supporting scripts may be stored.  
* **Project-local tooling —** Scripts or configuration stored inside the project repository and therefore potentially tracked and governed with the project.  
* **Hybrid approach —** A design that keeps Hook configuration in the project but stores supporting scripts externally.  
* **D-T6-05 —** An unresolved Task 6 decision concerning specification, schema and validator locations. HD-07 must not silently resolve it.  
* **PCR —** A Proposal Change Request used by the project's governance process to propose and approve controlled changes.  
* **GOV-001 / GOV-002 —** GOV-001 records decisions and authorizations; GOV-002 contains the PCR/change-control register.

# **3\. Why are there four location options?**

## **Option 1 — External tooling location**

Keep supporting scripts outside the repository. This may reduce repository changes, but the assessment must examine access control, portability, path reliability and how versions are governed.

## **Option 2 — Project-local tooling location**

Store supporting scripts in a controlled directory inside the repository. This may improve versioning and portability, but it creates repository artefacts and invokes the project's change-control and isolation requirements.

## **Option 3 — Hook configuration without supporting scripts**

Use only Hook configuration or built-in command capabilities, if the installed Claude Code version supports the required behaviour. The assessment must verify the actual capabilities rather than assume them.

## **Option 4 — Hybrid approach**

Keep Hook configuration in the project while keeping supporting scripts outside it. This may combine project-level visibility with external script storage, but introduces path, deployment and governance dependencies.

# **4\. What must the assessment establish?**

* Read the current CLAUDE.md requirements, especially §§6, 8, 9 and 10\.  
* Check GOV-001 records HRD-027 through HRD-031 and relevant AUTH records.  
* Review GOV-002 and relevant PCRs.  
* Inspect D-T6-05 and the supporting Task 6 evidence without deciding it.  
* Review Task 8.1 and Task 8.2 reports, repository structure and README conventions.  
* Identify the installed Claude Code version and the locally documented Hook capabilities.  
* Determine whether Hooks can run without project-local scripts and whether external script paths are supported.  
* Compare all four options for security, least privilege, maintainability, portability, auditability and governance impact.  
* Assess whether HD-08, HD-12 or D-T6-05 affects the recommendation.  
* Recommend whether HD-07 can be decided now, should be deferred, or should be split into separate decisions.

# **5\. Evidence classifications**

* **C — Confirmed:** Directly verified fact or evidence.  
* **W — Working baseline:** A current working position that has not necessarily received formal approval.  
* **A — Assumption:** Something presumed for analysis but not verified.  
* **G — Information gap:** Information that is missing or not yet verified.  
* **D — Decision requiring approval:** A matter that needs an authorized human decision.  
* **P — Proposed interpretation:** A recommendation or suggested approach, not an approved decision.

# **6\. How to run the assessment**

1. Open the correct Banking Customer Onboarding repository in Claude Code.  
2. Check that Claude Code is operating in Default mode, consistent with the H-03 design. Do not use Auto Mode while the recorded environment mismatch remains unresolved and technically unverified.  
3. Copy the complete prompt in Section 8 of this guide into Claude Code.  
4. Allow only read-only inspection. If Claude Code asks to perform a write, install, settings change, Hook execution or Git operation, do not approve it as part of this assessment.  
5. Wait for the report and review its evidence, options comparison, recommendation and final unchanged-state confirmation.  
6. Share the complete report for review before making any HD-07 decision.

# **7\. What this assessment does NOT authorize**

This is read-only reconnaissance and response-only reporting. It does not authorize creating or editing repository files, creating .claude/ or Hook configuration, writing Skills or scripts, installing dependencies or plugins, changing settings or permissions, executing Hooks or scripts, changing Git state, or creating HRD/AUTH/PCR governance records. It does not authorize Task 8.3 or Task 8.4.

A recommendation in the report is not an approved decision. If a location is recommended, the user must review and explicitly approve the decision before a separate governance-recording or implementation step.

# **8\. Complete Claude Code prompt (preserved)**

The prompt below is reproduced in full from the supplied text. Use it as the assessment instruction. Do not shorten it or treat it as implementation authorization.

\# Task 8 — HD-07: Harness Script and Hook Location Assessment  
   
\#\# 1\. Objective  
   
Conduct a read-only assessment to determine the appropriate location and operating arrangement for future Claude Code Harness Hooks and any supporting scripts for the Repository Assurance Assistant (RAA).  
   
This is an assessment only. Do not implement or modify anything.  
   
\#\# 2\. Governing context  
   
Use the current repository state and existing governance records as the source of truth.  
   
Relevant decisions and constraints:  
   
\- HRD-027: H-01 and H-03 design decisions.  
\- HRD-028: Auto Mode restriction until the environment mismatch is corrected and technically verified.  
\- HRD-029: RAA-D1 through RAA-D6 approved design decisions.  
\- HRD-030: HD-05 active-scope manifest deferred.  
\- HRD-031: HD-06 Option C approved.  
\- AUTH-044: Authorizes only the GOV-001 update already completed; it does not authorize this assessment's implementation or repository changes.  
\- CLAUDE.md §8: Governance and change-control requirements.  
\- CLAUDE.md §10: Repository isolation, tooling and validator-location requirements.  
\- D-T6-05: Unresolved specification/schema/validator location decision.  
\- GOV-002: Existing change-control and PCR register.  
\- REP-001 and REP-002: Repository inventory and map.  
   
The RAA design is limited to reviewed, text-only Skills and Rules within the main Claude Code session. It is not a standalone application or autonomous agent.  
   
Task 8.3 and Task 8.4 remain unauthorized.  
   
\#\# 3\. Assessment activities  
   
\#\#\# A. Inspect existing requirements  
   
Read the current versions of:  
   
\- CLAUDE.md, especially §§6, 8, 9 and 10\.  
\- GOV-001, including HRD-027 through HRD-031 and relevant authorization records.  
\- GOV-002, including relevant PCRs.  
\- The D-T6-05 decision and associated Task 6 evidence.  
\- Task 8.1 and Task 8.2 assessment reports.  
\- The current repository structure and README conventions.  
   
Identify the exact constraints governing scripts, Hooks, validators, tooling and repository-local files.  
   
\#\#\# B. Inspect the installed Claude Code environment  
   
Determine, using available local documentation and read-only inspection:  
   
\- Installed Claude Code version.  
\- Supported Hook mechanisms and event types.  
\- Whether Hooks can execute without project-local scripts.  
\- How Hook commands are configured.  
\- Whether external script paths are supported and under what constraints.  
\- How permissions and operating mode affect Hook execution.  
\- Any limitations or uncertainties in the available documentation.  
   
Do not assume a capability is supported merely because it exists in another version or environment.  
   
Clearly distinguish documented capabilities, directly observed facts, assumptions and information gaps.  
   
\#\#\# C. Compare location options  
   
Assess at least these options:  
   
1\. \*\*External tooling location:\*\* Keep supporting scripts outside the project repository.  
2\. \*\*Project-local tooling location:\*\* Store supporting scripts in a controlled repository directory.  
3\. \*\*Hook configuration without supporting scripts:\*\* Use only supported Hook configuration where technically feasible.  
4\. \*\*Hybrid approach:\*\* Keep Hook configuration in the project while keeping supporting scripts outside the repository.  
   
For each option, assess:  
   
\- Compliance with CLAUDE.md §10.  
\- Compatibility with D-T6-05.  
\- Security and least-privilege implications.  
\- Portability and maintainability.  
\- Version-control and change-control implications.  
\- Evidence and auditability.  
\- Whether it introduces another source of scope or authorization authority.  
\- Whether it can support the approved RAA design.  
   
Do not assume any option is approved.  
   
\#\#\# D. Identify unresolved dependencies  
   
Explicitly assess:  
   
\- Whether HD-07 can be decided independently of D-T6-05.  
\- Whether HD-08 (evidence-log location) affects the recommendation.  
\- Whether HD-12 (GOV-001 versus CLAUDE.md precedence) affects the recommendation.  
\- Whether the current RAA design actually requires executable scripts.  
\- Whether any proposed location would require a CLAUDE.md PCR or another governance update.  
   
Do not close or resolve these other decisions.  
   
\#\#\# E. Make a recommendation  
   
Recommend the simplest arrangement that:  
   
\- Respects the existing repository governance.  
\- Does not create an unnecessary second authority.  
\- Supports the approved RAA design.  
\- Does not introduce unauthorized scripts or execution capabilities.  
\- Can be verified before implementation.  
   
State whether HD-07 should be decided now, deferred pending D-T6-05, or split into separate decisions for Hook configuration and supporting scripts.  
   
\#\# 4\. Strict execution boundaries  
   
This is read-only reconnaissance and response-only reporting.  
   
You MUST NOT:  
   
\- Create, edit, delete, move or rename any repository file.  
\- Create .claude/, Hook configuration, Skills, scripts or validator files.  
\- Modify CLAUDE.md, GOV-001, GOV-002, README or repository maps.  
\- Install dependencies or plugins.  
\- Change Claude Code settings, permissions or operating mode.  
\- Execute Hooks or test scripts.  
\- Stage, commit, discard or otherwise modify Git state.  
\- Create an HRD, AUTH, PCR or any other governance record.  
\- Treat this prompt as authorization for Task 8.3 or Task 8.4.  
   
Use read-only inspection commands only.  
   
\#\# 5\. Required report structure  
   
Return a report with:  
   
1\. Executive recommendation.  
2\. Verified repository and governance evidence.  
3\. Verified Claude Code capabilities and version.  
4\. Location options comparison.  
5\. Security and governance implications.  
6\. Dependencies and unresolved information gaps.  
7\. Proposed HD-07 disposition.  
8\. Exact decisions requiring human approval.  
9\. Confirmation of files, settings and Git state remaining unchanged.  
   
Use the evidence classifications:  
   
\- C — Confirmed.  
\- W — Working baseline.  
\- A — Assumption.  
\- G — Information gap.  
\- D — Decision requiring approval.  
\- P — Proposed interpretation.  
   
Do not promote assumptions or proposals to confirmed decisions.  
   
\*\*Final boundary:\*\* This assessment does not authorize implementation. Task 8.3 and Task 8.4 remain unauthorized.

# **9\. Review checklist for the returned report**

☐ Does the report identify the correct repository and current Claude Code version?

☐ Does it distinguish locally documented capabilities from tested behaviour?

☐ Does it assess all four location options?

☐ Does it explain the relationship with CLAUDE.md §10 and D-T6-05?

☐ Does it discuss HD-08 and HD-12 without silently resolving them?

☐ Does it establish whether executable scripts are actually needed for the approved RAA scope?

☐ Does it clearly identify assumptions and information gaps?

☐ Does it confirm that no files, settings, permissions or Git state changed?

☐ Does it explicitly state that Task 8.3 and Task 8.4 remain unauthorized?

# **10\. Glossary**

* **RAA —** Repository Assurance Assistant.  
* **CLI —** Command-line interface; the terminal-based way of running a tool such as Claude Code.  
* **Least privilege —** Giving a tool or process only the permissions it needs, and no more.  
* **Portability —** How reliably a setup can be moved or reproduced in another environment.  
* **Auditability —** The ability to inspect evidence and understand what was configured, changed or executed.  
* **Read-only assessment —** Inspection and analysis without changing files, settings or repository state.  
* **Response-only report —** Findings returned in the conversation rather than saved as repository artefacts.

**Governance reminder: assessment is not authorization. Human approval and a separate authorization are required before any implementation.**
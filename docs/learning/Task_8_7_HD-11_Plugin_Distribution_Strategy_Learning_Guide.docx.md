# **Task 8 — HD-11** **Plugin Distribution Strategy**

*Beginner-friendly learning and execution guide*

Purpose: understand the HD-11 decision, run the read-only assessment in Claude Code, and review its recommendation. The complete prompt supplied by the user is reproduced in Section 8\.

# **1\. What is HD-11?**

HD-11 asks how the Repository Assurance Assistant (RAA) should be packaged and distributed. The decision is whether to keep it as project-level Rules and text-only Skills, or package it as a Claude Code Plugin.

A Plugin is a packaging and distribution mechanism for Claude Code capabilities. Using Skills does not automatically mean a Plugin is required.

# **2\. Why assess this now?**

The approved RAA direction is intentionally narrow: it operates inside the main Claude Code session, uses reviewed Rules and text-only SKILL.md procedures, and keeps assurance reports session-only. A standalone application or autonomous agent is not approved.

The assessment should establish whether Plugin packaging solves a real current need or adds unnecessary installation, permission, maintenance and governance complexity.

# **3\. The four options**

**Option A — No Plugin:** Keep RAA as project-level root CLAUDE.md Rules and text-only Skills. This is the simplest project-specific approach.

**Option B — Project-local Plugin:** Package RAA capabilities as a Plugin within the project repository. This adds Plugin configuration and lifecycle considerations.

**Option C — External or shared Plugin:** Package RAA as a reusable Plugin for multiple projects or teams. This is relevant if a genuine cross-project distribution need exists.

**Option D — Hybrid:** Keep project-specific governance in CLAUDE.md and GOV records, while distributing reusable RAA procedures through a Plugin.

# **4\. What the assessment must verify**

* The actual installed Claude Code version.  
* What local Plugin documentation confirms about manifests, packaging, installation and distribution.  
* Whether Plugin components introduce additional permissions, execution paths or dependencies.  
* Whether the repository already contains Plugin configuration.  
* How each option fits the approved RAA decisions and Task 8 boundaries.  
* What future evidence would justify reconsidering Plugin packaging.

# **5\. Governance boundaries**

This is a read-only assessment. It does not authorize creating a Plugin, manifest, directory, Skill, Rule or Hook. It does not authorize settings changes, dependency installation, repository edits, Git operations or implementation under Task 8.3 or Task 8.4.

A recommendation is not an approved decision. Any HD-11 decision must be explicitly approved and then recorded through the appropriate GOV-001 process.

# **6\. How to run the assessment**

1. Open the banking customer onboarding repository in Claude Code.  
2. Switch to Plan mode for the read-only inspection.  
3. Copy the complete prompt in Section 8 into Claude Code.  
4. Review the report, especially its evidence, version-specific claims, options comparison and limitations.  
5. Share the report for review before approving or recording an HD-11 decision.

# **7\. What a good result should contain**

* A clear distinction between verified local documentation, assumptions and information gaps.  
* Evidence from the actual repository and installed Claude Code version.  
* A comparison of all four options against the approved RAA design.  
* Benefits, costs, security implications and governance risks.  
* A recommendation and proposed HD-11 decision wording.  
* No repository, settings, Plugin, Skill, Rule, Hook or Git changes.

# **8\. Complete Claude Code prompt — supplied wording**

\# HD-11 — Plugin Distribution Strategy Assessment  
   
\#\# Objective  
   
Assess whether the Repository Assurance Assistant (RAA), under the currently approved Task 8 design, requires a Claude Code Plugin or should remain implemented as project-level Rules and text-only Skills.  
   
Make a recommendation based on the actual repository, installed Claude Code version and locally available documentation.  
   
\#\# 1\. Establish the approved baseline  
   
Inspect and use:  
   
\- \`CLAUDE.md\`  
\- \`docs/governance/GOV-001-decision-and-baseline-log.yaml\`  
\- \`docs/governance/GOV-002...\` (identify the actual filename)  
\- The Task 8.1 and Task 8.2 validation reports, where available  
\- HRD-027 through HRD-034 and their corresponding AUTH records  
\- Relevant Task 6 unresolved decisions  
\- The approved RAA design decisions RAA-D1 through RAA-D6  
   
Confirm the following:  
   
\- RAA is an engineering-time Harness capability operating within the main Claude Code session.  
\- RAA uses reviewed Rules and text-only \`SKILL.md\` procedures.  
\- No standalone application or autonomous agent is approved.  
\- No validator/check scripts or dependency installations are approved.  
\- RAA reports remain session-only.  
\- GOV-001 and GOV-002 remain the governance authorities.  
\- No Plugin has yet been approved for RAA.  
\- Task 8.3 and Task 8.4 remain unauthorized.  
   
Do not assume any proposed Skill or Plugin already exists.  
   
\#\# 2\. Inspect the actual environment  
   
Read-only inspect:  
   
\- Installed Claude Code version.  
\- Available local Plugin documentation.  
\- Plugin manifest and directory conventions.  
\- How Plugin Skills, Hooks, Rules and other components are packaged.  
\- Whether Plugins can be project-local or user-level.  
\- How Plugins are enabled, disabled, updated and distributed.  
\- Whether Plugin installation introduces additional permissions, execution paths or dependencies.  
\- Existing repository structure and any current Plugin configuration.  
   
Distinguish documented capabilities from features that are merely assumed or not verified in this environment.  
   
\#\# 3\. Compare the following options  
   
\*\*Option A — No Plugin\*\*  
   
Keep RAA as project-level root \`CLAUDE.md\` Rules and text-only Skills.  
   
\*\*Option B — Project-local Plugin\*\*  
   
Package RAA capabilities as a Plugin within the project repository.  
   
\*\*Option C — External or shared Plugin\*\*  
   
Package RAA as a reusable Plugin that could be distributed across projects or teams.  
   
\*\*Option D — Hybrid\*\*  
   
Keep project-specific governance in \`CLAUDE.md\` and GOV records, while distributing reusable RAA procedures through a Plugin.  
   
For each option, assess:  
   
\- Fit with approved RAA design.  
\- Governance and authorization implications.  
\- Security and least-privilege implications.  
\- Portability and reusability.  
\- Maintainability and version control.  
\- Installation and dependency requirements.  
\- Risk of creating a second source of governance authority.  
\- Whether it introduces unnecessary complexity at the current stage.  
   
\#\# 4\. Assess the future architecture  
   
Consider the finalized hybrid Harness architecture and the programme boundaries:  
   
\- Task 8: Rules, Skills, Hooks and Plugins.  
\- Task 9: Agent SDK and agentic engineering loop.  
\- Task 13: Evaluation Harness.  
\- Task 14: Feedback and continuous improvement.  
\- Task 15: Production hardening, deployment and observability.  
   
Explain whether Plugin packaging is necessary now or whether it should be deferred until reuse, distribution or integration requirements become clearer.  
   
Do not treat a future architectural possibility as an existing implementation.  
   
\#\# 5\. Make a recommendation  
   
Recommend one option and explain:  
   
1\. Why it best fits the approved RAA design.  
2\. What capabilities are actually needed now.  
3\. What additional capabilities a Plugin would introduce.  
4\. What risks or costs it would create.  
5\. What evidence would justify reconsidering the decision later.  
   
Identify any unresolved decisions or dependencies.  
   
\#\# 6\. Required output  
   
Produce a concise HD-11 assessment report containing:  
   
\- Assessment scope and environment.  
\- Confirmed evidence.  
\- Options comparison.  
\- Recommended option and rationale.  
\- Risks and limitations.  
\- Proposed HD-11 decision wording.  
\- Decisions requiring explicit human approval.  
\- Dependencies and recommended next step.  
   
Classify conclusions appropriately as Confirmed, Working Baseline, Assumption, Information Gap, or Decision Required.  
   
\#\# 7\. Strict execution boundaries  
   
This is a read-only assessment.  
   
Do NOT:  
   
\- Create, edit or delete repository files.  
\- Create a Plugin manifest or Plugin directory.  
\- Create or edit Skills, Rules or Hooks.  
\- Install or enable a Plugin.  
\- Change Claude Code settings or permissions.  
\- Install dependencies or execute implementation scripts.  
\- Modify GOV-001, GOV-002 or CLAUDE.md.  
\- Create HRD, AUTH or PCR records.  
\- Perform Git staging, commits or other Git write operations.  
\- Begin Task 8.3 or Task 8.4.  
   
Do not claim that a Plugin exists or is supported by the installed version unless verified from available evidence.  
   
\*\*Task 8.3 and Task 8.4 remain unauthorized. No implementation authorization is granted by this assessment.\*\*

# **9\. Completion checklist**

☐ Assessment performed in Plan mode and remained read-only.

☐ Actual repository and Claude Code version identified.

☐ Local Plugin documentation inspected.

☐ All four options compared.

☐ Recommendation, proposed decision wording and limitations provided.

☐ No repository, settings, permissions, Plugin, Skill, Rule or Hook changes made.

☐ No HRD, AUTH or PCR records created.

☐ Task 8.3 and Task 8.4 remain unauthorized.

# **10\. Short glossary**

**Claude Code Plugin —** A package for distributing Claude Code capabilities and related configuration.

**Plugin manifest —** A metadata file describing a Plugin and its components.

**Skill —** A reusable instruction procedure, commonly stored in a SKILL.md file.

**Rule —** Project instructions or constraints that guide how Claude Code should work.

**Distribution —** How a capability is made available to one project, multiple projects or a team.

**Governance authority —** The approved source of decisions, scope and authorization; here, GOV-001 and GOV-002.

**Read-only assessment —** Inspection and analysis without changing repository files, settings or Git state.
**TASK 7**

# **Repository Architecture** **and Repository Maps**

*Beginner-friendly learning guide with a complete Claude Code reconnaissance prompt*

**Phase 3 — Engineering Harness and Controlled Execution**

**INITIAL EXECUTION: READ-ONLY RECONNAISSANCE AND RESPONSE-ONLY PROPOSAL**  
**No repository writes • No scratch files • No dependency installation • No settings changes • No Git operations**

# **1\. Purpose of Task 7**

Task 7 is the seventh activity in the agreed 15-task roadmap: Repository Architecture and Repository Maps. It examines the repository as it actually exists, documents its physical and logical organisation, identifies authoritative artefacts and relationships, and proposes navigational maps for later controlled engineering.

This first activity is strictly read-only. Claude Code returns findings and recommendations in its response only. It must not create, edit, move, rename or delete repository files.

# **2\. Where Task 7 fits**

Task 7 belongs to Phase 3 — Engineering Harness and Controlled Execution. It follows Task 6 — Structured Specifications and UISpec Contract, and precedes Task 8 — Engineering Harness: Rules, Skills, Hooks and Plugins, and Task 9 — Agent SDK and Agentic Engineering Loop.

| Task | Name | Relationship |
| :---- | :---- | :---- |
| **6** | Structured Specifications and UISpec Contract | Upstream specification and interaction-contract inputs |
| **7** | Repository Architecture and Repository Maps | Current activity — inspect and propose |
| **8** | Engineering Harness: Rules, Skills, Hooks and Plugins | Later activity; not started or authorized here |
| **9** | Agent SDK and Agentic Engineering Loop | Later activity; not started or authorized here |

# **3\. Learning objectives**

* Distinguish physical repository structure (folders/files) from logical architecture (domains, capabilities, specifications and components).  
* Read the repository before proposing a target structure; preserve existing conventions unless evidence supports a change.  
* Understand how project instructions, specifications, schemas, validation assets, tests, governance records and source code relate.  
* Create repository maps that help humans and agents locate authoritative information without duplicating it.  
* Identify unresolved decisions and risks without inventing answers or promoting proposals into approved baselines.  
* Separate read-only assessment from later, separately authorized implementation.

# **4\. What Task 7 should examine**

## **4.1 Repository identity and boundaries**

* Repository root, project identity, current branch and working-tree state if visible through read-only inspection.  
* Project instructions such as CLAUDE.md and existing contributor/engineering guidance.  
* Top-level folders, purposes, existing conventions, unclear or duplicated locations.

## **4.2 Architecture and documentation organisation**

* Business, operational, enterprise architecture, solution architecture, integration, data-flow and diagram artefacts.  
* Governance registers, decisions, approvals, change records, risks, assumptions and open questions.  
* Whether artefacts identify authoritative sources, versions, status and relationships.

## **4.3 Structured specifications and UISpec**

* Locations of the eight upstream specification types, if present.  
* UISpec location, preserving its integrated role and one-way references to upstream specifications.  
* Whether candidate locations conflict with existing conventions or artefacts.

## **4.4 Schemas, validators and tests**

* Existing schemas, validation scripts, test suites, fixtures, CI configuration and validation reports.  
* Distinguish structural, cross-reference, semantic and coverage checks.  
* Assess reproducibility and traceability of validation evidence.

## **4.5 Identifier and versioning conventions**

* Existing ID prefixes, registries, naming rules, version fields, change logs and baseline conventions.  
* Potential collisions or unregistered prefixes; report without renumbering or changing identifiers.  
* How changes could be reviewed and traced without treating a working baseline as formal approval.

# **5\. Task 6 handover — open decisions**

These items remain open unless an authorized human decision is separately recorded. Task 7 may identify evidence and options but must not decide them by inference.

| Identifier | Open question | Task 7 treatment |
| :---- | :---- | :---- |
| **D-T6-02** | Identifier-prefix registration | Inspect conventions; report options/collision risks. Do not register or rename. |
| **D-T6-03** | Specification catalogue location | Inspect current locations; recommend options. Do not create or move catalogue. |
| **D-T6-05** | Schema and validator placement | Inspect existing assets; recommend placement. Do not create or move schemas/validators. |
| **D-T6-07** | Schemas for eight upstream specification types | Preserve as open; do not fabricate missing schemas. |
| **D-T6-08** | Adoption of Task 6 v0.2 corrections | Preserve as open; do not treat v0.2 as approved. |

Preserve the Task 6 architecture: eight upstream types — RULE, DECISION, WORKFLOW, COMPONENT, INTEGRATION, INFORMATION, AI\_CAPABILITY and KPI — plus one integrated UISPEC. Architectural derivation: upstream specifications → UISpec composition/traceability → separately governed UI implementation. Reference declaration: UISpec references upstream specifications; upstream specifications must not reference UISpec.

# **6\. Repository maps — what they are**

A repository map is a navigational explanation of where important things live, what they mean, how they relate and which source is authoritative. It is not merely a directory listing and must not invent architecture.

* Physical repository map: actual directories and important files with purpose statements.  
* Architecture map: business/solution areas and documented relationships; distinguish modelled capabilities from verified deployed systems.  
* Specification map: specification families, catalogue locations, UISpec composition and traceability.  
* Validation map: schemas, validators, tests, fixtures, pipelines and reports; distinguish implemented from proposed checks.  
* Governance map: source-of-truth registers, decisions, approvals, change records and unresolved items.

# **7\. Recommended reconnaissance workflow**

1. Confirm repository root and project identity. Stop if the active directory is the wrong project or cannot be established.  
2. Read project instructions and identify restrictions and conventions.  
3. Inventory top-level structure and relevant files. Do not dump secrets, credentials, personal data or irrelevant binary contents.  
4. Trace actual locations of architecture, specification, UISpec, schema, validator, test and governance artefacts.  
5. Compare observed structure with Task 6 handover requirements and roadmap; record exact paths and evidence.  
6. Prepare response-only maps and a gap/decision register. Distinguish observed facts, report claims, assumptions, gaps and proposals.  
7. Recommend target organisation only as a proposal, with alternatives, trade-offs and migration implications.  
8. Stop and report the boundary: no files changed, dependencies installed, settings changed or Git operations performed.

# **8\. Expected outputs**

* Executive summary of observed repository state.  
* Repository inventory: important directories/files, purpose, evidence and authority/status caveats.  
* Physical repository map in a text tree or Mermaid diagram, based only on observed paths.  
* Logical architecture/documentation map, distinguishing modelled from verified elements.  
* Specification and UISpec location/traceability map.  
* Schema, validator and test map, including missing or unverified capabilities.  
* Identifier/versioning convention assessment.  
* Decision and gap register for D-T6-02, D-T6-03, D-T6-05, D-T6-07 and D-T6-08.  
* Proposed target structure clearly labelled P, with rationale and alternatives.  
* Read-only execution and repository-state statement.

# **9\. Evidence and governance rules**

* C \= Confirmed; W \= Working baseline; A \= Assumption; G \= Information gap; D \= Decision requiring approval; P \= local proposed interpretation.  
* Keep evidence status, specification lifecycle status and approval status separate.  
* Do not silently promote P/A/G/D to C/W.  
* A file existing does not prove its contents are current, approved or authoritative.  
* A directory name does not prove deployed architecture, ownership or runtime behaviour.  
* A schema file does not prove complete semantic validation; a passing sample does not prove whole-catalogue correctness.  
* Do not infer authorization, approval, repository state or Git state from prior reports; verify only through permitted read-only evidence.  
* Preserve identifiers and source wording. Do not silently rename, renumber, merge or delete.

# **10\. Explicit execution boundary**

| Permitted in this first pass | Not permitted in this first pass |
| :---- | :---- |
| **Read existing files and directory listings.** | Create/edit/delete/move/rename repository files or directories. |
| **Read-only search and inspection of Git status/log/diff if allowed by project policy.** | Create scratch files, maps, reports or temporary artefacts in the repository. |
| **Produce analysis, diagrams and recommendations in the response only.** | Install dependencies, run setup scripts or change environment/settings. |
| **Identify blockers and request human decisions.** | Stage, commit, push, branch, merge, rebase, deploy or run mutating commands. |
|  | Implement D-T6 decisions or begin Task 8/9. |

# **11\. Human review and next gate**

The reconnaissance report is an input to human review, not an approval. The reviewer should confirm repository identity, factual accuracy, map usefulness, recommended locations, unresolved decisions and proposed scope. A separate authorization must define exact files permitted for creation/modification and any permitted commands, dependencies or Git operations. Task 7 implementation must not begin merely because reconnaissance is complete.

# **12\. Complete Claude Code prompt — read-only reconnaissance**

Copy the following prompt into Claude Code only after opening the intended project repository. It authorizes one bounded, read-only reconnaissance and response-only proposal.

\# TASK 7 — REPOSITORY ARCHITECTURE AND REPOSITORY MAPS  
\#\# READ-ONLY RECONNAISSANCE AND RESPONSE-ONLY PROPOSAL

\#\#\# PURPOSE  
Inspect the repository as it actually exists and return an evidence-based assessment and proposed repository maps in your response only. Task 7 is “Repository Architecture and Repository Maps” in Phase 3 of the agreed 15-task roadmap. This is NOT the older, unrelated “Task 7 — Rules” activity. Do not implement Rules, Skills, Hooks, Plugins, Agent SDK features or application functionality.

\#\#\# STRICT AUTHORIZATION BOUNDARY  
This prompt authorizes READ-ONLY inspection and RESPONSE-ONLY analysis.

You may:  
\- Inspect directory listings and read existing relevant text/documentation/configuration files.  
\- Search the repository for artefacts, identifiers and conventions.  
\- Inspect Git status, recent history and diffs only through read-only commands, if permitted by existing project instructions.  
\- Return text trees, Mermaid diagrams, tables, findings and recommendations in your response.

You must not:  
\- Create, edit, overwrite, delete, move or rename any repository file or directory.  
\- Create scratch files, reports, diagrams, maps, scripts or temporary artefacts anywhere in the repository.  
\- Write generated output to disk, including temporary output files.  
\- Install, update or remove dependencies; run package installation or setup commands.  
\- Change environment variables, permissions, settings, configuration or tool modes.  
\- Run commands that may mutate data, regenerate artefacts, trigger external services or cause side effects.  
\- Stage, commit, push, pull, branch, merge, rebase, reset, stash or otherwise change Git state.  
\- Deploy, publish or connect to external services.  
\- Begin Task 8 or Task 9\.  
\- Treat this prompt as authorization to implement any proposed structure.  
If a command's side effects are uncertain, do not run it. Explain the limitation.

\#\#\# PROJECT AND ROADMAP GUARDRAILS  
Preserve the project identity and five-phase, 15-task roadmap. Task 7 is “Repository Architecture and Repository Maps”. The sequence is Task 6 — Structured Specifications and UISpec Contract; Task 7 — Repository Architecture and Repository Maps; Task 8 — Engineering Harness: Rules, Skills, Hooks and Plugins; Task 9 — Agent SDK and Agentic Engineering Loop. Do not rename, reorder, merge or expand the roadmap.

\#\#\# TASK 6 ARCHITECTURE TO PRESERVE  
Eight upstream specification types:  
1\. RULE  
2\. DECISION  
3\. WORKFLOW  
4\. COMPONENT  
5\. INTEGRATION  
6\. INFORMATION  
7\. AI\_CAPABILITY  
8\. KPI

There is one integrated specification: UISPEC.  
Preserve both directions:  
\- Architectural derivation: eight upstream specifications → UISpec composition and traceability → separately governed UI implementation.  
\- Reference declaration: UISpec declares references to upstream specifications; upstream specifications must not reference UISpec.  
UISPEC is not a ninth peer upstream type. Not every upstream item must create a visible UI element; dispositions may include not applicable, unresolved, not yet designed or proposed, with evidence and rationale.  
Do not invent schemas for missing upstream types. Do not treat Task 6 v0.2 as formally approved.

\#\#\# TASK 6 OPEN ITEMS  
Preserve as open unless an authoritative, separately recorded human decision is found:  
\- D-T6-02 — identifier-prefix registration.  
\- D-T6-03 — specification catalogue location.  
\- D-T6-05 — schema and validator placement.  
\- D-T6-07 — upstream payload schemas for the eight upstream types.  
\- D-T6-08 — adoption of Task 6 v0.2 corrections.  
Inspect and report evidence. Recommend options if useful, but do not decide, implement, close or reclassify these items. Preserve other Task 6 open items if present in authoritative accessible artefacts.

\#\#\# RECONNAISSANCE SEQUENCE  
A. Establish repository identity and root.  
\- Confirm working directory and repository root using read-only inspection.  
\- If this is not clearly the intended project, stop and report ambiguity.  
\- Identify and read project-level instructions such as CLAUDE.md before proceeding; obey stricter instructions.

B. Inventory the repository.  
\- Inspect top-level tree and relevant subdirectories.  
\- Identify documentation, business/architecture, operational, regulatory, governance, specification, UISpec, schema, validation, test, source and CI/configuration areas where present.  
\- Do not assume directories exist.  
\- Avoid exposing secrets, credentials, personal data or irrelevant binary contents.

C. Trace artefacts and conventions.  
\- Locate project instructions, architecture documents, specification catalogues, UISpec examples, schemas, validators, tests, governance registers, decision records, ID registries and versioning conventions.  
\- Record exact relative paths.  
\- Distinguish existence from authority, currentness, approval and completeness.  
\- If an artefact cannot be located, say “not located in inspected scope”; do not claim it does not exist anywhere.

D. Prepare response-only maps:  
1\. Physical repository structure.  
2\. Architecture and documentation relationships.  
3\. Specification catalogue and UISpec traceability.  
4\. Schema, validator, test and quality-gate assets.  
5\. Governance, decisions, approvals and change-control records.  
Only draw relationships supported by inspected evidence. Use unknown/not located/unverified/proposed where appropriate.

E. Assess identifier and versioning conventions.  
\- Report observed prefixes and registries exactly.  
\- Identify apparent collisions or missing registration evidence.  
\- Do not invent, register, rename or renumber identifiers.  
\- Distinguish evidence status (C/W/A/G/D/P) from lifecycle status and approval status.

F. Prepare options, not changes.  
For D-T6-02, D-T6-03 and D-T6-05, provide feasible options, advantages, disadvantages, dependencies and evidence needed for human decision.  
Keep D-T6-07 and D-T6-08 open.  
A candidate target structure may be included only as P — local proposed interpretation — not an approved baseline.

\#\#\# EVIDENCE AND REPORTING RULES  
C \= Confirmed; W \= Working baseline; A \= Assumption; G \= Information gap; D \= Decision requiring approval; P \= local proposed interpretation.  
Keep evidence status, specification lifecycle status and approval status separate.  
For every material finding provide a temporary response-only finding ID, statement, exact path/evidence, classification/status, limitation and Task 7 implication.  
Do not promote P/A/G/D to C/W. Do not infer approval from file presence or commit history alone. Treat prior report claims as unverified unless you inspect relevant authoritative evidence. Do not infer deployed systems, runtime behaviour, ownership, security controls or production readiness from folder names or conceptual diagrams. Do not invent facts, roles, interfaces, schemas, identifiers, controls or quality gates. Do not silently rewrite source artefacts.

\#\#\# REQUIRED RESPONSE STRUCTURE  
1\. Executive summary.  
2\. Repository identity and inspection scope.  
3\. Existing repository tree (observed paths only).  
4\. Key artefact inventory with exact paths and authority/status caveats.  
5\. Physical repository map.  
6\. Architecture/documentation map.  
7\. Specification and UISpec map, preserving the one-way reference rule.  
8\. Schema, validator, test and quality-gate map.  
9\. Governance, approval, decision and change-control map.  
10\. Identifier and versioning assessment.  
11\. Task 6 handover register: D-T6-02, D-T6-03, D-T6-05, D-T6-07 and D-T6-08.  
12\. Gaps, risks, ambiguities and items not located.  
13\. Proposed target structure and options (all proposals labelled P).  
14\. Human review questions and recommended next gate.  
15\. Execution-boundary statement.

Use Mermaid only when grounded in observed evidence. Label proposed structures and relationships clearly. If a diagram would imply unsupported facts, use a table.

\#\#\# FINAL EXECUTION-BOUNDARY STATEMENT  
State accurately:  
\- Repository paths and artefact types inspected.  
\- Read-only commands/methods used, at a high level.  
\- Whether Git state was inspected and what was visible.  
\- No repository files/directories were created, modified, moved, renamed or deleted.  
\- No scratch files were created.  
\- No dependencies were installed or changed.  
\- No settings or permissions were changed.  
\- No Git write operations were performed.  
\- No implementation, deployment, Task 8 or Task 9 work was performed.  
\- Any limitations preventing complete inspection.  
Do not claim an action was performed if it was not. If the environment cannot confirm the no-change boundary, state that.

\#\#\# STOP CONDITION  
After the consolidated reconnaissance report and proposed maps, STOP. Do not restructure the repository, create files, author schemas, develop validators, register identifiers or perform Git operations. Await human review and separate, specific authorization.

# **13\. Completion criteria for this first pass**

* Repository identity is established, or ambiguity is explicitly reported.  
* Important paths and artefacts are evidenced rather than guessed.  
* Maps distinguish observed facts from proposed organisation.  
* Task 6 architecture and open decisions are preserved.  
* No file, dependency, settings or Git changes are made.  
* The response ends at the human-review gate and does not begin implementation.

**END OF TASK 7 LEARNING GUIDE**
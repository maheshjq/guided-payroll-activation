# Task 07: Repository Architecture and Repository Maps

## Read-only reconnaissance and response-only proposal

### Purpose

Inspect the guided-payroll-activation repository as it actually exists and return an evidence-based assessment and proposed repository maps in your response only.

Task 07 is "Repository Architecture and Repository Maps" in Phase 3, Engineering Harness and Controlled Execution, of the 15-task roadmap. It follows Task 06, Structured Specifications and UISpec Contract (docs/specifications/SPEC-001-structured-specifications-and-uispec-contract.md), and precedes Task 08, Engineering Harness: Rules, Skills, Hooks and Plugins, and Task 09, Agent SDK and Agentic Engineering Loop.

This is not an implementation task. It produces findings, maps and options for human review.

### Strict authorisation boundary

This prompt authorises read-only inspection and response-only analysis.

You may:

- Inspect directory listings and read existing text, documentation and configuration files.
- Search the repository for artifacts, identifiers and conventions.
- Inspect Git status, recent history and diffs through read-only commands only.
- Return text trees, Mermaid diagrams, tables, findings and recommendations in your response.

You must not:

- Create, edit, overwrite, delete, move or rename any repository file or directory.
- Create scratch files, reports, diagrams, maps, scripts or temporary artifacts anywhere, inside or outside the repository.
- Write generated output to disk, including temporary output files.
- Install, update or remove dependencies, or run package installation or setup commands, including npx.
- Change environment variables, permissions, settings, configuration or tool modes.
- Run commands that may mutate data, regenerate artifacts, trigger external services or cause side effects.
- Stage, commit, push, pull, fetch, branch, merge, rebase, reset, stash or otherwise change Git state.
- Deploy, publish or connect to external services.
- Begin Task 08 or Task 09.
- Treat this prompt as authorisation to implement any proposed structure.

If a command's side effects are uncertain, do not run it, and explain the limitation.

CLAUDE.md tells contributors to work on the assigned branch and push to it. That instruction does not apply to this read-only task: this prompt is stricter. Report the difference rather than following the push instruction.

### Project and roadmap guardrails

Preserve the project identity: Guided Payroll Activation, product discovery documentation for bulk guided activation of employee profiles in a payroll management system. CLAUDE.md describes the repository as documents and diagrams only, with no application code, build or tests. Verify this rather than assume it.

Preserve the 15-task roadmap and its sequence: Task 06, Structured Specifications and UISpec Contract; Task 07, Repository Architecture and Repository Maps; Task 08, Engineering Harness: Rules, Skills, Hooks and Plugins; Task 09, Agent SDK and Agentic Engineering Loop. Task 04.7, Architecture Review, was skipped by decision, and Task 03 Part 2 has not been run; report their absence as gaps, not as defects to fix.

### Task 06 architecture to preserve

Eight upstream specification types:

1. RULE
2. DECISION
3. WORKFLOW
4. COMPONENT
5. INTEGRATION
6. INFORMATION
7. AI_CAPABILITY
8. KPI

There is one integrated specification: UISPEC.

Preserve both directions:

- Architectural derivation: the eight upstream specifications lead to UISpec composition and traceability, which leads to a separately governed UI implementation.
- Reference declaration: UISpec declares references to upstream specifications (the contributing_specifications property and the composition matrix in SPEC-001 section 10.3.1); upstream specifications must not reference UISpec. Where SPEC-001 lists screens against an upstream specification, report whether that is a back-reference or only a derived index.

UISPEC is not a ninth peer upstream type. Not every upstream item must create a visible UI element; a screen may state "n/a" with a reason (SPEC-001 rule V-09).

Do not invent schemas for the eight upstream types. Do not treat SPEC-001 version 0.2 as approved: it is DRAFT and NOT_APPROVED.

### Task 06 open items

Preserve these as open unless you find an authoritative, separately recorded human decision:

1. Identifier-prefix registration. The repository uses many prefixes, some repository-wide (BIZ, ARC, OPS, CAP, PRC, EXC, DEC and others) and many local to one document (for example AR, XC-P, LBB, DF, T5 and the SP- and UI- references in SPEC-001). There is no single prefix registry. Inspect the conventions in docs/business/README.md, ARC-006 section 13, the local-reference tables in SOL-001 to SOL-007 and SPEC-001 section 6. Report options and collision risks. Do not register or rename anything.
2. Specification catalogue location. SPEC-001 holds the 124 specifications as Markdown tables in docs/specifications. Conversion to YAML files waits on SP-D-01. Report options. Do not create or move a catalogue.
3. Schema and validator placement. SPEC-001 section 11.1 proposes a UISpec JSON Schema inside a Markdown file. SPEC-001 section 13 notes that the Task 06 prompt names docs/validation, while validation records sit in the root validation folder. The Task 01 to Task 03 completion records state that their validator and generator scripts were kept outside the repository. Report the reproducibility implications and placement options. Do not create or move schemas or validators.
4. Schemas for the eight upstream types. Only the UISpec schema is proposed. Keep this open; do not fabricate missing schemas.
5. Adoption of SPEC-001 version 0.2 and its local decisions SP-D-01 (YAML and the envelope), SP-D-02 (accessibility and responsive requirements) and SP-D-03 (the 15-screen boundary). Keep these open.

Also preserve as open, if you find them in accessible artifacts: the SPEC-001 open-items register in section 13, the three UISpec schema review points recorded in docs/specifications/uispec-contract-overview.html (unknown type names accepted, a missing AI block accepted, scope and change_history not enforced), and the proposed changes PCR, EPC, SPC, IPC, DPC and DGC that have not been applied.

Inspect and report evidence for each. Recommend options if useful, but do not decide, implement, close or reclassify any item.

### Reconnaissance sequence

A. Establish repository identity and root.

- Confirm the working directory and repository root with read-only inspection.
- If this is not clearly the guided-payroll-activation repository, stop and report the ambiguity.
- Read CLAUDE.md and README.md before proceeding, and obey the stricter instruction where they and this prompt differ.

B. Inventory the repository.

- Inspect the top-level tree and the relevant subdirectories.
- Identify the documentation, business, architecture, operational, solution, specification, UISpec, prompt, learning, diagram, validation, schema, test, source and CI or configuration areas where present. Do not assume any directory exists.
- Note root-level baseline documents (such as the problem statement, blueprint, backlog and epic files) and any generated or binary assets (such as SVG, image or HTML files), without dumping binary content.
- Avoid exposing secrets, credentials or personal data.

C. Trace artifacts and conventions.

- Locate project instructions, architecture documents, specification catalogues, UISpec examples, schemas, validators, tests, governance registers, decision records, identifier conventions and version fields.
- Record exact relative paths.
- Distinguish existence from authority, currentness, approval and completeness. Check each artifact's own document-control block for version, status and approval record.
- If an artifact cannot be located, say "not located in inspected scope"; do not claim it does not exist anywhere.

D. Prepare response-only maps:

1. Physical repository structure.
2. Architecture and documentation relationships, from the problem statement through BIZ, ARC, OPS and SOL to SPEC-001.
3. Specification catalogue and UISpec traceability.
4. Schema, validator, test and quality-gate assets.
5. Governance, decisions, approvals and change-control records, including the review decisions recorded in documents (for example the Task 04.5 review in SOL-005 and BIZ-005).

Only draw relationships supported by inspected evidence. Use "unknown", "not located", "unverified" or "proposed" where appropriate.

E. Assess identifier and versioning conventions.

- Report observed prefixes and registries exactly.
- Identify apparent collisions or missing registration evidence, for example the same prefix used with different meanings in different documents.
- Do not invent, register, rename or renumber identifiers.
- Distinguish evidence status (C, W, A, G, D, P) from lifecycle status and approval status, which SPEC-001 keeps separate.

F. Prepare options, not changes.

- For open items 1 to 3, provide feasible options, advantages, disadvantages, dependencies and the evidence needed for a human decision.
- Keep open items 4 and 5 open.
- A candidate target structure may be included only as P, a local proposed interpretation, not an approved baseline.

### Evidence and reporting rules

C = Confirmed; W = Working baseline; A = Assumption; G = Information gap; D = Decision requiring approval; P = local proposed interpretation.

Keep evidence status, specification lifecycle status and approval status separate.

For every material finding provide a response-only finding ID, the statement, the exact path and evidence, its classification and status, any limitation, and its Task 07 implication.

Do not promote P, A, G or D to C or W. Do not infer approval from file presence, document status or commit history alone; a commit message may not describe its change accurately. Treat earlier report claims, including the project recap, as unverified unless you inspect the authoritative artifact. Do not infer deployed systems, runtime behaviour or ownership from directory names. A schema in a document does not prove semantic validation, and a passing sample does not prove the whole catalogue is correct.

### Required response structure

1. Executive summary.
2. Repository identity and inspection scope.
3. Existing repository tree (observed paths only).
4. Key artifact inventory with exact paths and authority and status caveats.
5. Physical repository map.
6. Architecture and documentation map.
7. Specification and UISpec map, preserving the one-way reference rule.
8. Schema, validator, test and quality-gate map.
9. Governance, approval, decision and change-control map.
10. Identifier and versioning assessment.
11. Task 06 handover register: open items 1 to 5.
12. Gaps, risks, ambiguities and items not located.
13. Proposed target structure and options (all proposals labelled P).
14. Human review questions and recommended next gate.
15. Execution-boundary statement.

Use Mermaid only when grounded in observed evidence. Label proposed structures and relationships clearly. If a diagram would imply unsupported facts, use a table.

Follow the repository writing style: professional, concise, active voice, no emojis, plain prose with simple headings, no bold or italics. Open with a summary of one or two sentences, and order recommendations by priority, highest first.

### Final execution-boundary statement

State accurately:

- The repository paths and artifact types inspected.
- The read-only commands and methods used, at a high level.
- Whether Git state was inspected and what was visible.
- That no repository files or directories were created, modified, moved, renamed or deleted.
- That no scratch files were created.
- That no dependencies were installed or changed.
- That no settings or permissions were changed.
- That no Git write operations were performed.
- That no implementation, deployment, Task 08 or Task 09 work was performed.
- Any limitations that prevented complete inspection.

Do not claim an action was performed if it was not. If the environment cannot confirm the no-change boundary, say so.

### Stop condition

After the consolidated reconnaissance report and proposed maps, STOP. Do not restructure the repository, create files, author schemas, develop validators, register identifiers or perform Git operations. Await human review and a separate, specific authorisation for any next step.

# Task 02 — Validation Report

| Field | Value |
|---|---|
| Task | Task 02 — Business Architecture and Capability Modelling |
| Date | 2026-10-31 |
| Performed by | Claude Code (automated checks plus self-review). **No human review has been performed.** |
| Task 02 automated result | **137 / 137 checks PASS** on the final run, which includes this report. §6 holds the verbatim output of the 135-check run made just before this report was added. |
| Task 01 regression | **87 / 87 checks PASS**. The Task 01 validator now scans only Task 01 files. |
| Content status | All Task 02 artifacts are DRAFT. Passing checks does not make content VALIDATED or APPROVED. |

---

## 1. Tooling and limitations

| Tool | Available | Use |
|---|---|---|
| Python 3.13.2 + PyYAML 6.0.2 | Yes | YAML parsing and all structural, traceability and consistency checks (`validate_task02.py`) |
| Build script (`build_task02.py`) | Yes | Generates ARC-006, ARC-001 and three diagrams from the YAML, so the views cannot drift from the sources |
| Mermaid CLI / official parser | **No** | Diagrams are checked for structure only and are **not confirmed to render**. Installing a renderer needs approval. |
| Markdown linter | **No** | Replaced by scripted section, placeholder and fence checks |

Both scripts are in the session scratchpad, outside the project, so no code entered the project.

**Validator self-test.** The validator was run against a temporary scratch copy with **seven seeded defects**:

1. AI placed in account activation;
2. a technology term in a capability definition;
3. a KPI outside the capability's objectives;
4. a decision right with an AI role of "DECIDES";
5. a missing AI-oversight relationship;
6. a provisional decision labelled CONFIRMED_DECISION; and
7. a modified Task 01 artifact.

All seven were detected (12 FAILs including knock-on effects). The scratch copy was deleted. The real project was not modified.

## 2. Results by area

| Area | Result | Notes |
|---|---|---|
| YAML syntax (8 Task 02 files) | PASS | `yaml.safe_load` on ARC-002 – ARC-005, ARC-007, ARC-008, GOV-001 and GOV-002 |
| ID registry | PASS | No duplicates across Task 01 and Task 02 combined. Task 02 sequences are contiguous. Every ID referenced in a Task 02 file is defined. |
| Capability hierarchy | PASS | 10 L1 and 40 L2 capabilities. Every L2 has a valid parent and its ID prefix matches. Every L1 has at least 2 children. Names are unique. All required attributes and enumerations are valid. |
| Origin and scope | PASS | Refined capabilities cite Task 01 CAPs and are in the baseline scope. The 5 new capabilities are PENDING_SCOPE_CONFIRMATION, have a rationale, cite DEC-102, and exactly match PCR-002. |
| Task 01 traceability | PASS | Coverage of 8/8 objectives, 8/8 problems, 25/25 KPIs, 9/9 AI opportunities, 13/13 CAPs, 13/13 journey stages and 10/10 AI boundaries. |
| Traceability consistency | PASS | Each capability's objectives are drawn from its Task 01 CAPs and AI opportunities. Its problems and KPIs are those that BIZ-004 attaches to its objectives. |
| Binding AI constraints | PASS | Every AI opportunity sits in a capability descended from its Task 01 CAP. No AI in BC-07.x. Every AI-bearing capability cites a boundary and is GOVERNED_BY BC-10.03. Human-accountable capabilities hosting AI cite AIB-001 or AIB-003. |
| Value stream | PASS | Stages partition JS-01 – JS-13 exactly. Enabling capabilities, AI opportunities and human control points match ARC-002 and ARC-004 exactly. One conditional stage. |
| Ownership and decision rights | PASS | Every L1 and L2 capability has exactly one accountable owner, and all owners are defined stakeholders. Every HUMAN_ACCOUNTABLE capability has a decision right. AI roles are only NONE or ADVISORY. Activation is NONE. AI contributions to decisions come from linked capabilities. |
| Relationships | PASS | 81 relationships. Endpoints and types are valid, with no self-loops or duplicates. Information flows come from the master capability or a prior recipient. Every capability and external capability participates. Every human-accountable capability reports to BC-10.02. |
| Layer separation | PASS | Every capability is realised by at least 1 process and supported by at least 1 solution candidate. Solution AI is consistent. Technical components are empty. The technology-term scan of business-layer text found 0 hits. |
| Mermaid structure (4 diagrams) | PASS (structural only) | Header, subgraph balance, bracket and quote balance, edge endpoints and styling checked. Each diagram is embedded verbatim in ARC-001. |
| Markdown | PASS | Required sections present; no placeholders or unreplaced build markers; fences balanced. |
| Regulatory claims | PASS | Deny-list scan (regulation and regulator names, legal-obligation phrases) found 0 hits. |
| Provisional assumptions | PASS | No Task 02 line labels ASM-001, ASM-002, ASM-010, DEC-001 – DEC-004 or OQ-003 as confirmed or approved. BIZ-005 decisions are still OPEN and ASM-001 is still PENDING_EXTERNAL_CONFIRMATION. |
| Task 01 integrity | PASS | SHA-256 of every Task 01 file matches the pre-Task-02 snapshot. README matches the PCR-004 after-hash, and its before-hash matches the snapshot. Only PCR-004 is APPLIED. All Task 01 statuses are still DRAFT. |
| Open-item visibility | PASS | All Task 02 items, inherited Task 01 items and PCRs are listed in the completion record. |

## 3. Defects found and corrected during this run

| # | Defect | Correction |
|---|---|---|
| 1 | GOV-002 cited not-yet-existing IDs (proposed SCP-IN numbers) as if they were defined. | Reworded as "to be assigned on acceptance". |
| 2 | Routing capabilities BC-09.01 and BC-05.02 were not governed by rule management, although BC-10.01 covers routing rules. | Added REL-080 and REL-081. Governance counts in ARC-001 and ARC-005 are now computed and verified. |
| 3 | The Task 01 validator scanned all diagrams and validation files, so it would flag Task 02 IDs as undefined. | Scoped it to Task 01 files only. It still passes 87/87. |
| 4 | Build-script marker detection collided with Mermaid's hexagon `{{…}}` syntax. | Marker regex restricted to the build's own marker names. |

## 4. Checks not performed

| Check | Reason |
|---|---|
| Mermaid rendering | No renderer installed. With approval, run `npx -p @mermaid-js/mermaid-cli mmdc -i <file>.mmd -o <file>.svg` |
| Alignment with the bank's enterprise capability model | None provided (OQ-101) |
| Current-state capability maturity | Needs bank input (OQ-102) |
| Human review of ownership and decision rights | Outside the agent's authority (DEC-101) |

## 5. Self-review observations

1. **Accountability concentration.** STK-002 is accountable for 25 of 40 L2 capabilities.
2. **Unowned governing capabilities.** The governing capabilities BC-10.01 (governs 8) and BC-10.03 (governs 11) depend on unresolved ownership decisions (DEC-103, DEC-104).
3. **Generated diagram layout.** The capability map has 40 nodes across 10 groups. Its layout has not been checked visually because no renderer is available.

## 6. Validator output (verbatim, 135-check run)

```text
[PASS] YAML parse ARC-002-business-capability-map.yaml
[PASS] YAML parse ARC-003-customer-onboarding-value-stream.yaml
[PASS] YAML parse ARC-004-capability-ownership-and-accountability.yaml
[PASS] YAML parse ARC-005-capability-relationships-and-dependencies.yaml
[PASS] YAML parse ARC-007-architecture-layer-separation.yaml
[PASS] YAML parse ARC-008-task-02-assumptions-decisions-and-risks.yaml
[PASS] YAML parse GOV-001-decision-and-baseline-log.yaml
[PASS] YAML parse GOV-002-proposed-change-register.yaml
[PASS] Task 02 YAML file count = 8
[PASS] document.status allowed (ARC-002)
[PASS] document.status allowed (ARC-003)
[PASS] document.status allowed (ARC-004)
[PASS] document.status allowed (ARC-005)
[PASS] document.status allowed (ARC-007)
[PASS] document.status allowed (ARC-008)
[PASS] document.status allowed (GOV-001)
[PASS] document.status allowed (GOV-002)
[PASS] No duplicate ID definitions (Task 01 + Task 02 combined)
[PASS] Task 02 definition counts  (ASM=6, AUTH=1, BAP=8, BC=50, DEC=5, DR=13, HRD=1, INF=22, OQ=3, PCR=6, PRC=19, REL=81, RSK=3, SOL=19, VS=8, XC=9)
[PASS] All IDs referenced in Task 02 files are defined
[PASS] Task 02 ID sequences contiguous
[PASS] Every L2 has an existing L1 parent
[PASS] L2 IDs are prefixed by their parent
[PASS] Every L1 has >= 2 L2 capabilities
[PASS] Capability map size  (L1=10, L2=40, XC=9)
[PASS] Every L2 has all required attributes
[PASS] L2 enumerated values valid
[PASS] L2 capability names unique
[PASS] Origin ⇄ scope status ⇄ PCR-002 consistent
[PASS] PCR-002 targets exactly the new capabilities
[PASS] Capability objectives ⊆ objectives of its Task 01 CAPs and AI opportunities
[PASS] Capability problems ⊆ problems addressed by its objectives (BIZ-004)
[PASS] Capability KPIs ⊆ KPIs of its objectives (BIZ-004)
[PASS] Every Task 01 objective covered by a capability
[PASS] Every Task 01 problem covered by a capability
[PASS] Every Task 01 KPI linked to a capability
[PASS] Every Task 01 AI opportunity realised in a capability
[PASS] Every Task 01 provisional CAP crosswalked
[PASS] Every journey stage covered
[PASS] Every AI boundary cited by a capability
[PASS] Every referenced boundary/AI/JS is a Task 01 ID
[PASS] AI opportunity sits in a capability descended from its Task 01 CAP
[PASS] AI_ASSISTED capabilities carry AI opportunities
[PASS] Every AI-bearing capability cites >= 1 AI boundary
[PASS] No AI in Account Establishment (BC-07.x) — AIB-002
[PASS] Human-accountable capabilities hosting AI cite AIB-001 or AIB-003
[PASS] BIZ-007 rejected AI uses unchanged (3)
[PASS] Value stream stages partition JS-01..JS-13 exactly once
[PASS] VS enabling_capabilities == inverse of ARC-002 value_stream_stages
[PASS] Cross-cutting list matches ARC-002 cross_cutting flags
[PASS] Each capability is either cross-cutting or stage-bound with journey stages
[PASS] Capability journey stages fall within its value stream stages
[PASS] VS ai_opportunities == AI of enabling capabilities
[PASS] VS human_control_points == decision rights of enabling capabilities
[PASS] Exactly one conditional stage (VS-05)
[PASS] Value stream KPIs and stakeholders defined
[PASS] Every L1 has a RACI entry
[PASS] Every L2 has exactly one ownership entry
[PASS] Exactly one accountable per capability (scalar STK)
[PASS] All owners are defined stakeholders
[PASS] No role is both Accountable and Consulted/Informed on the same L1
[PASS] Decision rights use only NONE/ADVISORY AI roles
[PASS] Decision rights reference existing capabilities, stakeholders and boundaries
[PASS] Every HUMAN_ACCOUNTABLE capability has >= 1 decision right
[PASS] Activation decision right has ai_role NONE
[PASS] Boundary-critical decisions (AIB-002/003 non-advisory paths) never ADVISORY beyond policy
[PASS] AI contributions to decisions come from a linked capability
[PASS] Relationship endpoints and types valid (XC only via DEPENDS_ON_EXTERNAL)
[PASS] No self-referencing relationships
[PASS] No duplicate relationships
[PASS] Relationship information concepts defined
[PASS] Every information concept has a defined master capability
[PASS] Every information concept is used in a relationship
[PASS] INFORMATION_FLOW sources are the master or a prior recipient
[PASS] Every L2 capability participates in a relationship
[PASS] Every external capability is depended upon
[PASS] Every AI-bearing capability GOVERNED_BY BC-10.03 (AI oversight)
[PASS] Every HUMAN_ACCOUNTABLE capability records decisions to BC-10.02
[PASS] Every rule-driven or routing capability citing AIB-006 is governed by BC-10.01
[PASS] ARC-001 and ARC-005 governance counts match the relationships
[PASS] Relationship counts  (DEPENDS_ON_EXTERNAL=11, ESCALATES_TO=1, GOVERNED_BY=21, INFORMATION_FLOW=30, SUPPORTS=5, TRIGGERS=13)
[PASS] Process/solution references valid
[PASS] Every capability realised by >= 1 operational process
[PASS] Every capability supported by >= 1 solution candidate
[PASS] Solution candidate AI ⊆ AI of supported capabilities
[PASS] Every AI opportunity has a solution candidate
[PASS] Technical components not defined (deferred)
[PASS] Business-layer names/definitions are technology-neutral
[PASS] Mermaid header business-capability-map
[PASS] Mermaid subgraph/end balance business-capability-map
[PASS] Mermaid bracket/quote balance business-capability-map
[PASS] Mermaid edges reference defined nodes/subgraphs business-capability-map
[PASS] Mermaid every node classed business-capability-map
[PASS] Mermaid embedded verbatim in ARC-001 (business-capability-map)
[PASS] Mermaid size business-capability-map  (nodes=40 subgraphs=10)
[PASS] Mermaid header onboarding-value-stream
[PASS] Mermaid subgraph/end balance onboarding-value-stream
[PASS] Mermaid bracket/quote balance onboarding-value-stream
[PASS] Mermaid edges reference defined nodes/subgraphs onboarding-value-stream
[PASS] Mermaid every node classed onboarding-value-stream
[PASS] Mermaid embedded verbatim in ARC-001 (onboarding-value-stream)
[PASS] Mermaid size onboarding-value-stream  (nodes=11 subgraphs=0)
[PASS] Mermaid header capability-dependency-map
[PASS] Mermaid subgraph/end balance capability-dependency-map
[PASS] Mermaid bracket/quote balance capability-dependency-map
[PASS] Mermaid edges reference defined nodes/subgraphs capability-dependency-map
[PASS] Mermaid every node classed capability-dependency-map
[PASS] Mermaid embedded verbatim in ARC-001 (capability-dependency-map)
[PASS] Mermaid size capability-dependency-map  (nodes=19 subgraphs=2)
[PASS] Mermaid header business-architecture-blueprint
[PASS] Mermaid subgraph/end balance business-architecture-blueprint
[PASS] Mermaid bracket/quote balance business-architecture-blueprint
[PASS] Mermaid edges reference defined nodes/subgraphs business-architecture-blueprint
[PASS] Mermaid every node classed business-architecture-blueprint
[PASS] Mermaid embedded verbatim in ARC-001 (business-architecture-blueprint)
[PASS] Mermaid size business-architecture-blueprint  (nodes=33 subgraphs=6)
[PASS] Markdown required sections ARC-001-business-architecture-blueprint.md
[PASS] Markdown required sections ARC-006-capability-traceability-matrix.md
[PASS] No placeholder or unreplaced markers ARC-001-business-architecture-blueprint.md
[PASS] Code fences balanced ARC-001-business-architecture-blueprint.md
[PASS] No placeholder or unreplaced markers ARC-006-capability-traceability-matrix.md
[PASS] Code fences balanced ARC-006-capability-traceability-matrix.md
[PASS] No placeholder or unreplaced markers README.md
[PASS] Code fences balanced README.md
[PASS] No placeholder or unreplaced markers task-02-completion-record.md
[PASS] Code fences balanced task-02-completion-record.md
[PASS] No named regulations or unqualified legal-requirement claims
[PASS] Provisional items never labelled confirmed/approved in Task 02 files
[PASS] Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[PASS] Task 01 artifacts unchanged since snapshot (README matches PCR-004 after-hash)
[PASS] PCR-004 before-hash equals snapshot README hash
[PASS] Only PCR-004 is APPLIED; all other PCRs PROPOSED
[PASS] Working baseline matches HRD-001 (BIZ-001, BIZ-007, BIZ-008)
[PASS] All Task 01 artifact document statuses still DRAFT
[PASS] All Task 02 items, inherited open items and PCRs listed in completion record

SUMMARY: 135 checks — PASS=135 FAIL=0
```


---

## 7. Addendum (2026-10-31): Mermaid rendering check

This addendum replaces the "not confirmed to render" limitation in §1, §2 and §4, and the layout note in §5 item 3. Those sections are kept unchanged as the record of the original run.

**Authorisation.** The user approved running `npx -p @mermaid-js/mermaid-cli mmdc`. Nothing was installed in the project. npx fetched `@mermaid-js/mermaid-cli` **12.0.0** into the user-level npm cache and ran it from the session scratchpad. Rendered output was written only to the scratchpad. No SVG or PNG files were added to the project.

**Method.** Each `.mmd` file in `docs/diagrams/` was rendered to SVG with `mmdc -i <file>.mmd -o <file>.svg`. Each SVG was then checked for error output: the `Syntax error in` text and `error-text` elements. The `error-icon` string appears in every SVG, but only as part of Mermaid's built-in CSS, so it was not counted. The four Task 02 diagrams were also rendered to PNG and inspected visually.

| Diagram | Task | Source SHA-256 (prefix) | mmdc exit | Error output | Visual check |
|---|---|---|---|---|---|
| business-capability-map.mmd | 02 | 5257ce7e… | 0 | None | Done |
| onboarding-value-stream.mmd | 02 | efbe8e9a… | 0 | None | Done |
| capability-dependency-map.mmd | 02 | fb5badcd… | 0 | None | Done |
| business-architecture-blueprint.mmd | 02 | 33172a8a… | 0 | None | Done |
| current-state-journey.mmd | 01 | a8ffa7b6… | 0 | None | Not performed |
| proposed-future-state-journey.mmd | 01 | dcad02a3… | 0 | None | Not performed |

**Result.** All 6 diagrams render with Mermaid CLI 12.0.0 and produce no errors.

**Layout observations.** These are readability findings only. No diagram content was changed.

1. **business-capability-map.** All 10 domain groups and all 40 capabilities are shown, and the styling for new and pending capabilities is visible. However, the layout engine does not keep the domains in numeric order (for example, BC-02 appears before BC-01), and the capabilities inside each domain are not in order either.
2. **onboarding-value-stream.** It renders correctly, but the diagram is very wide. At normal page width the stage text is small.
3. **capability-dependency-map.** It renders correctly, but the 81 relationships make it dense and its edge labels hard to read. Filtered views (for example, governance relationships only) would help.
4. **business-architecture-blueprint.** It renders and reads clearly.

Any change to the diagrams to fix these points needs approval, because Task 02 is under review.

**Rendered files added to the project (user-approved, 2026-10-31).** The six SVGs listed above were copied into `docs/diagrams/` next to their `.mmd` sources. No existing file was overwritten (the copy used no-clobber). The `.mmd` files remain the source of truth; regenerate the SVGs if a source changes. SHA-256 prefixes: business-architecture-blueprint 483053d5…, business-capability-map 433394cc…, capability-dependency-map ffca2e83…, current-state-journey dac3ea25…, onboarding-value-stream 60d4a708…, proposed-future-state-journey 8958ba00…. After the copy, the Task 02 validator passes 137/137 and the Task 01 validator passes 87/87.

---

## Addendum B — 2026-11-05: reverified results and Task 02 remediation (HRD-005, AUTH-002)

This addendum is appended under GOV-002 PCR-028. Everything above it, including the 2026-10-31 results (135/137 checks), the addendum on rendering and the self-review, is kept unchanged as the historical record.

### B.1 How the validators were run

The scripts are the same unmodified files used on 2026-10-31. They remain outside the repository, in an earlier session's scratchpad (HRD-004 R-2: temporary location, reproducibility limitation). They were inspected before use: they contain no file writes, deletions or subprocess calls, and they read only from the root path they are given. They were run from a separate working directory:

```text
python -B -E -P <scratchpad>/validate_task01.py <repo>
python -B -E -P <scratchpad>/validate_task02.py <repo>
```

`-I` (isolated mode) could not be used because PyYAML is installed in the user site-packages. Python 3.13.2. The SHA-256 of every repository file was compared before and after each read-only run, and no file changed.

### B.2 Pre-remediation result (reverified 2026-11-05, before any HRD-005 edit)

- Task 01 validator: **87 / 87 PASS**.
- Task 02 validator: **133 PASS / 4 FAIL (137 checks)**. This reproduces the four failures reported under HRD-004 R-1.

| # | Failing check | What it tests | Cause, from evidence | Classification |
|---|---|---|---|---|
| 1 | Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION | DEC-001 to DEC-013 must all be OPEN | DEC-001 is DECIDED (HRD-002, applied by PCR-007). ASM-001 is still PENDING_EXTERNAL_CONFIRMATION, and DEC-002 to DEC-013 are still OPEN. | Validator expectation out of date after HRD-002. Not a content defect. |
| 2 | Task 01 artifacts unchanged since snapshot | Task 01 file hashes must equal the 2026-10-31 snapshot (README: the PCR-004 after-hash) | Eight files were changed by accepted PCRs PCR-007 to PCR-016. Each current hash equals the `sha256_after` recorded in GOV-002, so the hash chain from the snapshot is intact. | Historical snapshot mismatch. Not a content defect. |
| 3 | Only PCR-004 is APPLIED; all other PCRs PROPOSED | No PCR other than PCR-004 may be APPLIED | PCR-007 to PCR-016 are APPLIED (HRD-003, HRD-004) and PCR-017 is REJECTED | Validator expectation out of date. Not a content defect. |
| 4 | All Task 02 items, inherited open items and PCRs listed in completion record | Every Task 02 item, inherited item and PCR ID must appear in the completion record | PCR-007 to PCR-017 were created after the record was written | The completion record was out of date (documentation currency), not an architecture defect. Addressed by Addendum B of the completion record. |

### B.3 Post-remediation result

Run after all HRD-005 edits, after the completion record's Addendum B and after this addendum's text were written. After this run, GOV-002 PCR-028 was set to APPLIED and given these files' hashes. That change affects no check that was passing; check 3 fails both before and after it. The confirmation run that followed is reported to the reviewer outside this file, so that the hash recorded for this file stays valid. The verbatim output of the B.3 run itself is in B.6.

- Task 01 validator: **87 checks — PASS=87 WARN=0 FAIL=0**
- Task 02 validator: **137 checks — PASS=133 FAIL=4 (failures: 3 historical, 1 new and expected; see table)**

| Failing check | Classification |
|---|---|
| Checks 1 to 3 in B.2 | Unchanged. Historical expectations; the validator is not modified (HRD-004 R-1). |
| Check 4 in B.2 | **Now passes**, because the completion record's Addendum B lists every PCR from PCR-001 to PCR-029 and the inherited OQ-017. |
| ARC-001 and ARC-005 governance counts match the relationships | **New failure, expected.** PCR-022 added REL-082 (BC-07.02 GOVERNED_BY BC-10.01), so ARC-005 now states that BC-10.01 governs 9 capabilities. Generated ARC-001 still states 8, and AUTH-002 does not authorise regenerating it. This is a stale generated view, not a defect in the authoritative YAML. It is resolved by the separately authorised generator recovery described in the completion record, Addendum B.3. |

**This is not a full validation pass.**

### B.4 Checks the validator does not cover

The validator does not check:
- that decision rights outside HUMAN_ACCOUNTABLE capabilities have an audit path (see PCR-021);
- the OPERATIONAL and GOVERNANCE classification (PCR-020);
- `alternative_end_states` (PCR-024);
- whether generated ARC-001 text agrees with the YAML sources, apart from the governance counts and the embedded diagrams.

Passing checks do not make any content VALIDATED or APPROVED. Diagrams were not regenerated or re-rendered in this remediation.

### B.5 Severity and priority

In the 2026-11-05 review, finding severity and remediation sequencing priority were separate scales. Findings F-01 and F-02 were assessed MEDIUM. Their PCRs (PCR-018, PCR-019) were given HIGH sequencing priority because Task 03 depends on them. Neither is a governed field in GOV-002 (HRD-005).

### B.6 Verbatim Task 02 validator output (the B.3 run)

```text
[PASS] YAML parse ARC-002-business-capability-map.yaml
[PASS] YAML parse ARC-003-customer-onboarding-value-stream.yaml
[PASS] YAML parse ARC-004-capability-ownership-and-accountability.yaml
[PASS] YAML parse ARC-005-capability-relationships-and-dependencies.yaml
[PASS] YAML parse ARC-007-architecture-layer-separation.yaml
[PASS] YAML parse ARC-008-task-02-assumptions-decisions-and-risks.yaml
[PASS] YAML parse GOV-001-decision-and-baseline-log.yaml
[PASS] YAML parse GOV-002-proposed-change-register.yaml
[PASS] Task 02 YAML file count = 8
[PASS] document.status allowed (ARC-002)
[PASS] document.status allowed (ARC-003)
[PASS] document.status allowed (ARC-004)
[PASS] document.status allowed (ARC-005)
[PASS] document.status allowed (ARC-007)
[PASS] document.status allowed (ARC-008)
[PASS] document.status allowed (GOV-001)
[PASS] document.status allowed (GOV-002)
[PASS] No duplicate ID definitions (Task 01 + Task 02 combined)
[PASS] Task 02 definition counts                                                                  (ASM=6, AUTH=2, BAP=8, BC=50, DEC=5, DR=13, HRD=5, INF=22, OQ=3, PCR=29, PRC=19, REL=82, RSK=3, SOL=19, VS=8, XC=9)
[PASS] All IDs referenced in Task 02 files are defined
[PASS] Task 02 ID sequences contiguous
[PASS] Every L2 has an existing L1 parent
[PASS] L2 IDs are prefixed by their parent
[PASS] Every L1 has >= 2 L2 capabilities
[PASS] Capability map size                                                                        (L1=10, L2=40, XC=9)
[PASS] Every L2 has all required attributes
[PASS] L2 enumerated values valid
[PASS] L2 capability names unique
[PASS] Origin ⇄ scope status ⇄ PCR-002 consistent
[PASS] PCR-002 targets exactly the new capabilities
[PASS] Capability objectives ⊆ objectives of its Task 01 CAPs and AI opportunities
[PASS] Capability problems ⊆ problems addressed by its objectives (BIZ-004)
[PASS] Capability KPIs ⊆ KPIs of its objectives (BIZ-004)
[PASS] Every Task 01 objective covered by a capability
[PASS] Every Task 01 problem covered by a capability
[PASS] Every Task 01 KPI linked to a capability
[PASS] Every Task 01 AI opportunity realised in a capability
[PASS] Every Task 01 provisional CAP crosswalked
[PASS] Every journey stage covered
[PASS] Every AI boundary cited by a capability
[PASS] Every referenced boundary/AI/JS is a Task 01 ID
[PASS] AI opportunity sits in a capability descended from its Task 01 CAP
[PASS] AI_ASSISTED capabilities carry AI opportunities
[PASS] Every AI-bearing capability cites >= 1 AI boundary
[PASS] No AI in Account Establishment (BC-07.x) — AIB-002
[PASS] Human-accountable capabilities hosting AI cite AIB-001 or AIB-003
[PASS] BIZ-007 rejected AI uses unchanged (3)
[PASS] Value stream stages partition JS-01..JS-13 exactly once
[PASS] VS enabling_capabilities == inverse of ARC-002 value_stream_stages
[PASS] Cross-cutting list matches ARC-002 cross_cutting flags
[PASS] Each capability is either cross-cutting or stage-bound with journey stages
[PASS] Capability journey stages fall within its value stream stages
[PASS] VS ai_opportunities == AI of enabling capabilities
[PASS] VS human_control_points == decision rights of enabling capabilities
[PASS] Exactly one conditional stage (VS-05)
[PASS] Value stream KPIs and stakeholders defined
[PASS] Every L1 has a RACI entry
[PASS] Every L2 has exactly one ownership entry
[PASS] Exactly one accountable per capability (scalar STK)
[PASS] All owners are defined stakeholders
[PASS] No role is both Accountable and Consulted/Informed on the same L1
[PASS] Decision rights use only NONE/ADVISORY AI roles
[PASS] Decision rights reference existing capabilities, stakeholders and boundaries
[PASS] Every HUMAN_ACCOUNTABLE capability has >= 1 decision right
[PASS] Activation decision right has ai_role NONE
[PASS] Boundary-critical decisions (AIB-002/003 non-advisory paths) never ADVISORY beyond policy
[PASS] AI contributions to decisions come from a linked capability
[PASS] Relationship endpoints and types valid (XC only via DEPENDS_ON_EXTERNAL)
[PASS] No self-referencing relationships
[PASS] No duplicate relationships
[PASS] Relationship information concepts defined
[PASS] Every information concept has a defined master capability
[PASS] Every information concept is used in a relationship
[PASS] INFORMATION_FLOW sources are the master or a prior recipient
[PASS] Every L2 capability participates in a relationship
[PASS] Every external capability is depended upon
[PASS] Every AI-bearing capability GOVERNED_BY BC-10.03 (AI oversight)
[PASS] Every HUMAN_ACCOUNTABLE capability records decisions to BC-10.02
[PASS] Every rule-driven or routing capability citing AIB-006 is governed by BC-10.01
[FAIL] ARC-001 and ARC-005 governance counts match the relationships                              rules=9 ai=11
[PASS] Relationship counts                                                                        (DEPENDS_ON_EXTERNAL=11, ESCALATES_TO=1, GOVERNED_BY=22, INFORMATION_FLOW=30, SUPPORTS=5, TRIGGERS=13)
[PASS] Process/solution references valid
[PASS] Every capability realised by >= 1 operational process
[PASS] Every capability supported by >= 1 solution candidate
[PASS] Solution candidate AI ⊆ AI of supported capabilities
[PASS] Every AI opportunity has a solution candidate
[PASS] Technical components not defined (deferred)
[PASS] Business-layer names/definitions are technology-neutral
[PASS] Mermaid header business-capability-map
[PASS] Mermaid subgraph/end balance business-capability-map
[PASS] Mermaid bracket/quote balance business-capability-map
[PASS] Mermaid edges reference defined nodes/subgraphs business-capability-map
[PASS] Mermaid every node classed business-capability-map
[PASS] Mermaid embedded verbatim in ARC-001 (business-capability-map)
[PASS] Mermaid size business-capability-map                                                       (nodes=40 subgraphs=10)
[PASS] Mermaid header onboarding-value-stream
[PASS] Mermaid subgraph/end balance onboarding-value-stream
[PASS] Mermaid bracket/quote balance onboarding-value-stream
[PASS] Mermaid edges reference defined nodes/subgraphs onboarding-value-stream
[PASS] Mermaid every node classed onboarding-value-stream
[PASS] Mermaid embedded verbatim in ARC-001 (onboarding-value-stream)
[PASS] Mermaid size onboarding-value-stream                                                       (nodes=11 subgraphs=0)
[PASS] Mermaid header capability-dependency-map
[PASS] Mermaid subgraph/end balance capability-dependency-map
[PASS] Mermaid bracket/quote balance capability-dependency-map
[PASS] Mermaid edges reference defined nodes/subgraphs capability-dependency-map
[PASS] Mermaid every node classed capability-dependency-map
[PASS] Mermaid embedded verbatim in ARC-001 (capability-dependency-map)
[PASS] Mermaid size capability-dependency-map                                                     (nodes=19 subgraphs=2)
[PASS] Mermaid header business-architecture-blueprint
[PASS] Mermaid subgraph/end balance business-architecture-blueprint
[PASS] Mermaid bracket/quote balance business-architecture-blueprint
[PASS] Mermaid edges reference defined nodes/subgraphs business-architecture-blueprint
[PASS] Mermaid every node classed business-architecture-blueprint
[PASS] Mermaid embedded verbatim in ARC-001 (business-architecture-blueprint)
[PASS] Mermaid size business-architecture-blueprint                                               (nodes=33 subgraphs=6)
[PASS] Markdown required sections ARC-001-business-architecture-blueprint.md
[PASS] Markdown required sections ARC-006-capability-traceability-matrix.md
[PASS] No placeholder or unreplaced markers ARC-001-business-architecture-blueprint.md
[PASS] Code fences balanced ARC-001-business-architecture-blueprint.md
[PASS] No placeholder or unreplaced markers ARC-006-capability-traceability-matrix.md
[PASS] Code fences balanced ARC-006-capability-traceability-matrix.md
[PASS] No placeholder or unreplaced markers README.md
[PASS] Code fences balanced README.md
[PASS] No placeholder or unreplaced markers task-02-completion-record.md
[PASS] Code fences balanced task-02-completion-record.md
[PASS] No placeholder or unreplaced markers task-02-validation-report.md
[PASS] Code fences balanced task-02-validation-report.md
[PASS] No named regulations or unqualified legal-requirement claims
[PASS] Provisional items never labelled confirmed/approved in Task 02 files
[FAIL] Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[FAIL] Task 01 artifacts unchanged since snapshot (README matches PCR-004 after-hash)             ['README.md', 'docs/business/BIZ-001-business-context-and-problem-statement.md', 'docs/business/BIZ-002-business-case-and-value-model.md', 'docs/business/BIZ-003-stakeholder-register.yaml', 'docs/business/BIZ-005-assumptions-constraints-and-risks.yaml', 'docs/business/BIZ-008-scope-and-boundaries.yaml', 'validation/task-01-completion-record.md', 'validation/task-01-validation-report.md']
[PASS] PCR-004 before-hash equals snapshot README hash
[FAIL] Only PCR-004 is APPLIED; all other PCRs PROPOSED
[PASS] Working baseline matches HRD-001 (BIZ-001, BIZ-007, BIZ-008)
[PASS] All Task 01 artifact document statuses still DRAFT
[PASS] All Task 02 items, inherited open items and PCRs listed in completion record

SUMMARY: 137 checks — PASS=133 FAIL=4
```

---

## Addendum C — 2026-11-05: validation after PCR-030 (HRD-006, AUTH-003)

This addendum is appended under GOV-002 PCR-030. Everything above it, including Addendum B, is unchanged.

### C.1 Method

The same unmodified validator scripts and method as in Addendum B, section B.1, were used. No validator script, expected value or rule was changed.

### C.2 Results

| Point | Task 01 | Task 02 |
|---|---|---|
| Before PCR-030 (last observed, Addendum B) | 87 / 87 PASS | 133 PASS / 4 FAIL |
| After the PCR-030 source and governance edits, before this addendum and the completion record's Addendum C | 87 / 87 PASS | 132 PASS / 5 FAIL. The extra failure was the completion-record check, missing OQ-104 and PCR-030. |
| After PCR-030 including both addenda (this run) | **87 checks — PASS=87 WARN=0 FAIL=0** | **137 checks — PASS=133 FAIL=4 (3 historical, plus 1 carried over from PCR-022; none new)** |

**This is not a full validation pass.**

### C.3 Remaining failures

| Validator rule | Affected file | Historical or new | Caused by PCR-030? | Next action |
|---|---|---|---|---|
| ARC-001 and ARC-005 governance counts match the relationships | `docs/architecture/ARC-001-business-architecture-blueprint.md` (generated; still states "govern 8 and 11") | Introduced in the Stage 2 remediation (PCR-022, REL-082), not in this stage | No | Tier 1 unmodified regeneration, after separate authorisation |
| Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION | `docs/business/BIZ-005-assumptions-constraints-and-risks.yaml` | Historical (DEC-001 DECIDED under HRD-002) | No | Validator maintenance, deferred under HRD-004 R-1 |
| Task 01 artifacts unchanged since snapshot | README and the Task 01 files changed by PCR-007 to PCR-016 | Historical (snapshot predates the accepted PCRs) | No | Validator maintenance, deferred under HRD-004 R-1 |
| Only PCR-004 is APPLIED; all other PCRs PROPOSED | `docs/governance/GOV-002-proposed-change-register.yaml` | Historical expectation. PCR-030 joins the other APPLIED PCRs, but the check was already failing. | No (the check was already failing) | Validator maintenance, deferred under HRD-004 R-1 |

No new failure was introduced by PCR-030.

### C.4 Not covered by the validator

The validator does not check:
- the VS-05 exit, description or entry wording;
- whether `directed_to` and `blocks_approval` in open questions are populated;
- whether referral wording elsewhere implies a destination.

These were checked by inspection only.

### C.5 Verbatim Task 02 validator output (the C.2 run)

```text
[PASS] YAML parse ARC-002-business-capability-map.yaml
[PASS] YAML parse ARC-003-customer-onboarding-value-stream.yaml
[PASS] YAML parse ARC-004-capability-ownership-and-accountability.yaml
[PASS] YAML parse ARC-005-capability-relationships-and-dependencies.yaml
[PASS] YAML parse ARC-007-architecture-layer-separation.yaml
[PASS] YAML parse ARC-008-task-02-assumptions-decisions-and-risks.yaml
[PASS] YAML parse GOV-001-decision-and-baseline-log.yaml
[PASS] YAML parse GOV-002-proposed-change-register.yaml
[PASS] Task 02 YAML file count = 8
[PASS] document.status allowed (ARC-002)
[PASS] document.status allowed (ARC-003)
[PASS] document.status allowed (ARC-004)
[PASS] document.status allowed (ARC-005)
[PASS] document.status allowed (ARC-007)
[PASS] document.status allowed (ARC-008)
[PASS] document.status allowed (GOV-001)
[PASS] document.status allowed (GOV-002)
[PASS] No duplicate ID definitions (Task 01 + Task 02 combined)
[PASS] Task 02 definition counts                                                                  (ASM=6, AUTH=3, BAP=8, BC=50, DEC=5, DR=13, HRD=6, INF=22, OQ=4, PCR=30, PRC=19, REL=82, RSK=3, SOL=19, VS=8, XC=9)
[PASS] All IDs referenced in Task 02 files are defined
[PASS] Task 02 ID sequences contiguous
[PASS] Every L2 has an existing L1 parent
[PASS] L2 IDs are prefixed by their parent
[PASS] Every L1 has >= 2 L2 capabilities
[PASS] Capability map size                                                                        (L1=10, L2=40, XC=9)
[PASS] Every L2 has all required attributes
[PASS] L2 enumerated values valid
[PASS] L2 capability names unique
[PASS] Origin ⇄ scope status ⇄ PCR-002 consistent
[PASS] PCR-002 targets exactly the new capabilities
[PASS] Capability objectives ⊆ objectives of its Task 01 CAPs and AI opportunities
[PASS] Capability problems ⊆ problems addressed by its objectives (BIZ-004)
[PASS] Capability KPIs ⊆ KPIs of its objectives (BIZ-004)
[PASS] Every Task 01 objective covered by a capability
[PASS] Every Task 01 problem covered by a capability
[PASS] Every Task 01 KPI linked to a capability
[PASS] Every Task 01 AI opportunity realised in a capability
[PASS] Every Task 01 provisional CAP crosswalked
[PASS] Every journey stage covered
[PASS] Every AI boundary cited by a capability
[PASS] Every referenced boundary/AI/JS is a Task 01 ID
[PASS] AI opportunity sits in a capability descended from its Task 01 CAP
[PASS] AI_ASSISTED capabilities carry AI opportunities
[PASS] Every AI-bearing capability cites >= 1 AI boundary
[PASS] No AI in Account Establishment (BC-07.x) — AIB-002
[PASS] Human-accountable capabilities hosting AI cite AIB-001 or AIB-003
[PASS] BIZ-007 rejected AI uses unchanged (3)
[PASS] Value stream stages partition JS-01..JS-13 exactly once
[PASS] VS enabling_capabilities == inverse of ARC-002 value_stream_stages
[PASS] Cross-cutting list matches ARC-002 cross_cutting flags
[PASS] Each capability is either cross-cutting or stage-bound with journey stages
[PASS] Capability journey stages fall within its value stream stages
[PASS] VS ai_opportunities == AI of enabling capabilities
[PASS] VS human_control_points == decision rights of enabling capabilities
[PASS] Exactly one conditional stage (VS-05)
[PASS] Value stream KPIs and stakeholders defined
[PASS] Every L1 has a RACI entry
[PASS] Every L2 has exactly one ownership entry
[PASS] Exactly one accountable per capability (scalar STK)
[PASS] All owners are defined stakeholders
[PASS] No role is both Accountable and Consulted/Informed on the same L1
[PASS] Decision rights use only NONE/ADVISORY AI roles
[PASS] Decision rights reference existing capabilities, stakeholders and boundaries
[PASS] Every HUMAN_ACCOUNTABLE capability has >= 1 decision right
[PASS] Activation decision right has ai_role NONE
[PASS] Boundary-critical decisions (AIB-002/003 non-advisory paths) never ADVISORY beyond policy
[PASS] AI contributions to decisions come from a linked capability
[PASS] Relationship endpoints and types valid (XC only via DEPENDS_ON_EXTERNAL)
[PASS] No self-referencing relationships
[PASS] No duplicate relationships
[PASS] Relationship information concepts defined
[PASS] Every information concept has a defined master capability
[PASS] Every information concept is used in a relationship
[PASS] INFORMATION_FLOW sources are the master or a prior recipient
[PASS] Every L2 capability participates in a relationship
[PASS] Every external capability is depended upon
[PASS] Every AI-bearing capability GOVERNED_BY BC-10.03 (AI oversight)
[PASS] Every HUMAN_ACCOUNTABLE capability records decisions to BC-10.02
[PASS] Every rule-driven or routing capability citing AIB-006 is governed by BC-10.01
[FAIL] ARC-001 and ARC-005 governance counts match the relationships                              rules=9 ai=11
[PASS] Relationship counts                                                                        (DEPENDS_ON_EXTERNAL=11, ESCALATES_TO=1, GOVERNED_BY=22, INFORMATION_FLOW=30, SUPPORTS=5, TRIGGERS=13)
[PASS] Process/solution references valid
[PASS] Every capability realised by >= 1 operational process
[PASS] Every capability supported by >= 1 solution candidate
[PASS] Solution candidate AI ⊆ AI of supported capabilities
[PASS] Every AI opportunity has a solution candidate
[PASS] Technical components not defined (deferred)
[PASS] Business-layer names/definitions are technology-neutral
[PASS] Mermaid header business-capability-map
[PASS] Mermaid subgraph/end balance business-capability-map
[PASS] Mermaid bracket/quote balance business-capability-map
[PASS] Mermaid edges reference defined nodes/subgraphs business-capability-map
[PASS] Mermaid every node classed business-capability-map
[PASS] Mermaid embedded verbatim in ARC-001 (business-capability-map)
[PASS] Mermaid size business-capability-map                                                       (nodes=40 subgraphs=10)
[PASS] Mermaid header onboarding-value-stream
[PASS] Mermaid subgraph/end balance onboarding-value-stream
[PASS] Mermaid bracket/quote balance onboarding-value-stream
[PASS] Mermaid edges reference defined nodes/subgraphs onboarding-value-stream
[PASS] Mermaid every node classed onboarding-value-stream
[PASS] Mermaid embedded verbatim in ARC-001 (onboarding-value-stream)
[PASS] Mermaid size onboarding-value-stream                                                       (nodes=11 subgraphs=0)
[PASS] Mermaid header capability-dependency-map
[PASS] Mermaid subgraph/end balance capability-dependency-map
[PASS] Mermaid bracket/quote balance capability-dependency-map
[PASS] Mermaid edges reference defined nodes/subgraphs capability-dependency-map
[PASS] Mermaid every node classed capability-dependency-map
[PASS] Mermaid embedded verbatim in ARC-001 (capability-dependency-map)
[PASS] Mermaid size capability-dependency-map                                                     (nodes=19 subgraphs=2)
[PASS] Mermaid header business-architecture-blueprint
[PASS] Mermaid subgraph/end balance business-architecture-blueprint
[PASS] Mermaid bracket/quote balance business-architecture-blueprint
[PASS] Mermaid edges reference defined nodes/subgraphs business-architecture-blueprint
[PASS] Mermaid every node classed business-architecture-blueprint
[PASS] Mermaid embedded verbatim in ARC-001 (business-architecture-blueprint)
[PASS] Mermaid size business-architecture-blueprint                                               (nodes=33 subgraphs=6)
[PASS] Markdown required sections ARC-001-business-architecture-blueprint.md
[PASS] Markdown required sections ARC-006-capability-traceability-matrix.md
[PASS] No placeholder or unreplaced markers ARC-001-business-architecture-blueprint.md
[PASS] Code fences balanced ARC-001-business-architecture-blueprint.md
[PASS] No placeholder or unreplaced markers ARC-006-capability-traceability-matrix.md
[PASS] Code fences balanced ARC-006-capability-traceability-matrix.md
[PASS] No placeholder or unreplaced markers README.md
[PASS] Code fences balanced README.md
[PASS] No placeholder or unreplaced markers task-02-completion-record.md
[PASS] Code fences balanced task-02-completion-record.md
[PASS] No placeholder or unreplaced markers task-02-validation-report.md
[PASS] Code fences balanced task-02-validation-report.md
[PASS] No named regulations or unqualified legal-requirement claims
[PASS] Provisional items never labelled confirmed/approved in Task 02 files
[FAIL] Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[FAIL] Task 01 artifacts unchanged since snapshot (README matches PCR-004 after-hash)             ['README.md', 'docs/business/BIZ-001-business-context-and-problem-statement.md', 'docs/business/BIZ-002-business-case-and-value-model.md', 'docs/business/BIZ-003-stakeholder-register.yaml', 'docs/business/BIZ-005-assumptions-constraints-and-risks.yaml', 'docs/business/BIZ-008-scope-and-boundaries.yaml', 'validation/task-01-completion-record.md', 'validation/task-01-validation-report.md']
[PASS] PCR-004 before-hash equals snapshot README hash
[FAIL] Only PCR-004 is APPLIED; all other PCRs PROPOSED
[PASS] Working baseline matches HRD-001 (BIZ-001, BIZ-007, BIZ-008)
[PASS] All Task 01 artifact document statuses still DRAFT
[PASS] All Task 02 items, inherited open items and PCRs listed in completion record

SUMMARY: 137 checks — PASS=133 FAIL=4
```

---

## Addendum D — 2026-11-05: validation after Tier 1 reconciliation (PCR-022)

This addendum is appended under GOV-002 PCR-022. Everything above it is unchanged. The validator scripts, their expected values and the method are the same as in Addendum B, section B.1.

### D.1 Results

| Point | Task 01 | Task 02 |
|---|---|---|
| Before Tier 1 (Addendum C) | 87 / 87 PASS | 133 PASS / 4 FAIL |
| Dry run against the disposable regenerated copy | 87 / 87 PASS | 134 PASS / 3 FAIL |
| After applying the generated files and the SVG, with this addendum (this run) | **87 checks — PASS=87 WARN=0 FAIL=0** | **137 checks — PASS=134 FAIL=3 (3 historical; none new)** |

The check "ARC-001 and ARC-005 governance counts match the relationships" now **passes**. "Mermaid embedded verbatim in ARC-001 (capability-dependency-map)" and the structure checks for that diagram pass.

**This is not a full validation pass.** The three historical failures remain, and the validator was not modified (HRD-004 R-1).

### D.2 Remaining failures

| Validator rule | Affected file | Historical? | Related to Tier 1? |
|---|---|---|---|
| Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION | `docs/business/BIZ-005-assumptions-constraints-and-risks.yaml` | Yes (DEC-001 DECIDED, HRD-002) | No |
| Task 01 artifacts unchanged since snapshot | Task 01 files changed by PCR-007 to PCR-016 | Yes | No |
| Only PCR-004 is APPLIED; all other PCRs PROPOSED | `docs/governance/GOV-002-proposed-change-register.yaml` | Yes. It was already failing; PCR-022 joins the other APPLIED PCRs. | No new effect |

No new failure was introduced.

### D.3 Not covered by the validator

The validator does not compare SVG files with their Mermaid sources. The SVG was checked by inspection (Addendum D of the completion record, section D.3).

### D.4 Verbatim Task 02 validator output (the D.1 run)

```text
[PASS] YAML parse ARC-002-business-capability-map.yaml
[PASS] YAML parse ARC-003-customer-onboarding-value-stream.yaml
[PASS] YAML parse ARC-004-capability-ownership-and-accountability.yaml
[PASS] YAML parse ARC-005-capability-relationships-and-dependencies.yaml
[PASS] YAML parse ARC-007-architecture-layer-separation.yaml
[PASS] YAML parse ARC-008-task-02-assumptions-decisions-and-risks.yaml
[PASS] YAML parse GOV-001-decision-and-baseline-log.yaml
[PASS] YAML parse GOV-002-proposed-change-register.yaml
[PASS] Task 02 YAML file count = 8
[PASS] document.status allowed (ARC-002)
[PASS] document.status allowed (ARC-003)
[PASS] document.status allowed (ARC-004)
[PASS] document.status allowed (ARC-005)
[PASS] document.status allowed (ARC-007)
[PASS] document.status allowed (ARC-008)
[PASS] document.status allowed (GOV-001)
[PASS] document.status allowed (GOV-002)
[PASS] No duplicate ID definitions (Task 01 + Task 02 combined)
[PASS] Task 02 definition counts                                                                  (ASM=6, AUTH=3, BAP=8, BC=50, DEC=5, DR=13, HRD=6, INF=22, OQ=4, PCR=30, PRC=19, REL=82, RSK=3, SOL=19, VS=8, XC=9)
[PASS] All IDs referenced in Task 02 files are defined
[PASS] Task 02 ID sequences contiguous
[PASS] Every L2 has an existing L1 parent
[PASS] L2 IDs are prefixed by their parent
[PASS] Every L1 has >= 2 L2 capabilities
[PASS] Capability map size                                                                        (L1=10, L2=40, XC=9)
[PASS] Every L2 has all required attributes
[PASS] L2 enumerated values valid
[PASS] L2 capability names unique
[PASS] Origin ⇄ scope status ⇄ PCR-002 consistent
[PASS] PCR-002 targets exactly the new capabilities
[PASS] Capability objectives ⊆ objectives of its Task 01 CAPs and AI opportunities
[PASS] Capability problems ⊆ problems addressed by its objectives (BIZ-004)
[PASS] Capability KPIs ⊆ KPIs of its objectives (BIZ-004)
[PASS] Every Task 01 objective covered by a capability
[PASS] Every Task 01 problem covered by a capability
[PASS] Every Task 01 KPI linked to a capability
[PASS] Every Task 01 AI opportunity realised in a capability
[PASS] Every Task 01 provisional CAP crosswalked
[PASS] Every journey stage covered
[PASS] Every AI boundary cited by a capability
[PASS] Every referenced boundary/AI/JS is a Task 01 ID
[PASS] AI opportunity sits in a capability descended from its Task 01 CAP
[PASS] AI_ASSISTED capabilities carry AI opportunities
[PASS] Every AI-bearing capability cites >= 1 AI boundary
[PASS] No AI in Account Establishment (BC-07.x) — AIB-002
[PASS] Human-accountable capabilities hosting AI cite AIB-001 or AIB-003
[PASS] BIZ-007 rejected AI uses unchanged (3)
[PASS] Value stream stages partition JS-01..JS-13 exactly once
[PASS] VS enabling_capabilities == inverse of ARC-002 value_stream_stages
[PASS] Cross-cutting list matches ARC-002 cross_cutting flags
[PASS] Each capability is either cross-cutting or stage-bound with journey stages
[PASS] Capability journey stages fall within its value stream stages
[PASS] VS ai_opportunities == AI of enabling capabilities
[PASS] VS human_control_points == decision rights of enabling capabilities
[PASS] Exactly one conditional stage (VS-05)
[PASS] Value stream KPIs and stakeholders defined
[PASS] Every L1 has a RACI entry
[PASS] Every L2 has exactly one ownership entry
[PASS] Exactly one accountable per capability (scalar STK)
[PASS] All owners are defined stakeholders
[PASS] No role is both Accountable and Consulted/Informed on the same L1
[PASS] Decision rights use only NONE/ADVISORY AI roles
[PASS] Decision rights reference existing capabilities, stakeholders and boundaries
[PASS] Every HUMAN_ACCOUNTABLE capability has >= 1 decision right
[PASS] Activation decision right has ai_role NONE
[PASS] Boundary-critical decisions (AIB-002/003 non-advisory paths) never ADVISORY beyond policy
[PASS] AI contributions to decisions come from a linked capability
[PASS] Relationship endpoints and types valid (XC only via DEPENDS_ON_EXTERNAL)
[PASS] No self-referencing relationships
[PASS] No duplicate relationships
[PASS] Relationship information concepts defined
[PASS] Every information concept has a defined master capability
[PASS] Every information concept is used in a relationship
[PASS] INFORMATION_FLOW sources are the master or a prior recipient
[PASS] Every L2 capability participates in a relationship
[PASS] Every external capability is depended upon
[PASS] Every AI-bearing capability GOVERNED_BY BC-10.03 (AI oversight)
[PASS] Every HUMAN_ACCOUNTABLE capability records decisions to BC-10.02
[PASS] Every rule-driven or routing capability citing AIB-006 is governed by BC-10.01
[PASS] ARC-001 and ARC-005 governance counts match the relationships
[PASS] Relationship counts                                                                        (DEPENDS_ON_EXTERNAL=11, ESCALATES_TO=1, GOVERNED_BY=22, INFORMATION_FLOW=30, SUPPORTS=5, TRIGGERS=13)
[PASS] Process/solution references valid
[PASS] Every capability realised by >= 1 operational process
[PASS] Every capability supported by >= 1 solution candidate
[PASS] Solution candidate AI ⊆ AI of supported capabilities
[PASS] Every AI opportunity has a solution candidate
[PASS] Technical components not defined (deferred)
[PASS] Business-layer names/definitions are technology-neutral
[PASS] Mermaid header business-capability-map
[PASS] Mermaid subgraph/end balance business-capability-map
[PASS] Mermaid bracket/quote balance business-capability-map
[PASS] Mermaid edges reference defined nodes/subgraphs business-capability-map
[PASS] Mermaid every node classed business-capability-map
[PASS] Mermaid embedded verbatim in ARC-001 (business-capability-map)
[PASS] Mermaid size business-capability-map                                                       (nodes=40 subgraphs=10)
[PASS] Mermaid header onboarding-value-stream
[PASS] Mermaid subgraph/end balance onboarding-value-stream
[PASS] Mermaid bracket/quote balance onboarding-value-stream
[PASS] Mermaid edges reference defined nodes/subgraphs onboarding-value-stream
[PASS] Mermaid every node classed onboarding-value-stream
[PASS] Mermaid embedded verbatim in ARC-001 (onboarding-value-stream)
[PASS] Mermaid size onboarding-value-stream                                                       (nodes=11 subgraphs=0)
[PASS] Mermaid header capability-dependency-map
[PASS] Mermaid subgraph/end balance capability-dependency-map
[PASS] Mermaid bracket/quote balance capability-dependency-map
[PASS] Mermaid edges reference defined nodes/subgraphs capability-dependency-map
[PASS] Mermaid every node classed capability-dependency-map
[PASS] Mermaid embedded verbatim in ARC-001 (capability-dependency-map)
[PASS] Mermaid size capability-dependency-map                                                     (nodes=19 subgraphs=2)
[PASS] Mermaid header business-architecture-blueprint
[PASS] Mermaid subgraph/end balance business-architecture-blueprint
[PASS] Mermaid bracket/quote balance business-architecture-blueprint
[PASS] Mermaid edges reference defined nodes/subgraphs business-architecture-blueprint
[PASS] Mermaid every node classed business-architecture-blueprint
[PASS] Mermaid embedded verbatim in ARC-001 (business-architecture-blueprint)
[PASS] Mermaid size business-architecture-blueprint                                               (nodes=33 subgraphs=6)
[PASS] Markdown required sections ARC-001-business-architecture-blueprint.md
[PASS] Markdown required sections ARC-006-capability-traceability-matrix.md
[PASS] No placeholder or unreplaced markers ARC-001-business-architecture-blueprint.md
[PASS] Code fences balanced ARC-001-business-architecture-blueprint.md
[PASS] No placeholder or unreplaced markers ARC-006-capability-traceability-matrix.md
[PASS] Code fences balanced ARC-006-capability-traceability-matrix.md
[PASS] No placeholder or unreplaced markers README.md
[PASS] Code fences balanced README.md
[PASS] No placeholder or unreplaced markers task-02-completion-record.md
[PASS] Code fences balanced task-02-completion-record.md
[PASS] No placeholder or unreplaced markers task-02-validation-report.md
[PASS] Code fences balanced task-02-validation-report.md
[PASS] No named regulations or unqualified legal-requirement claims
[PASS] Provisional items never labelled confirmed/approved in Task 02 files
[FAIL] Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[FAIL] Task 01 artifacts unchanged since snapshot (README matches PCR-004 after-hash)             ['README.md', 'docs/business/BIZ-001-business-context-and-problem-statement.md', 'docs/business/BIZ-002-business-case-and-value-model.md', 'docs/business/BIZ-003-stakeholder-register.yaml', 'docs/business/BIZ-005-assumptions-constraints-and-risks.yaml', 'docs/business/BIZ-008-scope-and-boundaries.yaml', 'validation/task-01-completion-record.md', 'validation/task-01-validation-report.md']
[PASS] PCR-004 before-hash equals snapshot README hash
[FAIL] Only PCR-004 is APPLIED; all other PCRs PROPOSED
[PASS] Working baseline matches HRD-001 (BIZ-001, BIZ-007, BIZ-008)
[PASS] All Task 01 artifact document statuses still DRAFT
[PASS] All Task 02 items, inherited open items and PCRs listed in completion record

SUMMARY: 137 checks — PASS=134 FAIL=3
```

---

## Addendum E — 2026-11-06: validation results for AUTH-004 to AUTH-009, and a clarification of Addendum B

This addendum is appended under GOV-001 AUTH-010. Everything above it, including Addenda B to D, is unchanged and remains the historical record. The validator scripts, their expected values and the method are the same as in Addendum B, section B.1.

### E.1 Validator scripts

| Script | SHA-256 | How it was verified |
|---|---|---|
| `validate_task01.py` | `9c4992e3a3284fd78f73f7d4d3ff855283eb3f825a17a8baa5adbf3aa2b85188` | Computed independently on 2026-11-05, on 2026-11-06 during the readiness audit, and again immediately before the run in E.5. The value was the same each time. |
| `validate_task02.py` | `2586d005edc6f34648d51a06f7213b20b6e160beee5b88288833cc77a505fd64` | As above |

Both files are still in the scratchpad of the 2026-10-31 session (HRD-004 R-2). Their file-system modification times are 2026-10-31 16:47 and 16:50 (+0530). That supports, but does not prove, that they have not changed since 2026-10-31.

**Historical evidence that is not available:**

- No script hash was recorded for the 2026-10-31 runs. It cannot be shown by hash that the scripts used then are the ones verified above.
- The change in the number of checks (Task 01: 85 in the original report, 87 from 2026-11-02; Task 02: 135 in section 6, 137 from 2026-11-02) is not explained by any record available in this repository or session.
- The hash of each script was not recomputed at the time of every 2026-11-06 run in E.2. The values above are from the verification points listed.

### E.2 Results on 2026-11-06

Source: tool output in the Claude Code session that carried out these authorisations. The session transcript is outside this repository. It is the contemporaneous execution evidence for every run in this table, and for AUTH-004, AUTH-006 and AUTH-008 it is the only record. For AUTH-005, AUTH-007 and AUTH-009, GOV-001 entries also state the results. Those entries were written afterwards from the same session output: they are governance records derived from the transcript, not separate or competing evidence. Times are +0530.

| Time | Point | Task 01 | Task 02 | Notes |
|---|---|---|---|---|
| 09:28 | AUTH-004: after `.gitattributes` was created and staged, and PCR-031 was recorded | 87 / 87 PASS | 133 PASS / 4 FAIL | The fourth failure was "All Task 02 items, inherited open items and PCRs listed in completion record" (missing: PCR-031). It was expected and reported, and work stopped. It was resolved under AUTH-005. |
| 09:36 | AUTH-005: after the completion record's Addendum E | 87 / 87 PASS | 134 PASS / 3 FAIL | Also recorded in GOV-001 AUTH-005 |
| 14:05 | AUTH-006: after the GOV-001 and GOV-002 edits | 87 / 87 PASS | 134 PASS / 3 FAIL | |
| 14:17 | AUTH-007: after commit `239eae8` | 87 / 87 PASS | 134 PASS / 3 FAIL | Also recorded in GOV-001 AUTH-007 |
| 14:18 | AUTH-007: fresh clone of the local repository at `239eae8` | 87 / 87 PASS | 134 PASS / 3 FAIL | Also recorded in GOV-001 AUTH-007 |
| 14:26 | AUTH-008: after the GOV-001 update | 87 / 87 PASS | 134 PASS / 3 FAIL | |
| 14:39 | AUTH-009: after commit `7788015` | 87 / 87 PASS | 134 PASS / 3 FAIL | Also stated in GOV-001 AUTH-009, a governance record written afterwards from this run's output |
| 19:24 | Read-only readiness audit, with script hashes verified | 87 / 87 PASS | 134 PASS / 3 FAIL | |
| This addendum | After this addendum, the completion record's Addendum F and GOV-001 AUTH-009 and AUTH-010 | **87 checks — PASS=87 WARN=0 FAIL=0** | **137 checks — PASS=134 FAIL=3 (3 historical; none new)** | Verbatim output in E.5 |

Read-only reviews at 14:09 and 14:32 to 14:33 gave the same results as the row before each. The repository files were not changed by any validator run.

### E.3 What the result means

**134 PASS / 3 FAIL is not a full validation pass.** The three failures are the historical ones described in Addendum B, B.2 (checks 1 to 3), deferred under HRD-004 R-1:

| Validator rule | Status |
|---|---|
| Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION | Fails: DEC-001 is DECIDED (HRD-002) |
| Task 01 artifacts unchanged since snapshot | Fails: 8 files changed by accepted PCRs; the hash chain is intact |
| Only PCR-004 is APPLIED; all other PCRs PROPOSED | Fails: see E.4 |

No new failure was introduced on 2026-11-06, apart from the AUTH-004 failure that AUTH-005 resolved.

### E.4 Clarification of Addendum B, B.2, row 3

The "Cause, from evidence" column for check 3 says: "PCR-007 to PCR-016 are APPLIED (HRD-003, HRD-004) and PCR-017 is REJECTED". The check passes only if PCR-004 is the sole PCR whose status is APPLIED. A PCR whose status is REJECTED does not affect the result, so **PCR-017 is not a cause of this failure**.

The failure is caused only by PCRs other than PCR-004 being APPLIED. At the time of Addendum B those were PCR-007 to PCR-016. On 2026-11-06 there are 17: PCR-007 to PCR-016, PCR-020, PCR-022, PCR-023, PCR-027, PCR-028, PCR-030 and PCR-031. The classification in that row (validator expectation out of date; not a content defect) is unchanged. Row B.2 itself is not edited.

### E.5 Verbatim Task 02 validator output (the run in the last row of E.2)

```text
[PASS] YAML parse ARC-002-business-capability-map.yaml
[PASS] YAML parse ARC-003-customer-onboarding-value-stream.yaml
[PASS] YAML parse ARC-004-capability-ownership-and-accountability.yaml
[PASS] YAML parse ARC-005-capability-relationships-and-dependencies.yaml
[PASS] YAML parse ARC-007-architecture-layer-separation.yaml
[PASS] YAML parse ARC-008-task-02-assumptions-decisions-and-risks.yaml
[PASS] YAML parse GOV-001-decision-and-baseline-log.yaml
[PASS] YAML parse GOV-002-proposed-change-register.yaml
[PASS] Task 02 YAML file count = 8
[PASS] document.status allowed (ARC-002)
[PASS] document.status allowed (ARC-003)
[PASS] document.status allowed (ARC-004)
[PASS] document.status allowed (ARC-005)
[PASS] document.status allowed (ARC-007)
[PASS] document.status allowed (ARC-008)
[PASS] document.status allowed (GOV-001)
[PASS] document.status allowed (GOV-002)
[PASS] No duplicate ID definitions (Task 01 + Task 02 combined)
[PASS] Task 02 definition counts                                                                  (ASM=6, AUTH=10, BAP=8, BC=50, DEC=5, DR=13, HRD=7, INF=22, OQ=4, PCR=31, PRC=19, REL=82, RSK=3, SOL=19, VS=8, XC=9)
[PASS] All IDs referenced in Task 02 files are defined
[PASS] Task 02 ID sequences contiguous
[PASS] Every L2 has an existing L1 parent
[PASS] L2 IDs are prefixed by their parent
[PASS] Every L1 has >= 2 L2 capabilities
[PASS] Capability map size                                                                        (L1=10, L2=40, XC=9)
[PASS] Every L2 has all required attributes
[PASS] L2 enumerated values valid
[PASS] L2 capability names unique
[PASS] Origin ⇄ scope status ⇄ PCR-002 consistent
[PASS] PCR-002 targets exactly the new capabilities
[PASS] Capability objectives ⊆ objectives of its Task 01 CAPs and AI opportunities
[PASS] Capability problems ⊆ problems addressed by its objectives (BIZ-004)
[PASS] Capability KPIs ⊆ KPIs of its objectives (BIZ-004)
[PASS] Every Task 01 objective covered by a capability
[PASS] Every Task 01 problem covered by a capability
[PASS] Every Task 01 KPI linked to a capability
[PASS] Every Task 01 AI opportunity realised in a capability
[PASS] Every Task 01 provisional CAP crosswalked
[PASS] Every journey stage covered
[PASS] Every AI boundary cited by a capability
[PASS] Every referenced boundary/AI/JS is a Task 01 ID
[PASS] AI opportunity sits in a capability descended from its Task 01 CAP
[PASS] AI_ASSISTED capabilities carry AI opportunities
[PASS] Every AI-bearing capability cites >= 1 AI boundary
[PASS] No AI in Account Establishment (BC-07.x) — AIB-002
[PASS] Human-accountable capabilities hosting AI cite AIB-001 or AIB-003
[PASS] BIZ-007 rejected AI uses unchanged (3)
[PASS] Value stream stages partition JS-01..JS-13 exactly once
[PASS] VS enabling_capabilities == inverse of ARC-002 value_stream_stages
[PASS] Cross-cutting list matches ARC-002 cross_cutting flags
[PASS] Each capability is either cross-cutting or stage-bound with journey stages
[PASS] Capability journey stages fall within its value stream stages
[PASS] VS ai_opportunities == AI of enabling capabilities
[PASS] VS human_control_points == decision rights of enabling capabilities
[PASS] Exactly one conditional stage (VS-05)
[PASS] Value stream KPIs and stakeholders defined
[PASS] Every L1 has a RACI entry
[PASS] Every L2 has exactly one ownership entry
[PASS] Exactly one accountable per capability (scalar STK)
[PASS] All owners are defined stakeholders
[PASS] No role is both Accountable and Consulted/Informed on the same L1
[PASS] Decision rights use only NONE/ADVISORY AI roles
[PASS] Decision rights reference existing capabilities, stakeholders and boundaries
[PASS] Every HUMAN_ACCOUNTABLE capability has >= 1 decision right
[PASS] Activation decision right has ai_role NONE
[PASS] Boundary-critical decisions (AIB-002/003 non-advisory paths) never ADVISORY beyond policy
[PASS] AI contributions to decisions come from a linked capability
[PASS] Relationship endpoints and types valid (XC only via DEPENDS_ON_EXTERNAL)
[PASS] No self-referencing relationships
[PASS] No duplicate relationships
[PASS] Relationship information concepts defined
[PASS] Every information concept has a defined master capability
[PASS] Every information concept is used in a relationship
[PASS] INFORMATION_FLOW sources are the master or a prior recipient
[PASS] Every L2 capability participates in a relationship
[PASS] Every external capability is depended upon
[PASS] Every AI-bearing capability GOVERNED_BY BC-10.03 (AI oversight)
[PASS] Every HUMAN_ACCOUNTABLE capability records decisions to BC-10.02
[PASS] Every rule-driven or routing capability citing AIB-006 is governed by BC-10.01
[PASS] ARC-001 and ARC-005 governance counts match the relationships
[PASS] Relationship counts                                                                        (DEPENDS_ON_EXTERNAL=11, ESCALATES_TO=1, GOVERNED_BY=22, INFORMATION_FLOW=30, SUPPORTS=5, TRIGGERS=13)
[PASS] Process/solution references valid
[PASS] Every capability realised by >= 1 operational process
[PASS] Every capability supported by >= 1 solution candidate
[PASS] Solution candidate AI ⊆ AI of supported capabilities
[PASS] Every AI opportunity has a solution candidate
[PASS] Technical components not defined (deferred)
[PASS] Business-layer names/definitions are technology-neutral
[PASS] Mermaid header business-capability-map
[PASS] Mermaid subgraph/end balance business-capability-map
[PASS] Mermaid bracket/quote balance business-capability-map
[PASS] Mermaid edges reference defined nodes/subgraphs business-capability-map
[PASS] Mermaid every node classed business-capability-map
[PASS] Mermaid embedded verbatim in ARC-001 (business-capability-map)
[PASS] Mermaid size business-capability-map                                                       (nodes=40 subgraphs=10)
[PASS] Mermaid header onboarding-value-stream
[PASS] Mermaid subgraph/end balance onboarding-value-stream
[PASS] Mermaid bracket/quote balance onboarding-value-stream
[PASS] Mermaid edges reference defined nodes/subgraphs onboarding-value-stream
[PASS] Mermaid every node classed onboarding-value-stream
[PASS] Mermaid embedded verbatim in ARC-001 (onboarding-value-stream)
[PASS] Mermaid size onboarding-value-stream                                                       (nodes=11 subgraphs=0)
[PASS] Mermaid header capability-dependency-map
[PASS] Mermaid subgraph/end balance capability-dependency-map
[PASS] Mermaid bracket/quote balance capability-dependency-map
[PASS] Mermaid edges reference defined nodes/subgraphs capability-dependency-map
[PASS] Mermaid every node classed capability-dependency-map
[PASS] Mermaid embedded verbatim in ARC-001 (capability-dependency-map)
[PASS] Mermaid size capability-dependency-map                                                     (nodes=19 subgraphs=2)
[PASS] Mermaid header business-architecture-blueprint
[PASS] Mermaid subgraph/end balance business-architecture-blueprint
[PASS] Mermaid bracket/quote balance business-architecture-blueprint
[PASS] Mermaid edges reference defined nodes/subgraphs business-architecture-blueprint
[PASS] Mermaid every node classed business-architecture-blueprint
[PASS] Mermaid embedded verbatim in ARC-001 (business-architecture-blueprint)
[PASS] Mermaid size business-architecture-blueprint                                               (nodes=33 subgraphs=6)
[PASS] Markdown required sections ARC-001-business-architecture-blueprint.md
[PASS] Markdown required sections ARC-006-capability-traceability-matrix.md
[PASS] No placeholder or unreplaced markers ARC-001-business-architecture-blueprint.md
[PASS] Code fences balanced ARC-001-business-architecture-blueprint.md
[PASS] No placeholder or unreplaced markers ARC-006-capability-traceability-matrix.md
[PASS] Code fences balanced ARC-006-capability-traceability-matrix.md
[PASS] No placeholder or unreplaced markers README.md
[PASS] Code fences balanced README.md
[PASS] No placeholder or unreplaced markers task-02-completion-record.md
[PASS] Code fences balanced task-02-completion-record.md
[PASS] No placeholder or unreplaced markers task-02-validation-report.md
[PASS] Code fences balanced task-02-validation-report.md
[PASS] No named regulations or unqualified legal-requirement claims
[PASS] Provisional items never labelled confirmed/approved in Task 02 files
[FAIL] Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[FAIL] Task 01 artifacts unchanged since snapshot (README matches PCR-004 after-hash)             ['README.md', 'docs/business/BIZ-001-business-context-and-problem-statement.md', 'docs/business/BIZ-002-business-case-and-value-model.md', 'docs/business/BIZ-003-stakeholder-register.yaml', 'docs/business/BIZ-005-assumptions-constraints-and-risks.yaml', 'docs/business/BIZ-008-scope-and-boundaries.yaml', 'validation/task-01-completion-record.md', 'validation/task-01-validation-report.md']
[PASS] PCR-004 before-hash equals snapshot README hash
[FAIL] Only PCR-004 is APPLIED; all other PCRs PROPOSED
[PASS] Working baseline matches HRD-001 (BIZ-001, BIZ-007, BIZ-008)
[PASS] All Task 01 artifact document statuses still DRAFT
[PASS] All Task 02 items, inherited open items and PCRs listed in completion record

SUMMARY: 137 checks — PASS=134 FAIL=3
```

---

## Addendum F — 2026-11-06: post-commit reconciliation (AUTH-013) and decision recording (HRD-008)

This addendum is appended under GOV-001 AUTH-015. Everything above it, including Addendum E, is unchanged. The validator scripts, their expected values and the method are the same as in Addendum B, section B.1, and the script hashes are those in E.1 (verified again before the run in F.3).

### F.1 Checkpoint commit

Addendum E and the GOV-001 entries AUTH-009 to AUTH-012 were committed in `d748268843629685dbcf8005460ffe08745e74a2` (AUTH-013), parent `77880154644b34f4122617b41acf2ec1a9206353`, together with Addendum F of the completion record. Three files changed, 358 insertions, 0 deletions. The committed SHA-256 values are recorded in GOV-001 AUTH-013. The commit is local and has not been pushed.

The checkpoint commit is a version-control event. It is not a validation result, and it does not approve Task 02.

### F.2 Decisions recorded under HRD-008

HRD-008 records human decisions on approval semantics, OQ-104, PCR-001, PCR-002, PCR-003, PCR-005, PCR-006, DEC-102, the BC-10.05 classification and the BC-10.04 ownership. GOV-002 now shows PCR-001, PCR-003, PCR-005 and PCR-006 as ACCEPTED and PCR-002 as PROPOSED (deferred). **No source file was changed**: BIZ-005, BIZ-007, BIZ-008, ARC-002, ARC-004, ARC-005 and ARC-008 are unchanged, and ARC-008 still records OQ-104 `blocks_approval` as null until a separately authorised change applies the decision.

### F.3 Validation result after AUTH-015

| Point | Task 01 | Task 02 |
|---|---|---|
| After commit `d748268` (AUTH-013) | 87 / 87 PASS | 134 PASS / 3 FAIL |
| Interim run after the AUTH-015 edits, before AUTH-014 was recorded | 87 / 87 PASS | 133 PASS / 4 FAIL. The extra failure was "Task 02 ID sequences contiguous" (AUTH-014 missing). The owner directed that AUTH-014 be recorded. |
| After the AUTH-015 governance edits, with this addendum, Addendum G and the completion record's Addendum G (this run) | **87 checks — PASS=87 WARN=0 FAIL=0** | **137 checks — PASS=134 FAIL=3 (3 historical; none new)** |

**This is not a full validation pass.** The three failures are the historical ones described in E.3 and remain unresolved (HRD-004 R-1). The PCR status changes do not affect them: the "Only PCR-004 is APPLIED" check tests APPLIED status only, and ACCEPTED is not APPLIED.

Failing checks in this run (verbatim):

```text
[FAIL] Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[FAIL] Task 01 artifacts unchanged since snapshot (README matches PCR-004 after-hash)             ['README.md', 'docs/business/BIZ-001-business-context-and-problem-statement.md', 'docs/business/BIZ-002-business-case-and-value-model.md', 'docs/business/BIZ-003-stakeholder-register.yaml', 'docs/business/BIZ-005-assumptions-constraints-and-risks.yaml', 'docs/business/BIZ-008-scope-and-boundaries.yaml', 'validation/task-01-completion-record.md', 'validation/task-01-validation-report.md']
[FAIL] Only PCR-004 is APPLIED; all other PCRs PROPOSED
```

### F.4 Status

Task 02 is not approved. Accepted PCRs are decisions only, until separately authorised implementation and verification. Tier 2 remediation and Task 03 have not started.

---

## Addendum G — 2026-11-06: recovered original Task 02 read-only review report (2026-11-05)

This addendum is appended under GOV-001 AUTH-015. It preserves, unchanged, the original read-only Task 02 architecture review report that defined findings F-01 to F-22. That report was not previously stored in the repository (see GOV-001 HRD-005, `basis`).

### G.1 Provenance

| Item | Value |
|---|---|
| What this is | A verbatim copy, recovered on 2026-11-06, of a report produced on 2026-11-05. It is **not** a new report and was not written on the recovery date. |
| Original author | Claude Code, in the read-only Task 02 review session |
| Original date and time | 2026-11-05 16:19:39 UTC (21:49:39 +0530) |
| Source | The assistant message `3e211590-d010-461a-9b15-77304d97782b` in the Claude Code session transcript `b8609567-3445-4f33-ba1a-265f7fd01459.jsonl` (outside this repository) |
| Extent | Complete: 400 lines, Sections 1 to 11, all 22 finding IDs F-01 to F-22 with their evidence and severities |
| SHA-256 of the recovered text | `2a3209a751a393071e89500838a5b19dc9192b7d6913f22fd19e62254243b5f8` (UTF-8, LF, exactly the text between the fence lines below plus a final line break) |
| Changes on recovery | None. Statements in the report about the repository (for example, uncommitted files, open PCRs and counts) describe the state on 2026-11-05 and have not been updated. |

Of the 22 findings, F-15, F-17, F-19, F-20 and F-22 were not cited by any governance record before this addendum. They are defined in the report below.

### G.2 Report text (verbatim)

~~~~text
# Task 2 read-only architecture review: Business Architecture and Capability Modelling

## Section 1 — Executive summary

**Overall assessment:** Task 2 is conceptually sound and unusually disciplined. The capability map is outcome-based and technology-neutral. The AI boundaries (AIB-001 to AIB-003) hold in every artifact, and the traceability claims hold up when the checks are re-run. The gaps are mostly clarity and currency problems, not structural ones.

**Is it ready for human approval?** Not yet. It needs limited remediation first. None of the findings is critical or high. There are 10 medium findings:
- Task 2 still reflects the Task 1 position from before 2026-11-02.
- The business-rule and business-decision layers have no home in ARC-007.
- Design-time governance decisions are mixed with per-application decisions.
- Four human decision rights have no audit-recording path.
- Activation rules are not governed by rule management.
- Three value-stream path gaps exist.
- Two governance and currency items: the Task 1 update is uncommitted, and the validation record is stale.

**Main strengths**
- The business capability layer contains no "how" and no "with what". The technical components list is empty, as intended.
- Every decision right sets `ai_role` to NONE or ADVISORY. No AI touches BC-07.x. All 11 AI-bearing capabilities are GOVERNED_BY BC-10.03.
- Everything is honestly labelled: proposed, provisional and pending items are marked as such, and no item has been silently promoted.

**Main risks**
- Task 3 is "Operational Blueprint, Requirements and **Decision Modelling**". ARC-007 does not define the rule and decision layers that Task 3 will need.
- Accountability is concentrated in STK-002, and the governance capabilities raise independence questions.

**ARC-007 verdict: SOUND WITH MINOR GAPS.** This sits at the upper bound of that category, for the reasons in §4.

**Recommended next action:** Decide which of the proposed changes in §9 to authorise. Make the human decisions in §10, or accept them explicitly as provisional. Then approve Task 2.

---

## Section 2 — Repository and baseline verification

| Item | Evidence | Result |
|---|---|---|
| Repository | `C:\Users\LBALASURIYA\Documents\2026\ai-native-customer-onboarding-banking`, branch `main` | ✅ |
| Commits | `0f6d6fa` (initial), `c12207f` (Task 01 and 02 deliverables, 2026-10-31), `3342890` (roadmap and Sri Lanka baseline, 2026-11-02) | `main` is **1 ahead** of `origin/main`. `3342890` is **not pushed**. |
| Working tree | 11 files modified and **uncommitted**: CLAUDE.md, README, BIZ-001/002/003/005/008, GOV-001, GOV-002, task-01 validation report and completion record | ⚠ **The whole Task 1 update (PCR-010 to PCR-016, HRD-004) exists only as uncommitted changes** (F-19) |
| PCR-010 to PCR-016 | GOV-002: status APPLIED, acceptance_record HRD-004. The current SHA-256 of every target file **equals the recorded `sha256_after`**. I checked the whole hash chain, e.g. README f9b2→2bf9 (PCR-004)→1859 (PCR-008)→18b0 (PCR-016). | ✅ Matches the prompt |
| PCR-017 | REJECTED (HRD-004). BIZ-006 hash equals the original snapshot. | ✅ |
| HRD-004 | Present in GOV-001, with R-1 and R-2 set to DEFER and R-6 listing Task 2 review items | ✅ |
| Untouched Task 1 files | BIZ-004, BIZ-006, BIZ-007 and both journey `.mmd` files equal the 2026-10-31 snapshot | ✅ |
| Task 2 artifacts | Not modified since `c12207f` | ✅ |
| Context | BIZ-005 has DEC-001 DECIDED (Sri Lanka, CBSL) and OQ-002 OPEN. OQ-017 (LCB/LSB) is OPEN and blocks approval. ASM-001 is PENDING_EXTERNAL_CONFIRMATION. DEC-002 to DEC-013 are OPEN. BIZ-008 `project_context` matches. | ✅ |

**Where the prompt differs from the repository**
1. **DEC-103 and DEC-104 are not proposals for new functions.** In ARC-008:
   - DEC-103 asks whether BC-10.01 is owned by Compliance or by an enterprise policy or rules function.
   - DEC-104 asks how AI-oversight accountability is split between the onboarding owner and central AI governance.
   No new organisational function is proposed anywhere.
2. **GOV-002 now holds 17 PCRs, not 6.** PCR-001 to PCR-006 were raised by Task 2. Of those, only PCR-004 is APPLIED; PCR-001, -002, -003, -005 and -006 are still PROPOSED.
3. **The names of the proposed capabilities are slightly different:** "**Onboarding** Policy and Business Rule Management" and "**Onboarding** Quality Assurance and Control Testing".
4. **The Task 1 update is not committed.** The prompt calls it "applied". It is applied in the working tree but not version-controlled.

---

## Section 3 — Deliverable-by-deliverable review

| Artifact | Purpose | Result | Evidence examined | Findings | Severity | Action |
|---|---|---|---|---|---|---|
| ARC-001 blueprint (`docs/architecture/ARC-001-…md`) | Summary view; principles BAP-01 to BAP-08 | Sound; some content outdated | Full text, all 4 embedded diagrams | F-01 (lines 255, 453, 461), F-09 (§5.1 shows only L1 owners), F-11 (line 55 "many-to-many") | MEDIUM | PCR |
| ARC-002 capability map | 10 L1 domains, 40 L2 capabilities, 9 external capabilities | Sound | All 50 capability records | F-06 (BC-10.01 definition, line 788), F-07 (BC-06.03), F-12, F-13, F-14 | MEDIUM | PCR plus human decisions |
| ARC-003 value stream | 8 stages, VS-05 conditional | Sound, with path gaps | All stages and criteria | F-03 (DR-13 at line 111, DR-11 at line 139), F-08 | MEDIUM | PCR |
| ARC-004 ownership and decision rights | RACI and DR-01 to DR-13 | Sound; all proposed | All entries | F-04 (DR-02, lines 141–149), F-09, F-14 (DR-10 refs), F-22 | MEDIUM | PCR plus human decisions |
| ARC-005 relationships | 81 relationships, 22 information concepts | Sound | All relationships | F-05, F-06, F-13 | MEDIUM | PCR |
| ARC-006 traceability (generated) | Matrices | Accurate against its sources | Recomputed | Inherits the upstream findings | LOW | Regenerate after any changes |
| ARC-007 layer separation | BC, PRC, SOL, technical component | Sound with minor gaps | Full file | F-02, F-10, F-11, F-16 | MEDIUM | PCR |
| ARC-008 register | 6 ASM, 5 DEC, 3 OQ, 3 RSK, 18 inherited items | Counts verified; outdated in places | Full file | F-01 (ASM-105 at line 43, DEC-001 at line 130, OQ-017 missing), F-07 | MEDIUM | PCR |
| GOV-001 | Decision log | Accurate | Full file | Snapshot is historical, as HRD-003 notes. HRD-004 is in an uncommitted file (F-19). | OBSERVATION | Commit (human) |
| GOV-002 | PCR register | Hashes verified | Full file | Titled "for Task 01 Artifacts" (CLAUDE.md U-04) | LOW | Human decision |
| `business-architecture-blueprint.mmd` / `.svg` | Layered view | Renders; SVG hash 483053d5 matches the report | Source, SVG | F-17 | LOW | PCR (optional) |
| `business-capability-map.mmd` / `.svg` | 40 nodes | Consistent with ARC-002; SVG hash 433394cc matches | Source, SVG | Layout ordering already noted in the addendum | OBSERVATION | — |
| `onboarding-value-stream.mmd` / `.svg` | VS-ONB | SVG hash 60d4a708 matches | Source, SVG | F-08, F-17 | MEDIUM | PCR |
| `capability-dependency-map.mmd` / `.svg` | L1 aggregate view | SVG hash ffca2e83 matches | Source, SVG | F-17 (40 aggregated edges; relationships inside a domain are omitted) | LOW | Clarify |
| `validation/task-02-validation-report.md` | Evidence | Historically accurate; now stale | Full file; re-ran the validator | F-18 | MEDIUM | Append an addendum |
| `validation/task-02-completion-record.md` | Record | Historically accurate; now stale | Full file | F-01 (§5.2 "statuses unchanged" lists DEC-001), F-18 | MEDIUM | Append an addendum |

All expected files are present.

---

## Section 4 — ARC-007 deep-review report

### 4.1 The taxonomy ARC-007 actually defines

ARC-007 defines **four** layers:

| ARC-007 layer | Prefix | Defined in | Task 2 depth |
|---|---|---|---|
| BUSINESS_CAPABILITY: what the business must be able to do | BC | ARC-002 | L1 and L2 |
| OPERATIONAL_PROCESS: how the work is done, in what order, by whom | PRC | ARC-007 | 19, inventory only |
| SOLUTION_CAPABILITY: what any mix of software, service or manual procedure must provide | SOL | ARC-007 | 19 provisional candidates |
| TECHNICAL_COMPONENT | none | Not defined | `[]`, deferred under CON-007 |

ARC-001 §3 adds a fifth layer, **Value stream stage (VS)**. **Business domain** is the BC L1 level.

### 4.2 Mapping to the seven reference concepts

| Reference concept | Where it lives | Assessment |
|---|---|---|
| Business domain | ARC-002 L1 (BC-01 to BC-10) | ✅ Clear |
| Business capability | ARC-002 L2 | ✅ Clear, outcome-based |
| Business process | ARC-007 PRC | ✅ Separate, but derived from the capabilities (F-11) |
| **Business rule** | **Not a layer in ARC-007.** It appears only indirectly: in BC-10.01 (managing rules), INF-17 (the rule set), SOL-07 (evaluating rules) and the RULES_DRIVEN posture. | ⚠ F-02 |
| **Business decision** | **ARC-004 DR-01 to DR-13, not ARC-007** | ⚠ F-02, F-03 |
| Solution capability | ARC-007 SOL | ✅ Technology-neutral |
| Technical component | Deliberately empty | ✅ |

### 4.3 Boundary assessment (the seven forms of mixing)

| # | Risk | Result |
|---|---|---|
| 1 | Capabilities represented as processes | **Mostly prevented.** All definitions use "the ability to…". Borderline: BC-09.01 "Journey Orchestration" ("coordinate every stage… in the right order") is close to a process-management description, and it mirrors PRC-13. |
| 2 | Processes represented as software modules | Prevented. PRC names are business activities. |
| 3 | Rules confused with AI behaviour | **Prevented at the principle level.** AIB-006, BAP-03 and the RULES_DRIVEN and AI_ASSISTED enumerations do this. One weakness: the posture field is single-valued (F-12). |
| 4 | Decisions confused with technical execution | ⚠ **DR-02** (F-04) |
| 5 | Solution capabilities placed in the business capability map | Not found in any material way. The candidates are BC-02.05 and BC-08.01, which overlap SOL-15 (F-13). |
| 6 | Technical components represented as capabilities | Not found. The validator's technology-term scan returned 0 hits, and I confirmed this. |
| 7 | Premature technology choices | Not found. No vendor, platform or protocol is named. DEC-008 remains open. |

### 4.4 Cross-artifact findings

| ID | Artifact / location | Actual wording or element | Current layer | What it appears to be | Why it matters / business impact | Treatment | PCR? |
|---|---|---|---|---|---|---|---|
| **F-02** | ARC-007 `layer_definitions`; CLAUDE.md §5 | Only 4 layers. CLAUDE.md calls ARC-007 "the authoritative definition of layer separation", yet ARC-007 has no rule or decision layer. | — | Missing rule and decision layers | Task 3 (decision modelling) has no authoritative layer to attach rules and decisions to. They could end up inside PRC or SOL. | Add reference-only definitions to ARC-007: decision layer = ARC-004 DR; rule layer = "not yet modelled; source classified per CLAUDE.md §7" | Yes |
| **F-03** | ARC-003 VS-06 `human_control_points: [DR-01, DR-13]`; VS-08 `[DR-11]` | DR-13 approves the *approval matrix*; DR-11 approves *communication templates* | Per-application value-stream control point | Design-time governance decisions | This overstates per-application human control and may lead to template approval being modelled as a per-case step. The cause is a validator rule that copies decision rights from enabling capabilities into the stage's control points. | Classify each decision right as OPERATIONAL or GOVERNANCE in ARC-004. List only operational ones per stage. | Yes |
| **F-04** | ARC-004 DR-02 | "Release an approved application for account activation… authority STK-002… exercised through controlled workflow rules… no discretionary manual release" | Human decision right | Partly a standing authorisation of a deterministic rule (design time), partly execution | AIB-002 is preserved (`ai_role` NONE). But it is unclear who authorises activation for an individual application. | Split or reword it: a standing authorisation of the release rule, plus the per-application gate as a rule condition (DR-01 approval + all checks). Link to DEC-012. | Yes |
| **F-10** | ARC-007 SOL-07 → BC-10.01; SOL-09 → BC-10.05; SOL-12 → BC-03.05 | SOL-07 is "Deterministic business rule **evaluation**" | Supports rule *management* | Rule *execution* | Mixes governing rules with running them. No candidate covers rule authoring, approval or versioning. SOL-09 (request coordination) does not support provider service management. | Add a rule-lifecycle candidate and review the weak links | Yes (LOW) |
| **F-11** | ARC-007 PRC; ARC-001 line 55 | 8 of 19 PRCs realise exactly one BC with a near-identical name (PRC-03, 04, 05, 15–19). **No BC is realised by more than one PRC.** | Process | A copy of the capability map | ARC-001's claim that capabilities can be realised by several processes ("many-to-many") is not reflected in the data. Mitigation: ARC-007 already says the inventory is illustrative (OQ-003). | Reword ARC-001 §3, or note that the inventory was derived from the capabilities | Optional |
| **F-12** | ARC-002 `automation_posture`; ARC-001 §5.3 | BC-02.03, BC-08.02 and BC-08.03 are RULES_DRIVEN and BC-09.03 is MANAGEMENT_AND_OVERSIGHT, yet all four host AI. The map counts 6 AI_ASSISTED capabilities against 11 AI-bearing. | Posture | Two attributes in one field: how the outcome is decided, and whether AI assists | No boundary is breached. All are governed by BC-10.03 and cite AIBs. Readers may undercount AI exposure. | Add a note defining posture as "basis of outcome", with AI presence shown by `ai_opportunities` | Yes (LOW) |
| **F-13** | BC-02.05, BC-08.01, BC-09.01; INF-19 (ARC-005 line 48) | **Application Status** is mastered by BC-09.01, not by BC-08.01 "Application Status Tracking". INF-01 (Application, including its state) is mastered by BC-02.05. SOL-15 supports all three. | Business capability | The boundaries overlap | Ownership of status information is ambiguous for later data work | Add a boundary note or re-master INF-19 | Yes (LOW) |
| **F-15** | BC-07 purpose, BC-07.01, BC-07.02, VS-07, XC-01 ("system of record for accounts"), INF-16 ("AI component… version") | Generic technology vocabulary | Business | Mild technical flavour | This is not coupling: no specific technology is named | None needed. Optional wording change. | No |

### 4.5 The identity-document example

| Element | Can Task 2 represent it? |
|---|---|
| Customer identity verification (capability) | ✅ BC-03.01, plus BC-02.01 and BC-02.02 for the document itself |
| Collecting and examining the document (process) | ✅ PRC-02, PRC-03, PRC-05 |
| "Required identity information must be present" (rule) | ⚠ Only indirectly: BC-02.03 (RULES_DRIVEN), governed by BC-10.01, with INF-17. **No rule-layer construct exists** (F-02). |
| "Is the evidence sufficient?" (decision) | ✅ DR-06 (accept critical fields) and DR-09 (CDD satisfied) in ARC-004. Not in ARC-007. |
| Extraction and verification workflow (solution capability) | ✅ SOL-05, SOL-06 |
| OCR service / AI vision model (technical component) | ✅ Correctly absent. These would sit under SOL-06 in a later task. |

**Conclusion:** the scenario can be represented without confusion. Rules and decisions have to be found in ARC-002/005 and ARC-004 respectively, because ARC-007 does not yet cover them.

### 4.6 AI and human-authority boundary

| Requirement | Evidence | Result |
|---|---|---|
| AI never approves a customer | DR-01: ADVISORY (AI-007 as context only). BC-06.03: HUMAN_ACCOUNTABLE. | ✅ |
| AI never clears a screening alert | DR-03 (ADVISORY, only if DEC-006 permits), DR-04 (NONE), AIB-003 | ✅ |
| AI never authorises activation | DR-02 is NONE and BC-07.x has no AI. F-04 is about clarity, not a breach. | ✅ |
| Deterministic rules stay explicit | BAP-03, AIB-006, SOL-07, BC-10.01 | ✅ (F-06 is a coverage gap) |
| AI-native does not mean everything is probabilistic | 16 RULES_DRIVEN capabilities against 6 AI_ASSISTED | ✅ |
| Engineering-time vs runtime AI | Task 2 covers runtime AI only. Engineering-time AI appears only in CLAUDE.md §6. That is appropriate for business architecture (F-16, OBSERVATION). ARC-007 could state this scope explicitly. | ✅ |
| Rules-only approval | DEC-005 explicitly leaves open "whether any low-risk applications may be approved by deterministic rules alone". BC-06.03 (HUMAN_ACCOUNTABLE) and DR-01 assume a human decides every application. ARC-008 records only "authority levels pending" against DEC-005. | ⚠ **F-07**, MEDIUM: Task 2 could be read as having settled DEC-005 early |

### 4.7 Technology independence

| Change | Effect on business architecture |
|---|---|
| OCR replaced by an AI vision model | None. BC-02.02 is method-neutral. Only SOL-06 and future components change. |
| One model provider replaced by another | None. No provider is named. AIB-007 logs the model version. |
| Verification provider changed | XC-03 and BC-10.05 content only. No capability structure changes. |
| Integration redesigned | None. BC-07.01 says "without re-keying" and does not name a mechanism. |
| User-interface technology replaced | None. |

### 4.8 ARC-007 verdict: **SOUND WITH MINOR GAPS**

- **Why it is sound:** the four-layer model is conceptually correct and technology-neutral, and it is applied consistently. Technical components are rigorously excluded, and every one of the 40 capabilities traces to a process and a solution candidate.
- **Why there are gaps:**
  - It does not define the business-rule and business-decision layers (F-02).
  - Decision rights mix design-time and per-application decisions (F-03, F-04).
  - Rule management is linked to rule execution (F-10).
  - The process inventory is a copy of the capability map (F-11).
- **Why this is the upper bound:** none of these makes the model unsuitable. All can be fixed by adding clarifications. However, F-02 and F-03 should be resolved **before** Task 3, because Task 3 is explicitly about decision modelling.

---

## Section 5 — Capability map and ownership

**Verified counts.** I confirmed these by parsing the files and by re-running the validator:
- 10 L1 domains, 40 L2 capabilities and 9 external capabilities.
- 5 capabilities are NEW_IN_TASK02 and PENDING_SCOPE_CONFIRMATION.
- Postures: RULES_DRIVEN 16, HUMAN_ACCOUNTABLE 7, AI_ASSISTED 6, COORDINATION 3, MANAGEMENT_AND_OVERSIGHT 8.

**The five proposed capabilities.** All remain provisional (DEC-102 OPEN, PCR-002 PROPOSED), and none has been promoted.

| Capability | Is it a genuine capability? | Overlap | Assessment |
|---|---|---|---|
| BC-01.04 Consent and Disclosure Management | Yes | BC-02.04 (holds the consent record), XC-07 | Keep, provisional. ASM-105 still refers to "any target jurisdiction" (F-01). |
| BC-10.01 Onboarding Policy and Business Rule Management | Yes | BC-06.02 (approval authority is also a rule set); an enterprise policy function (DEC-103) | Keep. Its definition leaves out **activation rules** and **override limits** (F-06). |
| BC-10.03 AI Oversight and Performance Monitoring | Yes | XC-06 Enterprise Model Risk Management | Keep. The boundary with XC-06 depends on DEC-104. |
| BC-10.04 Onboarding Quality Assurance and Control Testing | Yes | Internal Audit (STK-013, third line) | Keep. Independence concern (F-22). |
| BC-10.05 Verification Provider Service Management | **Borderline.** It looks more like third-party or supplier risk management scoped to onboarding. | XC-03, XC-04; enterprise third-party risk management (not modelled) | Human decision: keep it, or reclassify it as part of an external capability. Its solution link (SOL-09) is weak. |

**Accountable owners across the 40 L2 capabilities:** STK-002 25 · STK-007 8 · STK-008 3 · STK-015 2 · STK-001 1 · STK-010 1. All are PROPOSED role archetypes. No department or named person is assumed (ASM-101 NOT_VALIDATED).

**Is STK-002's share of 25 reasonable?**
- It is defensible for the end-to-end customer, capture, case, decision and communication capabilities.
- It is questionable for:
  - **BC-10.02 Decision Audit and Traceability.** The owner of the decisions also owns the audit trail of those decisions.
  - **BC-06.02 / DR-13.** STK-002 approves the approval matrix that governs its own domain. This is consistent with BIZ-005 DEC-005, where STK-002 is the decision owner, but segregation of duties needs a human view.
  - **BC-10.05.**

**Policy and Business Rule Management (BC-10.01 → STK-007, A=R):**
- The rules it covers include product eligibility (BC-01.02 and BC-06.01 are owned by STK-015) and operational routing (STK-002).
- Giving every rule type to one Compliance owner crosses product, operations and compliance lines.
- DEC-103 frames the choice as Compliance vs an enterprise function. It does not consider a federated option.

**AI Oversight and Performance Monitoring (BC-10.03 → STK-010, A=R):** this is reasonable while DEC-104 is open. Under DR-12, STK-002 can also suspend AI for operational reasons.

**L1/L2 inconsistency (F-09):**
- ARC-004 states "A = Accountable (exactly one)" at L1.
- Yet 10 of the 40 L2 capabilities have a different accountable owner from their L1 parent.
- BC-10's note says accountability for L2 is "delegated". In RACI, accountability is normally not delegable.
- As a result, ARC-001 §5.1 shows BC-10 as owned by STK-002, which hides the fact that BC-10.01, 10.03 and 10.04 are owned by STK-007 and STK-010.

**Ambiguous ownership:**
- No capability is unowned.
- The external capability XC-03 is "owned" by STK-019, which is the third-party providers themselves. The bank still needs an internal owner of that relationship.
- XC-09 being owned by STK-007 is an assumption (F-14).

**External capabilities:** these are handled correctly. They are consumed only through DEPENDS_ON_EXTERNAL and are not broken down further (BAP-07, ASM-102).

---

## Section 6 — Traceability and dependencies

**Coverage.** I verified this by re-running the validator. All coverage and consistency checks PASS:
- 8/8 BO, 8/8 BP, 25/25 KPI, 9/9 AI, 13/13 CAP, 13/13 JS, 10/10 AIB.
- Every capability's objectives are a subset of its Task 01 CAP and AI objectives.
- Every capability's problems and KPIs are a subset of those that BIZ-004 attaches to its objectives.

**What the full coverage does not prove.** Links are derived mechanically from objectives, so full coverage does not show that each link is meaningful. Weak spots:
- **KPI-006** (straight-through processing) maps only to BC-09.01, although it depends on DEC-005 and the decision capabilities (F-07).
- **BP-003** (manual document handling) maps to only 2 capabilities. BC-07.01 ("without re-keying") does not cite it.
- **DR-10** cites DEC-010 (risk methodology) instead of DEC-103 (F-14).
- The weak SOL links listed in F-10.

**Dependency issues**
- **F-05 (MEDIUM).**
  - BAP-06 says "every human-accountable decision is recorded through BC-10.02".
  - But **DR-06 (BC-02.02), DR-07 (BC-02.03), DR-10 (BC-10.01) and DR-11 (BC-08.02) have no relationship to BC-10.02**.
  - The validator checks only capabilities with the HUMAN_ACCOUNTABLE posture, so it passes.
  - This affects BO-007 and KPI-021.
- **F-06 (MEDIUM).**
  - BC-07.02 Account Activation Control is RULES_DRIVEN and carries AIB-002, but it is **not GOVERNED_BY BC-10.01**.
  - BC-10.01's definition does not list activation rules.
  - The activation rules are the most boundary-critical rules in the model. There is also no stated owner for them.
- **Loops:** BC-04.01 ↔ BC-03.02 is documented (DEC-010). BC-04.01 ↔ BC-04.03 and the rework loop BC-08.03 → BC-01.03 are legitimate. No misleading cycles were found.
- **Relationship types:** none were found to be technology integrations. INFORMATION_FLOW entries are business-information concepts. ARC-005 states explicitly that they are not data models.

**Value-stream alignment (F-08, MEDIUM)**
- The VS-01 to VS-08 stages partition JS-01 to JS-13 exactly.
- However:
  1. VS-05's exit criterion says the application "returns to the stage that raised it" (ARC-003 line 92), but every diagram shows VS-05 → VS-06 only.
  2. VS-06's exit includes **"refer"**, but there is no path for a referred application.
  3. There is no end state for withdrawal or abandonment, even though BP-001 and KPI-002 are about abandonment.
- The blueprint diagram shows exceptions arising only from VS-04.
- On the positive side: business activities are not confused with system functions, and no bank-specific policy is assumed.

---

## Section 7 — Governance and regulatory boundaries

| Area | Status |
|---|---|
| Decided | DEC-001 (Sri Lanka, CBSL; HRD-002) |
| Provisional, all correctly labelled | ASM-001 (segment), ASM-002 (products), ASM-010 (channels), ASM-101 to ASM-106; all ownership PROPOSED; strategic roles PROPOSED (DEC-105) |
| Open | DEC-002 to DEC-013; DEC-101 to DEC-105; OQ-002; **OQ-017**; OQ-101 to OQ-103 |
| Regulatory claims | None. The deny-list scan passes. No CBSL instrument is cited. No compliance claim is made. |
| **Task 1 alignment (F-01, MEDIUM)** | See the detail below |
| LCB/LSB implications | No capability assumes a licence category, and the structure is category-neutral. I have **not** asserted any difference between the two categories. Whether OQ-017 affects product eligibility (BC-01.02, BC-06.01) or the product-scope assumption (ASM-106) belongs in the inherited-items register as an open link. It is not currently there. |
| AI governance | Preserved (§4.6). DEC-006 and DEC-007 make all AI-bearing capabilities conditional, and ARC-008 records this. |
| Human approval | No artifact sets VALIDATED or APPROVED. Task 2 statuses are all DRAFT. |
| Known Task 1 follow-up (F-21) | BIZ-003 STK-020 `business_needs` still reads "specific expectations depend on jurisdiction" (BIZ-003 line 318). It is unresolved. Its effect on Task 2 is nil, because no Task 2 artifact cites STK-020. |

**F-01 detail: Task 2 still reflects the earlier Task 1 position.** This confirms the HRD-004 R-6 items and adds more:
- ARC-001 line 255: BC-01.04 "content depends on DEC-001".
- ARC-001 lines 453 and 461: DEC-001 is listed as an open item that "keeps its Task 01 status".
- ARC-001 BAP-08: cites CON-001, which PCR-013 has since restated.
- ARC-008 line 43: ASM-105 "in any target jurisdiction".
- ARC-008 line 130: DEC-001 in the inherited items.
- Completion record §5.2: "statuses unchanged", including DEC-001.
- **No Task 2 artifact mentions OQ-017, Sri Lanka or CBSL.**

The capability structure itself is unaffected, because it is jurisdiction-neutral.

---

## Section 8 — Validation assessment

**What I ran.** Both validators are read-only: they contain no write, delete or subprocess calls, and they read only from `argv[1]`. They are in the scratchpad of an earlier session of this project:
`C:\Users\LBALASURIYA\AppData\Local\Temp\claude\C--Users-LBALASURIYA-Documents-2026-ai-native-customer-onboarding-banking\4552d70e-1972-4ab4-ac85-1229f959fef3\scratchpad\`

```text
cd <my session scratchpad>
python -B -E -P <that folder>/validate_task01.py <repo>   →  SUMMARY: 87 checks — PASS=87 WARN=0 FAIL=0
python -B -E -P <that folder>/validate_task02.py <repo>   →  SUMMARY: 137 checks — PASS=133 FAIL=4
```

`-I` could not be used, because PyYAML is installed in the user site-packages. I hashed every repository file before and after each run, and **they were identical**.

**The four failures.** They are the same four reported historically. **None is a Task 2 content defect.**

| Check | What it tests | Cause | Classification |
|---|---|---|---|
| Task 01 open decisions still OPEN… | DEC-001 to DEC-013 must all be OPEN | DEC-001 is DECIDED (HRD-002, PCR-007) | Outdated validator assumption |
| Task 01 artifacts unchanged since snapshot | Hashes must equal the 2026-10-31 snapshot | 8 files were changed by accepted PCR-007 to PCR-016. I verified the hash chain independently, and it is intact. | Baseline mismatch: the snapshot does not know about later PCRs |
| Only PCR-004 is APPLIED | No other PCR may be APPLIED | PCR-007 to PCR-016 are APPLIED and PCR-017 is REJECTED | Outdated validator assumption |
| …PCRs listed in completion record | The completion record must name every PCR | PCR-007 to PCR-017 are missing | **The completion record is out of date (F-18).** This is a documentation-currency issue, not an architecture defect. |

**Coverage gaps the validator does not test:** F-05 (it only checks the HUMAN_ACCOUNTABLE posture), F-06 (it only checks capabilities that cite AIB-006) and F-03. All checks passing does **not** mean these are absent.

**Other observations**
- The SVG hashes match the report's addendum, and no SVG contains `Syntax error in` or `error-text`.
- I did not re-render the diagrams.
- **Reproducibility (F-20, R-2 deferred):** the validators and `build_task02.py` (which generates ARC-001, ARC-006 and 3 diagrams) live only in an OS temp folder. They are at risk from temp cleanup, and any future regeneration depends on them.

**Status:** Task 2 does **not** currently pass its validator (133/137). The four failures are explained above.

---

## Section 9 — Proposed change requests

The latest identifier in GOV-002 is **PCR-017**. The IDs below are **provisional suggestions only**: they are not reserved and nothing has been written to GOV-002. Every item's approval status is **PROPOSED — NOT APPROVED**.

**Precondition (CLAUDE.md U-04):** HRD-003 and HRD-004 state that their decisions do not authorise Task 2 changes. Any Task 2 change therefore needs either a PCR or a Task 2 remediation authorisation.

| Prov. ID | Target | Finding | Evidence | Proposed change | Rationale | Dependencies | Risk if not done | Priority |
|---|---|---|---|---|---|---|---|---|
| PCR-018 (prov.) | ARC-001, ARC-008 | F-01 | ARC-001 lines 43, 255, 453, 461; ARC-008 lines 43, 130 | Replace dependency on DEC-001 with OQ-002/OQ-017. Mark DEC-001 as DECIDED in the inherited items. Add OQ-017 to the inherited items. Restate ASM-105 for Sri Lanka, keeping it PENDING. | Align with HRD-002 and HRD-004 | ARC-006 regeneration; completion record | Reviewers see a contradictory baseline | High |
| PCR-019 (prov.) | ARC-007 (and ARC-001 §3) | F-02, F-11, F-16 | `layer_definitions`; ARC-001 line 55 | Add reference-only BUSINESS_RULE and BUSINESS_DECISION layers (decisions → ARC-004; rules → not yet modelled, source class per CLAUDE.md §7). State the runtime-only scope. Correct the many-to-many wording. | Task 3 needs these layers | ARC-001 | Rules and decisions get placed in PRC or SOL | High |
| PCR-020 (prov.) | ARC-004, ARC-003 | F-03, F-04 | DR-02, DR-11, DR-13; VS-06, VS-08 | Classify decision rights as OPERATIONAL or GOVERNANCE. List only operational ones as stage control points. Reword DR-02 as a standing authorisation plus a rule gate (DEC-012). | Separates design time from run time; makes activation authority clear | Validator rule; ARC-001 §6 | Human control overstated; activation authority ambiguous | Medium |
| PCR-021 (prov.) | ARC-005 | F-05 | No relationship to BC-10.02 from BC-02.02, BC-02.03, BC-10.01 or BC-08.02 | Add 4 INFORMATION_FLOW relationships to BC-10.02, or narrow BAP-06 | BAP-06, AIB-007, KPI-021 | ARC-001 §8 diagram | Gaps in the audit trail | Medium |
| PCR-022 (prov.) | ARC-002 BC-10.01; ARC-005 | F-06 | ARC-002 line 788; no BC-07.02 → BC-10.01 relationship | Add activation rules and override limits to the definition. Add BC-07.02 GOVERNED_BY BC-10.01. | AIB-002 rules need an owner | DEC-103 | The most critical rules have no owner | Medium |
| PCR-023 (prov.) | ARC-008 (DEC-005 inherited line) | F-07 | ARC-008 line 135 | State that DEC-005 may permit rules-only approval, which would change BC-06.03's posture and DR-01 | Avoids settling DEC-005 early | ARC-002, ARC-004 | Task 2 read as having decided DEC-005 | Medium |
| PCR-024 (prov.) | ARC-003; value-stream and blueprint diagrams | F-08, F-17 | ARC-003 line 92; VS-06 exit | Add the VS-05 return path, a refer outcome, and a withdrawal/abandonment end state. Make the blueprint's VS-05 inputs consistent. | Accurate value flow | `build_task02.py` | Exceptions and referrals mis-modelled in Task 3 | Medium |
| PCR-025 (prov.) | ARC-004, ARC-001 §5.1 | F-09 | ARC-004 line 86 | State the rule for L1 vs L2 accountability. Show mixed ownership in the summary table. | RACI integrity | DEC-101 | Misleading ownership picture | Low |
| PCR-026 (prov.) | ARC-007 SOL | F-10 | SOL-07, SOL-09, SOL-12 | Add a rule-lifecycle candidate. Review the weak links. | Separates managing rules from running them | ARC-006 | Rule governance missing in solution design | Low |
| PCR-027 (prov.) | ARC-002, ARC-005, ARC-004 | F-12, F-13, F-14 | Posture enumeration; INF-19; DR-10 refs; XC-03 owner | Add a note on posture meaning, a status-ownership note, a DEC-103 reference on DR-10, and an internal owner for XC-03 | Clarity | — | Minor confusion | Low |
| PCR-028 (prov.) | `validation/task-02-*` | F-18 | 4 failures | Append "Addendum B" with the current 133/137 result, the classification of the failures and the PCR-007 to PCR-017 statuses. Do not rewrite the original. | Accurate evidence | R-1 decision | The record misrepresents the current state | Medium |
| PCR-029 (prov.) | BIZ-003 STK-020 | F-21 | BIZ-003 line 318 | Reword along the lines of: "subject to applicable Sri Lankan obligations (OQ-002) and licence category (OQ-017)" | Task 1 consistency | — | Minor inconsistency | Low |

---

## Section 10 — Human decision register

These decisions are yours. I have not made any of them.

1. **DEC-101:** confirm the capability owners, including whether STK-002's 25 of 40 should be redistributed.
2. **DEC-102:** confirm the five new capabilities. Specifically, keep or reclassify **BC-10.05**.
3. **DEC-103:** the owner of BC-10.01. Consider a federated option across product, operations and compliance. Decide whether BC-10.01 covers activation rules.
4. **DEC-104:** the split of BC-10.03 accountability, and its boundary with XC-06.
5. **DEC-105:** the strategic classification of capabilities.
6. **Independence and segregation:**
   - BC-10.04 QA and BC-10.01 rules share one owner (STK-007).
   - STK-002 owns BC-10.02 (the audit trail of decisions it owns).
   - STK-002 approves its own approval matrix (BC-06.02 / DR-13).
7. **DEC-005:** whether rules-only approval of low-risk applications is permitted. This affects BC-06.03, DR-01 and KPI-006.
8. **DEC-012 and the DR-02 interpretation:** the per-application activation gate vs a standing authorisation.
9. **ARC-007 layer additions:** the rule and decision layers (PCR-019), and the operational vs governance split of decision rights (PCR-020).
10. **ASM-105 and OQ-017:** how Task 2 should reference the Sri Lanka and LCB/LSB context.
11. **The process for Task 2 changes:** a PCR or a Task 2 remediation authorisation (U-04).
12. **R-1 and R-2:** keep deferring, or authorise validator remediation and moving the scripts into the repository. Both scripts currently sit only in a temp folder.
13. **Repository state:** whether to commit and push the uncommitted Task 1 update and the unpushed commit `3342890` (F-19). I have not done so.
14. **The STK-020 follow-up:** whether to change the approved Task 1 baseline (PCR-029).

---

## Section 11 — Final recommendation

**2. READY AFTER MINOR REMEDIATION**

- **Why not "ready" outright:**
  - Task 2 reflects the Task 1 position from before the 2026-11-02 update.
  - Its own validator now reports 4 failures.
  - ARC-007 lacks the rule and decision layers that Task 3 depends on.
  - Four human decision rights have no recording path, despite BAP-06.
- **Why not "material remediation":**
  - No AI-boundary violation was found.
  - No regulatory claim was found.
  - No proposal is presented as approved.
  - No structural defect was found.
  - Every finding can be fixed by adding to or clarifying existing content.
- **Suggested gate:** apply the high and medium items in §9, or explicitly accept them as known limitations. Then approve Task 2, with DEC-101 to DEC-105 allowed to remain open and provisional.

---

## Execution safeguards

1. **No repository files were modified.** I took SHA-256 hashes of every file before and after each script run, and they were identical. `git status` matches the session start: the same 11 modified files, ahead 1.
2. **No files were created, renamed, moved or deleted in the repository.** The working files I created are outside it, in `C:\Users\LBALAS~1\AppData\Local\Temp\claude\C--Users-LBALASURIYA-Documents-2026-ai-native-customer-onboarding-banking\b8609567-3445-4f33-ba1a-265f7fd01459\scratchpad\`: hash lists, validator output and `analyse.py`.
3. No commit, push, reset or other git write was performed.
4. The validator scripts and reports are unchanged. I only read and ran the scripts.
5. Task 3 has not been started.
6. No unrelated project was accessed. The only location outside the repository I read was this project's own earlier-session scratchpad, which holds the validators.

If you'd like this report as a shareable page for other reviewers, I can publish it. Otherwise I'll wait for your instructions.
~~~~

---

## Addendum H — 2026-11-07: validation after source implementation (AUTH-018)

This addendum is appended under GOV-001 AUTH-018. Everything above it, including Addenda E to G, is unchanged. The validator scripts and method are the same as in Addendum B, section B.1; the script hashes are those in E.1, verified again before the runs below.

### H.1 Source changes covered

| File | Change | PCR | Status |
|---|---|---|---|
| `docs/business/BIZ-008-scope-and-boundaries.yaml` | Navigational note; BO-001 added to CAP-003 | PCR-001, PCR-006 | APPLIED |
| `docs/business/BIZ-005-assumptions-constraints-and-risks.yaml` | Reference to ARC-008; `blocks_approval` definition | PCR-003, PCR-032 | APPLIED |
| `docs/architecture/ARC-008-task-02-assumptions-decisions-and-risks.yaml` | OQ-104 `blocks_approval` null → false, decision note and history; header note referring to BIZ-005 | PCR-032 | APPLIED |
| `docs/business/BIZ-007-ai-opportunity-assessment.yaml` | None. The CAP-002 mapping is deferred. | PCR-005 | ACCEPTED |

Before and after hashes are recorded in GOV-002 for each PCR and in GOV-001 AUTH-018.

### H.2 Results

| Point | Task 01 | Task 02 |
|---|---|---|
| Before AUTH-018 (checkpoint `99a3cfd`) | 87 / 87 PASS | 134 PASS / 3 FAIL |
| Interim, after the source edits with the first PCR-003 wording | 86 / 87 (undefined Task 02 IDs in BIZ-005) | 133 PASS / 4 FAIL (HRD-010 and AUTH-018 not yet recorded) |
| Interim, after the PCR-003 rewording | 87 / 87 PASS | 133 PASS / 4 FAIL (same reason) |
| Final, with all governance records and addenda (this run) | **87 checks — PASS=87 WARN=0 FAIL=0** | **137 checks — PASS=134 FAIL=3 (3 historical; none new)** |

**This is not a full validation pass.** The three historical failures remain (E.3; HRD-004 R-1, now HRD-010 R-1). The PCR status changes do not affect them. Failing checks in the final run (verbatim):

```text
[FAIL] Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[FAIL] Task 01 artifacts unchanged since snapshot (README matches PCR-004 after-hash)             ['README.md', 'docs/business/BIZ-001-business-context-and-problem-statement.md', 'docs/business/BIZ-002-business-case-and-value-model.md', 'docs/business/BIZ-003-stakeholder-register.yaml', 'docs/business/BIZ-005-assumptions-constraints-and-risks.yaml', 'docs/business/BIZ-008-scope-and-boundaries.yaml', 'validation/task-01-completion-record.md', 'validation/task-01-validation-report.md']
[FAIL] Only PCR-004 is APPLIED; all other PCRs PROPOSED
```

### H.3 Not covered by the validators

- The validators do not read `document.notes` or `blocks_approval`. The new text was checked by parsing each file and comparing the stored values with the authorised wording.
- The Task 02 validator does not compare generated views with their sources.

### H.4 Generated views (not regenerated; Tier 2)

| Generated view | Stale content |
|---|---|
| ARC-001 | BAP-06, BAP-08, §3, §5.1, §5.2 and the VS-05 → VS-06 edge (earlier PCRs); §10 still lists PCR-001, PCR-003, PCR-005 and PCR-006 as PROPOSED and does not list later PCRs; §11 does not list OQ-104 |
| `onboarding-value-stream.mmd` and `.svg` | VS-05 → VS-06 edge; no withdrawn or lapsed end state |
| `business-architecture-blueprint.mmd` and `.svg` | V4 → V5 edge |

ARC-006 is not affected by these source changes. **Tier 2 has not been carried out, and Task 02 is not approved.**

---

## Addendum I — 2026-11-07: verification of the generator and template relocation (PCR-033, AUTH-020)

This addendum is appended under GOV-001 AUTH-020. Everything above it, including Addendum H, is unchanged. The validators are the external version 1 scripts (hashes in E.1, verified again before the runs below).

### I.1 Hash preservation

| File | Original (scratchpad) | Repository copy | Bytes |
|---|---|---|---|
| Generator | `ee4584cfafb08d0363f83a96493c7849b36f7fec089290bff1943f3ec8897056` | `tools/task-02/build_task02.py`, identical | 13,918 |
| Template | `5cb6c0592ad6876d4f01f20b66e897fbaf7afbc426f796c232a28e121a26c1f1` | `tools/task-02/templates/ARC-001.template.md`, identical | 9,532 |

### I.2 Behavioural equivalence

Two disposable clones of commit `b807997546bb9e1913c371a5453ca78e4472c4d5` were made outside the repository. Run A used the original generator and template; run B used the repository copies. Both used `python -B -E -P`, Python 3.13.2 and PyYAML 6.0.2, and both exited 0.

| Output | Run A = run B | Same as committed file | SHA-256 (prefix) |
|---|---|---|---|
| `docs/diagrams/business-capability-map.mmd` | Yes | Yes | `5257ce7e` |
| `docs/diagrams/onboarding-value-stream.mmd` | Yes | Yes | `efbe8e9a` |
| `docs/diagrams/capability-dependency-map.mmd` | Yes | Yes | `8eab481a` |
| `docs/architecture/ARC-006-capability-traceability-matrix.md` | Yes | Yes | `a841e9c6` |
| `docs/architecture/ARC-001-business-architecture-blueprint.md` | Yes | Yes | `6bdb82b4` |

The generator was not run against the working repository, and no output was copied into it. The clones were deleted after comparison.

"Same as committed" means the generator currently reproduces the committed generated views. It does **not** mean those views are correct: their stale content comes from the template and the hard-coded edges, and is listed in Addendum H (Tier 2).

### I.3 Validation result

| Point | Task 01 | Task 02 |
|---|---|---|
| Before AUTH-020 (commit `b807997`) | 87 / 87 PASS | 134 PASS / 3 FAIL |
| After AUTH-020, with this addendum (this run) | **87 checks — PASS=87 WARN=0 FAIL=0** | **137 checks — PASS=134 FAIL=3 (3 historical; none new)** |

**This is not a full validation pass.** The three historical failures remain (E.3; HRD-010 R-1). Failing checks in this run (verbatim):

```text
[FAIL] Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[FAIL] Task 01 artifacts unchanged since snapshot (README matches PCR-004 after-hash)             ['README.md', 'docs/business/BIZ-001-business-context-and-problem-statement.md', 'docs/business/BIZ-002-business-case-and-value-model.md', 'docs/business/BIZ-003-stakeholder-register.yaml', 'docs/business/BIZ-005-assumptions-constraints-and-risks.yaml', 'docs/business/BIZ-008-scope-and-boundaries.yaml', 'validation/task-01-completion-record.md', 'validation/task-01-validation-report.md']
[FAIL] Only PCR-004 is APPLIED; all other PCRs PROPOSED
```

---

## Addendum J — 2026-11-07: final validation evidence for the Task 02 close-out (HRD-011, AUTH-021)

This addendum is appended under GOV-001 AUTH-021. Everything above it, including Addenda B to I, is unchanged. The validators are the external version 1 scripts (`validate_task01.py` `9c4992e3a3284fd78f73f7d4d3ff855283eb3f825a17a8baa5adbf3aa2b85188`; `validate_task02.py` `2586d005edc6f34648d51a06f7213b20b6e160beee5b88288833cc77a505fd64`), run unchanged with `python -B -E -P <script> <repository>`.

### J.1 Results

| Point | Task 01 | Task 02 |
|---|---|---|
| Final read-only validation at commit `c271c12` (before AUTH-021) | 87 / 87 PASS | 134 PASS / 3 FAIL |
| After the AUTH-021 documentation update, with this addendum (this run) | **87 checks — PASS=87 WARN=0 FAIL=0** | **137 checks — PASS=134 FAIL=3 (3 historical; none new)** |

**Task 02 does not pass 137 / 137.** No new failure appeared in the final read-only validation or in this run.

### J.2 The three historical failures

| Validator rule (`validate_task02.py`) | Cause, from evidence |
|---|---|
| Line 358: "Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION" | DEC-001 is decided (HRD-002). DEC-002 to DEC-013 are open and ASM-001 is still pending external confirmation. |
| Line 369: "Task 01 artifacts unchanged since snapshot" | Eight files changed after the 2026-10-31 snapshot under approved PCRs. Each traces through recorded hashes from its snapshot value to its current value. |
| Line 371: "Only PCR-004 is APPLIED; all other PCRs PROPOSED" | 22 other PCRs are APPLIED. |

R-1 (HRD-010, option C) is decided but not implemented. Validator version 1 is unchanged, and the three failures are not suppressed.

Failing checks in this run (verbatim):

```text
[FAIL] Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[FAIL] Task 01 artifacts unchanged since snapshot (README matches PCR-004 after-hash)             ['README.md', 'docs/business/BIZ-001-business-context-and-problem-statement.md', 'docs/business/BIZ-002-business-case-and-value-model.md', 'docs/business/BIZ-003-stakeholder-register.yaml', 'docs/business/BIZ-005-assumptions-constraints-and-risks.yaml', 'docs/business/BIZ-008-scope-and-boundaries.yaml', 'validation/task-01-completion-record.md', 'validation/task-01-validation-report.md']
[FAIL] Only PCR-004 is APPLIED; all other PCRs PROPOSED
```

### J.3 Generator and template integrity

`tools/task-02/build_task02.py` (`ee4584cfafb08d0363f83a96493c7849b36f7fec089290bff1943f3ec8897056`) and `tools/task-02/templates/ARC-001.template.md` (`5cb6c0592ad6876d4f01f20b66e897fbaf7afbc426f796c232a28e121a26c1f1`) match their recorded hashes. Addendum I records that they reproduce the committed generated views exactly.

### J.4 What the validators do and do not show

The validators check structure, identifiers, references, counts and selected consistency rules. They do **not** verify architecture content, and they do not compare generated views with their sources. The generated-view limitations A-1 to A-4 and items E-1 and E-2 (completion record, Addendum J) are therefore outside what these results establish. A passing check is not human validation (README §3).

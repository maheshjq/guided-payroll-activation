# Task 01 — Validation Report

| Field | Value |
|---|---|
| Task | Task 01 — Business Problem, Intent and Value Model |
| Date | 2026-10-31 |
| Performed by | Claude Code (automated checks plus self-review). **No human review has been performed.** |
| Overall automated result | **87 / 87 checks PASS** (0 WARN, 0 FAIL) on the final run, which includes this report. §5 shows the 85-check run made before this report existed. |
| Overall content status | All artifacts remain **DRAFT**. Passing technical checks does not make content VALIDATED or APPROVED. |

---

## 1. Tooling used and limitations

| Tool | Available | Used for |
|---|---|---|
| Python 3.13.2 | Yes | Validation script |
| PyYAML 6.0.2 (`yaml.safe_load`) | Yes | YAML syntax and structure |
| Mermaid CLI (`mmdc`) / Mermaid JS parser | **No** | Not available, and not installed (installation needs approval) |
| Markdown linter | **No** | Replaced by scripted structural checks |
| Git | Yes (2.55.0) | Repository check only. No repository initialised. |

The validation script (`validate_task01.py`) was run from the session scratchpad so that no code entered the project (CON-007). Its checks are listed in §3 and its full output is in §5.

**Validator self-test.** To confirm the validator detects defects and does not just pass everything, it was run against a temporary scratch copy of the project with five seeded defects:

1. a reference to a non-existent objective ID;
2. a BP with no objective;
3. a Mermaid edge to an undefined node;
4. an unsupported regulatory claim ("required by law under GDPR"); and
5. KPI baselines marked ESTABLISHED.

It reported 8 FAILs, catching all five seeded defects plus their knock-on effects. The scratch copy was then deleted. The real project was not modified by this test.

---

## 2. Results by validation area

### 2.1 YAML syntax — PASS

All 5 YAML files parse with `yaml.safe_load`. `document.status` is an allowed value in every file.

The first run found a **real defect**: BIZ-004 line 14 began with a quoted word followed by plain text, which is invalid YAML. It was fixed and re-validated.

### 2.2 Mermaid diagram structure — PASS (structural only) — **LIMITATION**

The following were checked by script for both `.mmd` files:

- a valid `flowchart TD` header;
- `subgraph` / `end` balance (5/5 in each file);
- bracket and quote balance on every line;
- every edge endpoint is a defined node;
- every node carries a style class;
- no reserved `end` node ID; and
- each `.mmd` source is embedded **verbatim** in BIZ-006.

All edge labels were converted to the unambiguous `-->|label|` syntax after the first run showed hyphenated text labels were ambiguous.

**Not performed:** rendering, or parsing with the official Mermaid grammar. The diagrams have **not** been confirmed to render. To confirm, with approval, run:
`npx -p @mermaid-js/mermaid-cli mmdc -i docs/diagrams/<file>.mmd -o <file>.svg`, or paste the files into a Mermaid-capable viewer (e.g. a Markdown preview that supports Mermaid).

### 2.3 Markdown completeness — PASS

- Required sections are present in BIZ-001 (all 8 Stage 3 elements plus domain discovery), BIZ-002, BIZ-006 and README.
- There are no unfinished-work or filler-text placeholder markers.
- All code fences are balanced.

### 2.4 Identifier consistency — PASS

| Prefix | Count | Prefix | Count | Prefix | Count |
|---|---|---|---|---|---|
| BP | 8 | BO | 8 | KPI | 25 |
| STK | 20 | CAP | 13 (provisional) | JS | 13 |
| ACT | 13 | AI | 9 | BEN | 8 |
| HYP | 10 | ASM | 14 | CON | 9 |
| RSK | 17 | DEP | 8 | DEC | 13 |
| OQ | 16 | SCP-IN | 13 | SCP-OUT | 13 |
| AIB | 10 | | | | |

The checks confirmed that:

- no ID is defined twice;
- every ID sequence is contiguous;
- every ID referenced in any file (YAML, Markdown, Mermaid) has a definition; and
- every trace-chain ID (BP, BO, KPI, CAP, AI, BEN, HYP, JS) is referenced somewhere other than its definition.

### 2.5 Cross-document traceability — PASS

| Required rule (brief §6) | Result |
|---|---|
| Every business problem links to one or more objectives | PASS (8/8). BIZ-001 and BIZ-004 mappings are identical, and the BP↔BO links agree in both directions. |
| Every objective has a KPI or measurement approach | PASS (8/8). BO↔KPI links agree in both directions. All 25 KPIs carry the 10 required attributes. |
| Every proposed capability supports a business objective | PASS (13/13). Every CAP is also covered by an in-scope item. |
| Every AI opportunity addresses a defined business problem | PASS (9/9). Each also has risks, benefits and KPIs, and its stages match the activity assessment. |
| Every material risk has a control or mitigation | PASS (17/17), each with an owner. |
| Every assumption requiring validation is recorded | PASS (14/14) with a validation status. |
| Every major scope decision is documented | PASS (26 scope items), each with rationale and status. |
| BIZ-002 value chain covers every problem | PASS (8/8). |

### 2.6 Unsupported regulatory claims — PASS

An automated scan looked for named regulations, regulators or frameworks and for unqualified legal-obligation phrases. The deny-list includes data-protection, AML, payments and AI-specific regulation names, several national regulators, and phrases such as "required by law", "regulation requires" and "mandated by". It found **0 hits**.

The term `PENDING_EXTERNAL_CONFIRMATION` appears 43 times. Jurisdiction is an explicit open decision (DEC-001), and banking-practice statements are tagged `ILLUSTRATIVE`.

*Limitation:* a keyword scan cannot rule out every implied regulatory claim. Compliance review (STK-007) is still required.

### 2.7 AI controls and human oversight — PASS

- **Boundaries.** AIB-001 – AIB-010 cover:
  - no AI approval or decline;
  - activation only through the deterministic workflow;
  - human alert disposition;
  - confidence used only for routing;
  - least-privilege, audited access;
  - rule precedence over AI output;
  - logging of every AI contribution;
  - untrusted customer content; and
  - fallback without skipping controls, plus template-governed communications.
- **Opportunity documentation.** All 9 AI opportunities document human oversight, deterministic controls, auditability, failure modes and reliability requirements.
- **Rejected uses.** AI approval, AI activation and autonomous alert disposition are explicitly REJECTED. An ML-computed risk rating is DEFERRED.
- **Stage exclusions.** JS-12 (activation) has no AI. JS-11 uses AI only as a context summary.
- **HIGH-tier opportunities.** AI-004 and AI-007 state explicitly that a human decides. The wording was strengthened after the first run.

### 2.8 Visibility of outstanding items — PASS

All 13 open decisions, all 16 open questions and all 14 unvalidated assumptions are listed in `task-01-completion-record.md` §5.

---

## 3. Checks not performed

| Check | Reason |
|---|---|
| Mermaid rendering / official grammar parse | No Mermaid tooling installed. Installation needs approval. |
| Human content review (business, domain, compliance) | Outside the agent's authority. Required before any status change. |
| Verification of banking practices against a specific bank | No bank or jurisdiction specified (CON-001). |
| Spelling and style lint | No linter available. |

---

## 4. Self-review observations for human reviewers

1. **Current-state journey and HYP-001 – HYP-008 are generic.** They must be replaced with or confirmed by real bank walkthroughs and data (OQ-003).
2. **KPI-006 (STP rate)** deliberately excludes mandatory human approvals from "intervention", so that it never rewards bypassing controls. Reviewers should confirm this definition.
3. **CAP-013 (Decision Audit and Evidence)** was added beyond the indicative scope list in the brief. Sponsor confirmation is needed.
4. **Risk likelihood and impact ratings** in BIZ-005 are provisional, made without bank data and without the bank's risk methodology.
5. **AI-004 (screening alert evidence preparation)** is the most sensitive opportunity and should not proceed without DEC-006.

---

## 5. Final validator output (verbatim)

```text
[PASS] YAML parse BIZ-003-stakeholder-register.yaml
[PASS] YAML parse BIZ-004-business-objectives-and-kpi-catalogue.yaml
[PASS] YAML parse BIZ-005-assumptions-constraints-and-risks.yaml
[PASS] YAML parse BIZ-007-ai-opportunity-assessment.yaml
[PASS] YAML parse BIZ-008-scope-and-boundaries.yaml
[PASS] YAML file count = 5  found 5
[PASS] document.status allowed (BIZ-003 / BIZ-004 / BIZ-005 / BIZ-007 / BIZ-008)  DRAFT x5
[PASS] No duplicate ID definitions  {}
[PASS] ID sequences contiguous  {}
[PASS] Definition counts  ACT=13, AI=9, AIB=10, ASM=14, BEN=8, BO=8, BP=8, CAP=13, CON=9, DEC=13, DEP=8, HYP=10, JS=13, KPI=25, OQ=16, RSK=17, SCP-IN=13, SCP-OUT=13, STK=20
[PASS] All referenced IDs are defined  {}
[PASS] Every trace-chain ID (BP/BO/KPI/CAP/AI/BEN/HYP/JS) referenced beyond its definition  []
[PASS] BIZ-001 BP table == BIZ-004 BP trace  []
[PASS] BIZ-001 BP→BO mapping matches BIZ-004  []
[PASS] Every BP links to >=1 BO
[PASS] BP↔BO links bidirectionally consistent  []
[PASS] Every BO has >=1 KPI
[PASS] BO↔KPI links bidirectionally consistent  []
[PASS] Every KPI has all 10 required attributes  {}
[PASS] KPI status/frequency values within enumerations  []
[PASS] No invented baselines or approved targets  []
[PASS] Every CAP supports >=1 BO
[PASS] Every CAP is covered by an in-scope item  set()
[PASS] Every AI opportunity documents all 9 required attributes  {}
[PASS] Every AI opportunity addresses >=1 BP
[PASS] Every AI opportunity lists related risks
[PASS] Every AI opportunity links to a benefit and KPI
[PASS] AI journey stages consistent with activity assessment  []
[PASS] All 13 journey stages assessed (ACT)
[PASS] Activation stage JS-12 has no AI
[PASS] Every risk has mitigation and a defined owner
[PASS] Every assumption has a valid validation_status
[PASS] Every hypothesis has a valid validation_status
[PASS] Every open decision has an owner and status
[PASS] Every scope item has rationale and status
[PASS] AI benefits reference BIZ-002 benefits
[PASS] BIZ-002 value chain covers every BP  set()
[PASS] Every stakeholder related_objective defined
[PASS] Mermaid header current-state-journey.mmd  flowchart TD
[PASS] Mermaid subgraph/end balance current-state-journey.mmd  subgraph=5 end=5
[PASS] Mermaid bracket/quote balance current-state-journey.mmd  []
[PASS] Mermaid edges reference defined nodes current-state-journey.mmd  []
[PASS] Mermaid every node styled/classed current-state-journey.mmd  unclassed=[] unknown=[]
[PASS] Mermaid no reserved lowercase 'end' node id current-state-journey.mmd
[PASS] Mermaid source embedded verbatim in BIZ-006 (current-state-journey.mmd)
[PASS] Mermaid node count current-state-journey.mmd  nodes=24 subgraphs=5
[PASS] Mermaid header proposed-future-state-journey.mmd  flowchart TD
[PASS] Mermaid subgraph/end balance proposed-future-state-journey.mmd  subgraph=5 end=5
[PASS] Mermaid bracket/quote balance proposed-future-state-journey.mmd  []
[PASS] Mermaid edges reference defined nodes proposed-future-state-journey.mmd  []
[PASS] Mermaid every node styled/classed proposed-future-state-journey.mmd  unclassed=[] unknown=[]
[PASS] Mermaid no reserved lowercase 'end' node id proposed-future-state-journey.mmd
[PASS] Mermaid source embedded verbatim in BIZ-006 (proposed-future-state-journey.mmd)
[PASS] Mermaid node count proposed-future-state-journey.mmd  nodes=31 subgraphs=5
[PASS] Markdown required sections (BIZ-001, BIZ-002, BIZ-006, README)  []
[PASS] Markdown has no placeholder markers (all Markdown files)
[PASS] Markdown code fences balanced (all Markdown files)
[PASS] No named regulations or unqualified legal-requirement claims  []
[PASS] Jurisdiction-specific items flagged PENDING_EXTERNAL_CONFIRMATION  43 occurrences
[PASS] AI boundary covers 'approve' / 'activation' / 'disposition' / 'confidence' / 'least-privilege' / 'audit' / 'untrusted' / 'fall'
[PASS] AI approval/activation/alert-disposition explicitly rejected  ['AI-based approval or decline of applications', 'AI-initiated account creation or activation', 'Autonomous screening alert disposition']
[PASS] High impact-tier AI requires human decision
[PASS] All open decisions, questions and unvalidated assumptions listed in completion record  []

SUMMARY: 85 checks — PASS=85 WARN=0 FAIL=0
```

*Some repetitive per-file lines are condensed onto one line above (marked with "/" or "x5"). The check count and the result are unchanged.*

---

## Addendum A — 2026-11-02 Task 01 baseline update (PCR-010 – PCR-016, HRD-004)

> Everything above this addendum is the **original 2026-10-31 validation snapshot**. It has not been changed, and its results are historical. This addendum records validation of the 2026-11-02 controlled baseline update only. Passing automated checks does **not** make any content VALIDATED or APPROVED (README §3).

### A.1 Summary

| Item | Result |
|---|---|
| Existing Task 01 validator (`validate_task01.py`, run unchanged) | **87 / 87 PASS**, exit code 0 (verbatim output in A.3) |
| Supplementary update checks (`check_task01_update.py`) | Run made **before** this addendum was written: 63 PASS, 1 WARN, 3 FAIL. All 3 FAILs exist only because this addendum and its hash were not yet present. The final run after this addendum is reported in the evidence package to the reviewer (see A.4). |
| Existing Task 02 validator (`validate_task02.py`, run read-only, unchanged) | 133 / 137 PASS, **4 FAIL**. These are the same 4 checks reported after commit 3342890. They come from historical validation assumptions, not Task 01 content defects (HRD-004 R-1, DEFERRED). See A.5. |
| Human content review | Not performed. Required before any status change. |
| Regulatory review | Not performed. No regulatory instrument has been reviewed or validated, and no compliance claim is made. Keyword scans are supporting checks only, not proof of regulatory correctness. |

### A.2 Tooling and limitations

| Tool | Location | Note |
|---|---|---|
| `validate_task01.py` | Scratchpad of the 2026-10-31 session (`.../4552d70e-1972-4ab4-ac85-1229f959fef3/scratchpad/`), outside the repository | Run unchanged with the project root as its argument |
| `validate_task02.py` | Same location | Run read-only and unchanged (HRD-004 R-1) |
| `check_task01_update.py` | Scratchpad of the 2026-11-02 session (`.../a127adad-aabc-4501-94cd-29a9375df224/scratchpad/`), outside the repository | New supplementary checks for this update. Uses a pre-update copy of the repository and a pre-update SHA-256 manifest held in the same scratchpad. |

**Reproducibility limitation (HRD-004 R-2, DEFERRED).** All three scripts, the pre-update copy and the hash manifest live in temporary operating-system directories outside the repository. If those directories are cleaned up, these runs cannot be reproduced exactly. The before and after hashes recorded in GOV-002 remain verifiable against the Git history.

**Known residual outside the authorised scope.** BIZ-003 STK-020 `business_needs` still reads "Effective, evidenced controls (specific expectations depend on jurisdiction)." That field was not part of PCR-012, so it was not changed. It is reported as a WARN for a future PCR decision.

### A.3 Existing Task 01 validator output (verbatim)

Run after all content changes, immediately before this addendum was appended. A re-run with this addendum present gives the same 87 / 87 PASS. The only difference is a higher occurrence count on the jurisdiction-flag line, because this addendum itself uses that status term.

```text
[PASS] YAML parse BIZ-003-stakeholder-register.yaml
[PASS] YAML parse BIZ-004-business-objectives-and-kpi-catalogue.yaml
[PASS] YAML parse BIZ-005-assumptions-constraints-and-risks.yaml
[PASS] YAML parse BIZ-007-ai-opportunity-assessment.yaml
[PASS] YAML parse BIZ-008-scope-and-boundaries.yaml
[PASS] YAML file count = 5                                                                              found 5
[PASS] document.status allowed (BIZ-003-stakeholder-register.yaml)                                      DRAFT
[PASS] document.status allowed (BIZ-004-business-objectives-and-kpi-catalogue.yaml)                     DRAFT
[PASS] document.status allowed (BIZ-005-assumptions-constraints-and-risks.yaml)                         DRAFT
[PASS] document.status allowed (BIZ-007-ai-opportunity-assessment.yaml)                                 DRAFT
[PASS] document.status allowed (BIZ-008-scope-and-boundaries.yaml)                                      DRAFT
[PASS] No duplicate ID definitions                                                                      {}
[PASS] ID sequences contiguous                                                                          {}
[PASS] Definition counts                                                                                ACT=13, AI=9, AIB=10, ASM=14, BEN=8, BO=8, BP=8, CAP=13, CON=9, DEC=13, DEP=8, HYP=10, JS=13, KPI=25, OQ=17, RSK=17, SCP-IN=13, SCP-OUT=13, STK=20
[PASS] All referenced IDs are defined                                                                   {}
[PASS] Every trace-chain ID (BP/BO/KPI/CAP/AI/BEN/HYP/JS) referenced beyond its definition              []
[PASS] BIZ-001 BP table == BIZ-004 BP trace                                                             []
[PASS] BIZ-001 BP→BO mapping matches BIZ-004                                                            []
[PASS] Every BP links to >=1 BO
[PASS] BP↔BO links bidirectionally consistent                                                           []
[PASS] Every BO has >=1 KPI
[PASS] BO↔KPI links bidirectionally consistent                                                          []
[PASS] Every KPI has all 10 required attributes                                                         {}
[PASS] KPI status/frequency values within enumerations                                                  []
[PASS] No invented baselines or approved targets                                                        []
[PASS] Every CAP supports >=1 BO
[PASS] Every CAP is covered by an in-scope item                                                         set()
[PASS] Every AI opportunity documents all 9 required attributes                                         {}
[PASS] Every AI opportunity addresses >=1 BP
[PASS] Every AI opportunity lists related risks
[PASS] Every AI opportunity links to a benefit and KPI
[PASS] AI journey stages consistent with activity assessment                                            []
[PASS] All 13 journey stages assessed (ACT)
[PASS] Activation stage JS-12 has no AI
[PASS] Every risk has mitigation and a defined owner
[PASS] Every assumption has a valid validation_status
[PASS] Every hypothesis has a valid validation_status
[PASS] Every open decision has an owner and status
[PASS] Every scope item has rationale and status
[PASS] AI benefits reference BIZ-002 benefits
[PASS] BIZ-002 value chain covers every BP                                                              set()
[PASS] Every stakeholder related_objective defined
[PASS] Mermaid header current-state-journey.mmd                                                         flowchart TD
[PASS] Mermaid subgraph/end balance current-state-journey.mmd                                           subgraph=5 end=5
[PASS] Mermaid bracket/quote balance current-state-journey.mmd                                          []
[PASS] Mermaid edges reference defined nodes current-state-journey.mmd                                  []
[PASS] Mermaid every node styled/classed current-state-journey.mmd                                      unclassed=[] unknown=[]
[PASS] Mermaid no reserved lowercase 'end' node id current-state-journey.mmd
[PASS] Mermaid source embedded verbatim in BIZ-006 (current-state-journey.mmd)
[PASS] Mermaid node count current-state-journey.mmd                                                     nodes=24 subgraphs=5
[PASS] Mermaid header proposed-future-state-journey.mmd                                                 flowchart TD
[PASS] Mermaid subgraph/end balance proposed-future-state-journey.mmd                                   subgraph=5 end=5
[PASS] Mermaid bracket/quote balance proposed-future-state-journey.mmd                                  []
[PASS] Mermaid edges reference defined nodes proposed-future-state-journey.mmd                          []
[PASS] Mermaid every node styled/classed proposed-future-state-journey.mmd                              unclassed=[] unknown=[]
[PASS] Mermaid no reserved lowercase 'end' node id proposed-future-state-journey.mmd
[PASS] Mermaid source embedded verbatim in BIZ-006 (proposed-future-state-journey.mmd)
[PASS] Mermaid node count proposed-future-state-journey.mmd                                             nodes=31 subgraphs=5
[PASS] Markdown required sections BIZ-001-business-context-and-problem-statement.md                     []
[PASS] Markdown required sections BIZ-002-business-case-and-value-model.md                              []
[PASS] Markdown required sections BIZ-006-customer-onboarding-journey.md                                []
[PASS] Markdown required sections README.md                                                             []
[PASS] Markdown has no placeholder markers (x6): BIZ-001-business-context-and-problem-statement.md / BIZ-002-business-case-and-value-model.md / BIZ-006-customer-onboarding-journey.md / README.md / task-01-completion-record.md / task-01-validation-report.md
[PASS] Markdown code fences balanced BIZ-001-business-context-and-problem-statement.md
[PASS] Markdown code fences balanced BIZ-002-business-case-and-value-model.md
[PASS] Markdown code fences balanced BIZ-006-customer-onboarding-journey.md
[PASS] Markdown code fences balanced README.md
[PASS] Markdown code fences balanced task-01-completion-record.md
[PASS] Markdown code fences balanced task-01-validation-report.md
[PASS] No named regulations or unqualified legal-requirement claims                                     []
[PASS] Jurisdiction-specific items flagged PENDING_EXTERNAL_CONFIRMATION                                47 occurrences
[PASS] AI boundary covers 'approve'
[PASS] AI boundary covers 'activation'
[PASS] AI boundary covers 'disposition'
[PASS] AI boundary covers 'confidence'
[PASS] AI boundary covers 'least-privilege'
[PASS] AI boundary covers 'audit'
[PASS] AI boundary covers 'untrusted'
[PASS] AI boundary covers 'fall'
[PASS] AI approval/activation/alert-disposition explicitly rejected                                     ['AI-based approval or decline of applications', 'AI-initiated account creation or activation', 'Autonomous screening alert disposition']
[PASS] High impact-tier AI requires human decision
[PASS] All open decisions, questions and unvalidated assumptions listed in completion record            []

SUMMARY: 87 checks — PASS=87 WARN=0 FAIL=0
```

*Condensed lines (same convention as the 2026-10-31 report).* The six per-file lines of the validator's placeholder-marker check (validator section 6) are shown above as one line marked "(x6)". All six are PASS. Quoting their literal names inside this report would trip that same check, because the check names contain the marker words it scans for. Every other line is verbatim. The check count and result are unchanged.

### A.4 Supplementary checks (verbatim; run before this addendum was written)

The checks cover:

- file integrity against the pre-update manifest (only authorised files changed; BIZ-004, BIZ-006, BIZ-007, diagrams, Task 02 architecture and validation files unchanged);
- GOV-002 hash evidence;
- preservation of earlier HRD and PCR records;
- register state (DEC-001 DECIDED; DEC-002 – DEC-013 OPEN; OQ-002 and OQ-017 open; ASM-001 pending);
- history fields equal to the exact previous text;
- unchanged traceability (stakeholders, RACI, scope items, CAPs, AIB-001 – AIB-010);
- project-context consistency;
- keyword scans for outdated wording, named banks, LCB/LSB selection and compliance claims;
- Markdown structure;
- preservation of the original validation records.

```text
[PASS] No files added or removed
[PASS] Only authorised target files changed
[FAIL] Every authorised target file changed                                                                ['validation/task-01-validation-report.md']
[PASS] Protected unchanged: BIZ-004, BIZ-006, BIZ-007 (3 files)
[PASS] Protected unchanged: docs/architecture/* (8 files)
[PASS] Protected unchanged: docs/diagrams/* (12 files)
[PASS] Protected unchanged: Task 02 validation files (2 files)
[PASS] PCR-010 APPLIED; before = pre-update hash; after = current hash
[PASS] PCR-011 APPLIED; before = pre-update hash; after = current hash
[PASS] PCR-012 APPLIED; before = pre-update hash; after = current hash
[PASS] PCR-013 APPLIED; before = pre-update hash; after = current hash
[PASS] PCR-014 APPLIED; before = pre-update hash; after = current hash
[FAIL] PCR-015 APPLIED; before = pre-update hash; after = current hash
[PASS] PCR-016 APPLIED; before = pre-update hash; after = current hash
[PASS] PCR-017 REJECTED with reason (HRD-004)
[PASS] PCR-001 – PCR-009 unchanged
[PASS] HRD-001 – HRD-003 unchanged; HRD-004 added
[PASS] GOV-001 authorisations, baseline register and integrity snapshot unchanged
[PASS] HRD-004 records all 8 PCR decisions
[PASS] DEC-001 DECIDED; DEC-002 – DEC-013 still OPEN
[PASS] No new open-decision identifier beyond DEC-013 created
[PASS] OQ-002 open (no status/answer), blocks approval
[PASS] OQ-017 open (no status/answer), blocks approval, names LCB and LSB
[PASS] OQ-001 – OQ-016 sequence intact + OQ-017
[PASS] ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[PASS] History exact: ASM-013 statement
[PASS] History exact: CON-001 statement and source
[PASS] History exact: RSK-005 description and mitigation item
[PASS] History exact: DEP-006 needed_for
[PASS] History exact: STK-020 role
[PASS] BIZ-005: all other items unchanged (incl. hypotheses, DEC-002..013)
[PASS] RSK-005 other mitigation items, ratings, owner unchanged
[PASS] BIZ-003: all stakeholders unchanged except STK-020 role/note/history
[PASS] BIZ-003: STK-020 keeps EXTERNAL, NONE, BO-007, influence/interest
[PASS] BIZ-003: RACI and classification values unchanged
[PASS] BIZ-008: only project_context added
[PASS] AIB-001 – AIB-010 unchanged
[PASS] BIZ-008 scope items and CAP traceability unchanged
[PASS] BIZ-008 project_context: segment provisional; bank and licence unresolved
[PASS] Sri Lanka + CBSL stated: BIZ-001-business-context-and-problem-statement.md
[PASS] Sri Lanka + CBSL stated: BIZ-003-stakeholder-register.yaml
[PASS] Sri Lanka + CBSL stated: BIZ-005-assumptions-constraints-and-risks.yaml
[PASS] Sri Lanka + CBSL stated: BIZ-008-scope-and-boundaries.yaml
[PASS] Sri Lanka + CBSL stated: README.md
[PASS] Sri Lanka + CBSL stated: CLAUDE.md
[PASS] Generic licensed banking institution stated: BIZ-001-business-context-and-problem-statement.md
[PASS] Generic licensed banking institution stated: BIZ-005-assumptions-constraints-and-risks.yaml
[PASS] Generic licensed banking institution stated: BIZ-008-scope-and-boundaries.yaml
[PASS] Generic licensed banking institution stated: README.md
[PASS] Generic licensed banking institution stated: CLAUDE.md
[PASS] Licence category shown unresolved (OQ-017): BIZ-001-business-context-and-problem-statement.md
[PASS] Licence category shown unresolved (OQ-017): BIZ-008-scope-and-boundaries.yaml
[PASS] Licence category shown unresolved (OQ-017): README.md
[PASS] Licence category shown unresolved (OQ-017): CLAUDE.md
[PASS] No outdated 'jurisdiction undetermined' wording in authorised edit scope (history fields excluded)
[WARN] Residual outside authorised scope: BIZ-003 STK-020 business_needs 'depend on jurisdiction'          outside PCR-012 scope; not changed
[PASS] No specific bank named (supporting keyword scan)
[PASS] LCB and LSB always appear together (neither selected)
[PASS] No compliance claims (supporting keyword scan, not proof)
[PASS] Markdown fences balanced, tables consistent: README.md
[PASS] Markdown fences balanced, tables consistent: CLAUDE.md
[PASS] Markdown fences balanced, tables consistent: BIZ-001-business-context-and-problem-statement.md
[PASS] Markdown fences balanced, tables consistent: BIZ-002-business-case-and-value-model.md
[PASS] Markdown fences balanced, tables consistent: task-01-completion-record.md
[PASS] Markdown fences balanced, tables consistent: task-01-validation-report.md
[PASS] Original content is unchanged prefix + dated addendum: task-01-completion-record.md
[FAIL] Original content is unchanged prefix + dated addendum: task-01-validation-report.md

SUMMARY: 67 checks - PASS=63 WARN=1 FAIL=3
```

### A.5 Existing Task 02 validator (read-only; reported separately)

Run immediately before this addendum was appended. Result: 133 PASS lines. Non-PASS output, verbatim (lines truncated by the validator's own formatting are as printed). A re-run with this addendum present gives the same 4 FAILs. The only difference is that the changed-file list in the snapshot check also names this report.

```text
[FAIL] Task 01 open decisions still OPEN; ASM-001 still PENDING_EXTERNAL_CONFIRMATION
[FAIL] Task 01 artifacts unchanged since snapshot (README matches PCR-004 after-hash)             ['README.md', 'docs/business/BIZ-001-business-context-and-problem-statement.md', 'docs/business/BIZ-002-business-case-and-value-model.md', 'docs/business/BIZ-003-stakeholder-register.yaml', 'docs/business/BIZ-005-assumptions-constraints-and-risks.yaml', 'docs/business/BIZ-008-scope-and-boundaries.yaml', 'validation/task-01-completion-record.md']
[FAIL] Only PCR-004 is APPLIED; all other PCRs PROPOSED
[FAIL] All Task 02 items, inherited open items and PCRs listed in completion record               ['PCR-007', 'PCR-008', 'PCR-009', 'PCR-010', 'PCR-011', 'PCR-012', 'PCR-013', 'PCR-014', 'PCR-015', 'PCR-016', 'PCR-017']

SUMMARY: 137 checks — PASS=133 FAIL=4
```

Interpretation:

- These are the same 4 checks that failed after commit 3342890. Each one asserts a state that was true when Task 02 completed on 2026-10-31: DEC-001 OPEN, Task 01 files unchanged since the snapshot, only PCR-004 applied, and all PCRs listed in the Task 02 completion record.
- The approved PCR-007 – PCR-016 changes intentionally invalidate those assumptions. Their file lists now include the files changed in this update.
- No Task 02 artifact, validation file or validator was modified (HRD-004 R-1, R-6).
- During this update, a fifth Task 02 failure appeared briefly. Draft HRD-004 and PCR-012 wording mentioned two identifiers that do not exist, which the Task 02 identifier check flagged. The wording was corrected before this addendum was written, and the result above reflects the corrected files.

---

## Addendum B — 2026-11-07 validation of Task 01 artifact updates (AUTH-018)

> Everything above this addendum, including Addendum A, is unchanged. Passing automated checks does **not** make any content VALIDATED or APPROVED (README §3).

### B.1 Summary

| Item | Result |
|---|---|
| Changes covered | BIZ-008 (PCR-001, PCR-006) and BIZ-005 (PCR-003, PCR-032); see the Task 01 completion record, Addendum B |
| Existing Task 01 validator (`validate_task01.py`, SHA-256 `9c4992e3a3284fd78f73f7d4d3ff855283eb3f825a17a8baa5adbf3aa2b85188`, run unchanged) | **87 checks — PASS=87 WARN=0 FAIL=0** (final run, with this addendum present) |
| Interim result | During implementation the Task 01 validator reported **86 / 87**: "All referenced IDs are defined" failed because the first wording of the PCR-003 note in BIZ-005 listed Task 02 identifiers, which this validator does not know. The wording was replaced, with the owner's approval, by an identifier-free note before any commit, and the check passed again. |
| Existing Task 02 validator | Reported in the Task 02 validation report, Addendum H |
| Human content review | Not performed |
| Regulatory review | Not performed. No regulatory instrument has been reviewed, and no compliance claim is made. |

### B.2 Limitations

- The validator was not modified (GOV-001 HRD-010 R-1: version 1 is kept frozen).
- The Task 01 integrity snapshot in GOV-001 is historical and was not changed. The current hashes of BIZ-005 and BIZ-008 are recorded in GOV-002 for each PCR.

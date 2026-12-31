# Task 02 — Execution and Completion Record

| Field | Value |
|---|---|
| Task | Task 02 — Business Architecture and Capability Modelling |
| Project | AI-Native Customer Onboarding Application |
| Authorisation | AUTH-001 (GOV-001), 2026-10-31 |
| Source of truth | Task 01 working baseline: BIZ-001, BIZ-007, BIZ-008 (HRD-001) |
| Record status | COMPLETED — READY FOR HUMAN REVIEW (not approved) |
| Executed | 2026-10-31 by Claude Code (AI-assisted). No human review of Task 02 has taken place. |
| Validation evidence | `validation/task-02-validation-report.md` |

> **Approval gate.** All Task 02 artifacts are DRAFT, and all ownership is PROPOSED. Task 03 has **not** been started and must not start without explicit human approval.

---

## 1. Execution log

| # | Step | Status | Output |
|---|---|---|---|
| 0 | Workspace re-verification; Task 01 hash snapshot; Task 01 regression check (87/87 PASS) | COMPLETED | GOV-001 `task01_integrity_snapshot` |
| 1 | Record the Task 01 review decision and Task 02 authorisation | COMPLETED | GOV-001 (HRD-001, AUTH-001, baseline register) |
| 2 | Identify and structure business capabilities | COMPLETED | ARC-002 (10 L1, 40 L2, 9 external) |
| 3 | Hierarchical capability map | COMPLETED | ARC-002, `business-capability-map.mmd` |
| 4 | Customer onboarding value stream | COMPLETED | ARC-003, `onboarding-value-stream.mmd` |
| 5 | Map capabilities to Task 01 objectives and problems | COMPLETED | ARC-002 fields; ARC-006 matrices |
| 6 | Stakeholders, ownership and accountability | COMPLETED (proposed) | ARC-004 (RACI, L2 owners, 13 decision rights) |
| 7 | Capability relationships and dependencies | COMPLETED | ARC-005 (81 relationships, 22 information concepts), `capability-dependency-map.mmd` |
| 8 | Business architecture blueprint | COMPLETED | ARC-001, `business-architecture-blueprint.mmd` |
| 9 | Separate capabilities, processes, solution capabilities and technical components | COMPLETED | ARC-007 (19 processes, 19 solution candidates, 0 technical components) |
| 10 | Maintain traceability to Task 01; record proposed changes | COMPLETED | ARC-006; GOV-002 (6 changes) |
| 11 | Validate structured outputs; report unresolved assumptions | COMPLETED | Validation report; ARC-008 |

## 2. Deliverables

| Artifact | Path | Status |
|---|---|---|
| Business architecture blueprint | `docs/architecture/ARC-001-business-architecture-blueprint.md` | DRAFT |
| Business capability map | `docs/architecture/ARC-002-business-capability-map.yaml` | DRAFT |
| Customer onboarding value stream | `docs/architecture/ARC-003-customer-onboarding-value-stream.yaml` | DRAFT |
| Ownership, accountability and decision rights | `docs/architecture/ARC-004-capability-ownership-and-accountability.yaml` | DRAFT (ownership PROPOSED) |
| Relationships, dependencies and information concepts | `docs/architecture/ARC-005-capability-relationships-and-dependencies.yaml` | DRAFT |
| Traceability matrix (generated) | `docs/architecture/ARC-006-capability-traceability-matrix.md` | DRAFT |
| Architecture layer separation | `docs/architecture/ARC-007-architecture-layer-separation.yaml` | DRAFT |
| Task 02 assumptions, decisions, questions and risks | `docs/architecture/ARC-008-task-02-assumptions-decisions-and-risks.yaml` | DRAFT |
| Decision and baseline log | `docs/governance/GOV-001-decision-and-baseline-log.yaml` | DRAFT |
| Proposed change register | `docs/governance/GOV-002-proposed-change-register.yaml` | DRAFT |
| Capability map diagram (generated) | `docs/diagrams/business-capability-map.mmd` | DRAFT |
| Value stream diagram (generated) | `docs/diagrams/onboarding-value-stream.mmd` | DRAFT |
| Dependency map diagram (generated) | `docs/diagrams/capability-dependency-map.mmd` | DRAFT |
| Blueprint diagram | `docs/diagrams/business-architecture-blueprint.mmd` | DRAFT |
| Validation report | `validation/task-02-validation-report.md` | Final for this execution |
| This record | `validation/task-02-completion-record.md` | Final for this execution |

ARC-006, ARC-001 and three of the four diagrams are **generated** from the YAML by a build script kept in the session scratchpad. This prevents drift between views. The YAML files are authoritative.

## 3. Task 02 requirements status

| # | Requirement | Status | Evidence |
|---|---|---|---|
| 1 | Identify and structure business capabilities | MET | ARC-002 |
| 2 | Hierarchical business capability map | MET (L1/L2; L3 deferred, ASM-103) | ARC-002, ARC-001 §5 |
| 3 | Customer onboarding value stream | MET | ARC-003, ARC-001 §6 |
| 4 | Map capabilities to Task 01 objectives and problems | MET; 8/8 objectives and 8/8 problems covered | ARC-006 §1, §2 |
| 5 | Stakeholders, ownership and accountability | MET (proposed; DEC-101) | ARC-004 |
| 6 | Capability relationships and dependencies | MET | ARC-005, ARC-001 §8 |
| 7 | Business architecture blueprint | MET | ARC-001 |
| 8 | Traceability to Task 01 | MET | ARC-006; validation checks |
| 9 | Validate structured outputs; report unresolved assumptions | MET; no Mermaid renderer available | Validation report; §5 below |
| 10 | Completion and validation report | MET | This record; validation report |
| — | Keep business capabilities, processes, solution capabilities and technical components distinct | MET | ARC-007; technology-neutrality scan |
| — | Keep provisional assumptions provisional | MET | Automated check; ARC-001 header note |
| — | Change Task 01 artifacts only through recorded proposals | MET | GOV-002. Only PCR-004 (README, navigation-only) applied; hash-verified. |
| — | Do not start Task 03 | MET | — |

## 4. Proposed changes to Task 01 artifacts (GOV-002)

| ID | Target | Status | Summary |
|---|---|---|---|
| PCR-001 | BIZ-008 | PROPOSED | Point provisional CAP-xxx to the ARC-002 crosswalk |
| PCR-002 | BIZ-008 | PROPOSED | Add in-scope items for the five new capabilities (decision DEC-102) |
| PCR-003 | BIZ-005 | PROPOSED | Merge or cross-reference the ARC-008 register |
| PCR-004 | README | **APPLIED** | Navigation-only update; before and after hashes recorded |
| PCR-005 | BIZ-007 | PROPOSED | AI-008 also traces to CAP-002 |
| PCR-006 | BIZ-008 | PROPOSED | CAP-003 should also support BO-001 |

## 5. Unresolved items

### 5.1 Raised in Task 02 (ARC-008)

| ID | Item | Owner | Status |
|---|---|---|---|
| ASM-101 | BIZ-003 roles are representative enough for proposed ownership | STK-001 | NOT_VALIDATED |
| ASM-102 | Map scoped to onboarding; enterprise capabilities consumed as XC-01 – XC-09 | STK-014 | NOT_VALIDATED |
| ASM-103 | L1/L2 is sufficient; L3 needs real process knowledge | STK-002 | NOT_VALIDATED |
| ASM-104 | One value stream for all channels | STK-002 | NOT_VALIDATED |
| ASM-105 | Some consent and disclosure capability is needed in any jurisdiction | STK-007 | PENDING_EXTERNAL_CONFIRMATION |
| ASM-106 | Deposit-only product scope does not change the capability structure | STK-015 | NOT_VALIDATED |
| DEC-101 | Confirm capability owners | STK-001 | OPEN |
| DEC-102 | Confirm the five new capabilities in scope | STK-001 | OPEN |
| DEC-103 | Ownership of policy and rule management | STK-007 | OPEN |
| DEC-104 | Split of AI-oversight accountability | STK-010 | OPEN |
| DEC-105 | Strategic classification of capabilities | STK-001 | OPEN |
| OQ-101 | Is there an enterprise capability model to align with? | STK-014 | OPEN |
| OQ-102 | Current capability existence and maturity | STK-002, STK-006 | OPEN |
| OQ-103 | Organisational units performing each capability | STK-002 | OPEN |
| RSK-101 | Divergence from the enterprise capability model | STK-014 | OPEN |
| RSK-102 | Ownership ambiguity for governing capabilities | STK-001 | OPEN |
| RSK-103 | Solution candidates mistaken for design decisions | STK-014 | OPEN |

### 5.2 Inherited from Task 01 (statuses unchanged)

DEC-001 and OQ-002 (jurisdiction and regulatory obligations) · DEC-002, DEC-003, DEC-004 (segment, products, channels: provisional) · DEC-005 (approval matrix) · DEC-006, DEC-007, OQ-006 (AI risk classification and governance) · DEC-009 (KPI baselines and targets) · DEC-010 (risk methodology ownership) · DEC-012 (conditional activation) · DEC-013, OQ-001, OQ-005 (sponsor and approval authority) · OQ-003 (real current-state process) · OQ-008, OQ-012 (operational data and financial parameters).

## 6. Observations for reviewers

1. **Accountability concentration.** STK-002 (Business Owner) is proposed as accountable for 25 of 40 L2 capabilities. Consider delegating some of these when resolving DEC-101.
2. **Five new capabilities** (BC-01.04, BC-10.01, BC-10.03, BC-10.04, BC-10.05) were found necessary to realise Task 01 intents and controls. They are pending scope confirmation and are not silently added to BIZ-008.
3. **Two governing capabilities lack confirmed owners.** BC-10.01 governs 8 capabilities and BC-10.03 governs 11. Resolving DEC-103 and DEC-104 is the most important pre-condition for later solution modelling.
4. **Gap found by validation.** The routing capabilities (BC-09.01, BC-05.02) were initially missing GOVERNED_BY links to rule management. They were added as REL-080 and REL-081.
5. **Two Task 01 inconsistencies were found** and recorded as proposals, not fixed silently: PCR-005 and PCR-006.

## 7. Readiness recommendation

**Task 02 is ready for human review.**

**Recommended before any Task 03:**
1. Accept, amend or reject PCR-001 – PCR-006.
2. Decide DEC-102 (the new capabilities) or accept them as provisional.
3. Give an interim position on DEC-103 and DEC-104.

All Task 01 provisional assumptions remain provisional.

**Status: STOPPED. Awaiting human review and approval of Task 02. Task 03 has not been started.**

---

## Addendum B — 2026-11-05: Task 02 remediation under HRD-005 and AUTH-002

This addendum is appended under GOV-002 PCR-028. Everything above it is the unchanged 2026-10-31 record. Its statements (for example §5.2, "statuses unchanged") describe the position on that date.

| Field | Value |
|---|---|
| Review | Read-only Task 02 review by Claude Code (2026-11-05), considered by the human reviewer. The review report is not stored in the repository. |
| Human decisions | GOV-001 **HRD-005** (2026-11-05) |
| Authorisation | GOV-001 **AUTH-002**: Task 02 remediation only |
| Record status | REMEDIATION APPLIED WITHIN AUTH-002 LIMITS. Partially complete: generated artifacts were not updated. Task 02 is **not approved**, and all Task 02 artifacts remain DRAFT. |

### B.1 Files changed

| File | PCRs | Generated? |
|---|---|---|
| `docs/architecture/ARC-002-business-capability-map.yaml` | PCR-018, PCR-022, PCR-027 (part b) | No |
| `docs/architecture/ARC-003-customer-onboarding-value-stream.yaml` | PCR-020, PCR-024 | No |
| `docs/architecture/ARC-004-capability-ownership-and-accountability.yaml` | PCR-020, PCR-025, PCR-027 (part a) | No |
| `docs/architecture/ARC-005-capability-relationships-and-dependencies.yaml` | PCR-021, PCR-022 | No |
| `docs/architecture/ARC-007-architecture-layer-separation.yaml` | PCR-019 | No |
| `docs/architecture/ARC-008-task-02-assumptions-decisions-and-risks.yaml` | PCR-018, PCR-023 | No |
| `docs/governance/GOV-001-decision-and-baseline-log.yaml` | HRD-005, AUTH-002 added | No |
| `docs/governance/GOV-002-proposed-change-register.yaml` | PCR-018 to PCR-029 added | No |
| `validation/task-02-validation-report.md`, this record | PCR-028 (addenda only) | No |

Before and after SHA-256 hashes are recorded in GOV-002. **Not changed:** ARC-001, ARC-006, all Mermaid sources and SVGs, the external template, build and validator scripts, and all Task 01 artifacts.

### B.2 Proposed change status (GOV-002, as of this addendum)

| PCR | Target | Status | Note |
|---|---|---|---|
| PCR-001 | BIZ-008 | PROPOSED | Unchanged since 2026-10-31 |
| PCR-002 | BIZ-008 | PROPOSED | Unchanged; linked to DEC-102 |
| PCR-003 | BIZ-005 | PROPOSED | Unchanged |
| PCR-004 | README | APPLIED | 2026-10-31 |
| PCR-005 | BIZ-007 | PROPOSED | Unchanged |
| PCR-006 | BIZ-008 | PROPOSED | Unchanged |
| PCR-007, PCR-008, PCR-009 | BIZ-005, README / CLAUDE.md, BIZ-001 | APPLIED | HRD-003 |
| PCR-010 to PCR-016 | Task 01 baseline update | APPLIED | HRD-004 (individually: PCR-010, PCR-011, PCR-012, PCR-013, PCR-014, PCR-015, PCR-016) |
| PCR-017 | BIZ-006 | REJECTED | HRD-004 |
| PCR-018 | ARC-008, ARC-002 | ACCEPTED: partially applied | ARC-001 still carries the earlier wording (pending generator recovery) |
| PCR-019 | ARC-007 | ACCEPTED: partially applied | ARC-001 §3 "many-to-many" sentence pending |
| PCR-020 | ARC-004, ARC-003 | APPLIED | Control-point lists kept for validator compatibility |
| PCR-021 | BAP-06 (ARC-001), ARC-005 | ACCEPTED: **blocked** for BAP-06 | Only the supporting ARC-005 note is applied |
| PCR-022 | ARC-002, ARC-005 | ACCEPTED: partially applied | REL-082 added; ARC-001 counts and dependency diagram are stale |
| PCR-023 | ARC-008 | APPLIED | DEC-005 stays OPEN |
| PCR-024 | ARC-003 | ACCEPTED: partially applied | Withdrawal end state added; return path and referral are open; diagrams deferred |
| PCR-025 | ARC-004 | ACCEPTED: partially applied | ARC-001 §5.1 summary pending |
| PCR-026 | ARC-007 | PROPOSED (deferred, HRD-005) | Not implemented |
| PCR-027 | ARC-004, ARC-002 | APPLIED for parts (a) and (b) | Parts (c) and (d) deferred (HRD-005), not applied |
| PCR-028 | Task 02 validation records | APPLIED on completion of these addenda | |
| PCR-029 | BIZ-003 | PROPOSED (deferred, HRD-005) | Task 01; not modified |

### B.3 Pending generator and template recovery (needs separate authorisation)

ARC-001, ARC-006 and three diagrams are generated by `build_task02.py`, and ARC-001 comes from `ARC-001.template.md`. Both files are outside the repository (HRD-004 R-2). AUTH-002 excludes editing, recovering or regenerating them, so the following corrections are recorded, not applied. Full details are in the `pending_generator_recovery` entries in GOV-002.

1. ARC-001 BAP-08, §5.2 BC-01.04 row, §11 and header: Task 01 alignment (PCR-018).
2. ARC-001 §3: unsupported "many-to-many" sentence (PCR-019).
3. ARC-001 BAP-06: narrowing to the decisions with a modelled recording path (PCR-021).
4. ARC-001 §8 (82 relationships; "govern 9 and 11") and `capability-dependency-map.mmd` with its SVG (PCR-022).
5. `onboarding-value-stream.mmd`, `business-architecture-blueprint.mmd`, their SVGs and the copies embedded in ARC-001 (PCR-024).
6. ARC-001 §5.1 L1 summary, which understates the L2 accountable roles (PCR-025).
7. ARC-006 needs regeneration after items 1 to 6. Its header date and version are hard-coded in the build script.

Until this recovery is done, Task 02 is **not fully aligned**: ARC-001 and the diagrams disagree with the YAML sources on the points above.

### B.4 Inherited open items: current position

- **DEC-001:** DECIDED: Sri Lanka, primary regulator CBSL (HRD-002). Shown in ARC-008 for history.
- **OQ-002:** OPEN: applicable Sri Lankan obligations. No instrument has been reviewed, and no compliance claim is made.
- **OQ-017:** OPEN: licence category, LCB or LSB, not selected. Now listed as an inherited open item in ARC-008.
- All other Task 01 items listed in §5.2 above, and all Task 02 items in §5.1 (DEC-101 to DEC-105, OQ-101 to OQ-103, ASM-101 to ASM-106, RSK-101 to RSK-103), keep their recorded statuses. ASM-105 was restated for the Sri Lankan context and remains PENDING_EXTERNAL_CONFIRMATION.

### B.5 Open human decisions raised or confirmed by the remediation

- Where exceptions return after resolution: ARC-003 and the BIZ-006 future-state journey differ (PCR-024).
- Where a VS-06 "refer" outcome goes: not defined anywhere (PCR-024; related to DEC-005).
- Whether to authorise generator and template recovery (B.3).
- Deferred: PCR-026, PCR-027 parts (c) and (d), PCR-029.
- Still open: DEC-005, DEC-012, DEC-101 to DEC-105, OQ-002, OQ-017.

### B.6 Validation

See `validation/task-02-validation-report.md`, Addendum B. Summary: the Task 02 validator does **not** fully pass. The Task 01 validator passes.

**Status: STOPPED. Awaiting human review of the Task 02 remediation. Task 02 is not approved. Task 03 has not been started.**

---

## Addendum C — 2026-11-05: business-process decisions and PCR-030 (HRD-006, AUTH-003)

This addendum is appended under GOV-002 PCR-030. Everything above it, including Addendum B, is unchanged.

| Field | Value |
|---|---|
| Human decisions | GOV-001 **HRD-006** (2026-11-05). Decision A: exception return path = **ROUTING**. Decision B: referral destination = **OPEN for all referral types**. |
| Authorisation | GOV-001 **AUTH-003**: HRD-006 recording and the constrained PCR-030 remediation only |
| Change | GOV-002 **PCR-030** |
| Record status | PCR-030 APPLIED. Task 02 is **not approved**, and all Task 02 artifacts remain DRAFT. |

### C.1 Changes applied

| File | Change |
|---|---|
| `docs/architecture/ARC-003-customer-onboarding-value-stream.yaml` | VS-05 exit criteria now say the application "returns to a routing point before proceeding to the appropriate next stage. Routing criteria are not defined." Referral wording was removed from the VS-05 header note, description and entry criteria, and replaced with "Whether and where any referral is handled remains open under OQ-104." The open-points note was updated (ROUTING confirmed; referral destinations open for all types; candidate destination list removed). The previous wording is kept in a history entry and in the note. No stage was added, and the exception and information-gap scope is unchanged. |
| `docs/architecture/ARC-008-task-02-assumptions-decisions-and-risks.yaml` | Added **OQ-104**: what the receiving destination and accountable role or function should be for each referral type (VS-06 / DR-01 refer outcomes, identity-provider referrals, and any other referral type). `directed_to` is intentionally empty, and `blocks_approval` is recorded as unresolved (null with a note), not as false. |
| `docs/governance/GOV-001-decision-and-baseline-log.yaml` | HRD-006 and AUTH-003 added |
| `docs/governance/GOV-002-proposed-change-register.yaml` | PCR-030 added. PCR-024 reviewer note updated to reference HRD-006 (status unchanged, ACCEPTED). |
| `validation/task-02-validation-report.md`, this record | Addendum C |

Hashes are in GOV-002 PCR-030. **Not changed:** BIZ-001, BIZ-004, BIZ-006, BIZ-007 and all other Task 01 artifacts; ARC-001, ARC-002, ARC-004, ARC-005, ARC-006 and ARC-007; all Mermaid sources and SVGs; generator scripts and template; validator scripts.

### C.2 Proposed change status update

| PCR | Status | Note |
|---|---|---|
| PCR-024 | ACCEPTED (partially applied), unchanged | The diagram corrections now mean: show the routing direction and no referral path. They are still deferred. |
| PCR-030 | APPLIED | This addendum |

All other PCRs are as recorded in Addendum B.

### C.3 Open items after HRD-006

- **OQ-104 (new, OPEN):** receiving destination and accountable role or function for every referral type. No owner is assigned, and whether it blocks approval is undetermined. Existing human-review requirements (for example JS-06 in BIZ-006, ACT-06 in BIZ-007) remain in force and do not establish a destination.
- **Routing detail (unresolved within HRD-006 Decision A):** routing criteria, routing ownership, re-verification requirements, rule-based versus human-judgement routing, and retry and loop limits.
- Unchanged: OQ-002, OQ-017, DEC-005, DEC-012, DEC-101 to DEC-105, OQ-101 to OQ-103 and the other items in §5 and Addendum B.

### C.4 Remaining Task 02 work (not authorised in this stage)

1. Generator and template recovery and regeneration (Addendum B, section B.3). Tier 1, unmodified regeneration, is expected to reconcile the PCR-022 views. Tier 2, template and build-script changes, covers PCR-018, PCR-019, PCR-021, PCR-024 (now including the routing direction and no referral path) and PCR-025.
2. Rendering the affected SVGs (needs separate approval).
3. Possible future recommendations, not part of PCR-030: BIZ-006 JS-10 ("Resolve mismatches, missing items, referrals") would need a separate Task 01 PCR if it is to be made neutral on referral destinations. ARC-007 PRC-05 ("act on results and referrals") and BIZ-001 JS-10 (current-state description) were left unchanged pending human confirmation.
4. The human decisions above, then Task 02 approval.

**Status: STOPPED. Awaiting human review. Task 02 is not approved. Task 03 has not been started.**

---

## Addendum D — 2026-11-05: Tier 1 generated-view reconciliation (PCR-022)

This addendum records the Tier 1 work approved by the project reviewer: dry run, application of the generated files, SVG render and this addendum. Everything above it, including Addenda B and C, is unchanged. No HRD or AUTH entry was created for Tier 1, because none was authorised. The approval is recorded in GOV-002 PCR-022.

| Field | Value |
|---|---|
| Change | GOV-002 **PCR-022**, now **APPLIED** |
| Method | Unmodified `build_task02.py` with `ARC-001.template.md`, run against a disposable copy of the working tree. Both are still outside the repository; HRD-004 R-2 is unchanged. |
| Record status | Task 02 is **not approved**, and all Task 02 artifacts remain DRAFT. |

### D.1 Source materials (unchanged, verified by full SHA-256)

| File | SHA-256 |
|---|---|
| `build_task02.py` | `ee4584cfafb08d0363f83a96493c7849b36f7fec089290bff1943f3ec8897056` |
| `ARC-001.template.md` | `5cb6c0592ad6876d4f01f20b66e897fbaf7afbc426f796c232a28e121a26c1f1` |

### D.2 Files changed in the repository

| File | Before | After | How |
|---|---|---|---|
| `docs/architecture/ARC-001-business-architecture-blueprint.md` | `59421097528f6a5908a38f1127eaffb8e61f47434f224c3df899fdc2dab4afef` | `6bdb82b486f9c34d39dd830fbfc609ed83f6cb592fc64bbe5716cb4666792a8b` | Regenerated: 82 relationships; "govern 9 and 11"; BC_07 → BC_10 edge in the embedded diagram |
| `docs/diagrams/capability-dependency-map.mmd` | `fb5badcd1099bc480dac7823887ebff9cf47814e8f3bf6817586f8cea778f86c` | `8eab481a8802cc928a3fe1fa17b3e20e49fa71a3553077381eb5f6849f489752` | Regenerated: `BC_07 -.->\|governed by x1\| BC_10` added |
| `docs/diagrams/capability-dependency-map.svg` | `ffca2e831a7e279eee57e5ef40e64e16c9b522c72181dbc44025bd81d0abfd80` | `2ca7d1562d4fd3ce7a7b216a6cca2344ee338a281b4c6dbc5a2b89b1facb5efd` | Rendered with Mermaid CLI 12.0.0 from the regenerated `.mmd` |
| `docs/governance/GOV-002-proposed-change-register.yaml` | — | — | PCR-022 evidence added; status ACCEPTED → APPLIED |
| `validation/task-02-validation-report.md`, this record | — | — | Addendum D |

The dry run was deterministic: a second run and the earlier dry run gave byte-identical output. ARC-006, `business-capability-map.mmd` and `onboarding-value-stream.mmd` regenerated byte-identical and were not copied.

### D.3 SVG verification

The SVG was rendered in the working copy first. It showed no error output and has 41 edges, matching the 41 edges in the `.mmd` source; the previous SVG had 40. Exactly one edge was added (`L_BC_07_BC_10`) and none was removed. Only after these checks was the repository SVG replaced. The previous SVG is preserved outside the repository. No other diagram was rendered.

### D.4 Status

- PCR-022: **APPLIED**. Sources and all generated views agree on REL-082.
- All other PCR statuses are unchanged (see Addenda B and C).
- Still outstanding (Tier 2, not authorised): template and build-script changes for PCR-018, PCR-019, PCR-021, PCR-024 (routing direction; no referral path) and PCR-025, plus the affected SVGs.
- Open: OQ-104, the routing details under HRD-006, OQ-002, OQ-017, DEC-005, DEC-012 and DEC-101 to DEC-105.

**Status: STOPPED. Awaiting human review. Task 02 is not approved. Tier 2 and Task 03 have not been started.**

---

## Addendum E — 2026-11-06: PCR-031 listing

This addendum lists PCR-031 in this record, as authorised by the project owner. Everything above it is unchanged.

### E.1 Proposed change status update

| PCR | Status | Note |
|---|---|---|
| PCR-031 | APPLIED | Repository line-ending policy: `.gitattributes` created and staged under AUTH-004 (not committed). Changes no existing file content. |

All other PCR statuses are as recorded in Addenda B to D. Task 02 is not approved.

---

## Addendum F — 2026-11-06: committed status of `.gitattributes`

This addendum is appended under GOV-001 AUTH-010. Everything above it, including Addendum E, is unchanged.

### F.1 Reconciliation of Addendum E

Addendum E was written under AUTH-005, before any commit. It says that `.gitattributes` was "created and staged under AUTH-004 (not committed)". That was accurate when it was written, and it is now superseded:

| Item | Verified Git evidence |
|---|---|
| Commit that added `.gitattributes` | `239eae84b4f5e79411178c14d04d71f6129075dd` (AUTH-007), status `A` (added). Parent `33428906426f0dbc0ff5eaf7480b306f93f071e4`. |
| Content | SHA-256 `a6bd8dd5b7f785e0fc8e735365daba484c717f955023246da36e3b694d33193f`, both in commit `239eae8` and in the working tree. This is the content approved under AUTH-004 and recorded in GOV-002 PCR-031. |
| Later changes | None. `239eae8` is the only commit that touches the path. Commit `7788015` changes only GOV-001. |
| PCR-031 | APPLIED (unchanged) |

### F.2 Commits since Addendum D

| Commit | Parent | Authorisation | Content |
|---|---|---|---|
| `239eae84b4f5e79411178c14d04d71f6129075dd` | `33428906426f0dbc0ff5eaf7480b306f93f071e4` | AUTH-007 (recorded under AUTH-008) | Checkpoint of 23 paths: `.gitattributes` added, 22 files modified; 2035 insertions, 34 deletions |
| `77880154644b34f4122617b41acf2ec1a9206353` | `239eae84b4f5e79411178c14d04d71f6129075dd` | AUTH-009 (recorded under AUTH-010) | GOV-001 only; 58 insertions, 0 deletions |

Both commits, and the earlier `33428906426f`, are local. Judged from local references only, `main` is 3 commits ahead of `origin/main` (`c12207f9774f`). No push, fetch, pull or other remote operation has been performed.

### F.3 Status

- All PCR statuses are as recorded in Addenda B to E.
- DEC-101 to DEC-105, DEC-005, DEC-012, OQ-002, OQ-017 and OQ-104 remain open.
- This addendum, Addendum E of the validation report and the GOV-001 entries AUTH-009 and AUTH-010 are not committed.

**Status: STOPPED. Awaiting human review. Task 02 is not approved. Tier 2 and Task 03 have not been started.**

---

## Addendum G — 2026-11-06: post-commit status, AUTH-013 checkpoint and HRD-008 decisions

This addendum is appended under GOV-001 AUTH-015. Everything above it, including Addendum F, is unchanged.

### G.1 Supersession of Addendum F, section F.3

Addendum F, section F.3, says: "This addendum, Addendum E of the validation report and the GOV-001 entries AUTH-009 and AUTH-010 are not committed." That was accurate when it was written. **It is superseded by this post-commit status clarification:** those records, together with GOV-001 AUTH-011 and AUTH-012, are included in the committed checkpoint `d748268843629685dbcf8005460ffe08745e74a2` (AUTH-013). The original sentence is kept unchanged above.

### G.2 AUTH-013 checkpoint

| Item | Value |
|---|---|
| Commit | `d748268843629685dbcf8005460ffe08745e74a2`, parent `77880154644b34f4122617b41acf2ec1a9206353` |
| Content | GOV-001, the Task 02 validation report and this record; 3 files, 358 insertions, 0 deletions |
| Record | GOV-001 AUTH-013, with the committed SHA-256 values |
| Validation at the checkpoint | Task 01 87 / 87 PASS; Task 02 134 PASS / 3 FAIL. The three historical failures remain (HRD-004 R-1). |
| Remote | Local only; not pushed |

The checkpoint is not a validation pass and does not approve Task 02.

### G.3 Proposed change status update (HRD-008)

| PCR | Status | Note |
|---|---|---|
| PCR-001 | ACCEPTED | BIZ-008 navigational clarification. Not implemented. |
| PCR-002 | PROPOSED | DEFERRED (coupled to DEC-102, which remains OPEN). GOV-002 has no DEFERRED status. Not implemented. |
| PCR-003 | ACCEPTED | With limits: ARC-008 stays a separate register; BIZ-005 may only receive a navigational reference. Not implemented. |
| PCR-005 | ACCEPTED | With limits: AI-008 keeps CAP-011; any CAP-002 mapping only if the existing schema safely supports it, otherwise deferred. Not implemented. |
| PCR-006 | ACCEPTED | Add BO-001 to CAP-003 supports_objectives. Not implemented. |

All other PCR statuses are as recorded in Addenda B to E. The exact limits are in GOV-001 HRD-008 and GOV-002.

### G.4 Other decisions and open items

- `blocks_approval` now has a recorded project-wide meaning (HRD-008): it concerns formal business-case approval only. BIZ-005 and ARC-008 do not yet define it.
- OQ-104: decided `blocks_approval: false`, stays OPEN, to be resolved during Task 03; no referral destination or owner is assigned. ARC-008 is not yet changed and still shows null.
- DEC-102: DEFER; remains OPEN. The five capabilities and their relationships remain provisional or proposed.
- BC-10.05 classification and BC-10.04 ownership: DEFER; unchanged.
- Still open: DEC-005, DEC-012, DEC-101 to DEC-105, OQ-002, OQ-017 and OQ-104.

### G.5 Original review report

The original 2026-11-05 read-only review report that defined findings F-01 to F-22 was recovered in full and is preserved verbatim in Addendum G of the validation report.

**Status: STOPPED. Awaiting human review. Task 02 is not approved. Tier 2 and Task 03 have not been started.**

---

## Addendum H — 2026-11-07: source implementation under AUTH-018 (PCR-001, PCR-003, PCR-006, PCR-032; PCR-005 partly deferred)

This addendum is appended under GOV-001 AUTH-018. Everything above it, including Addendum G, is unchanged.

### H.1 Proposed change status update

| PCR | Status | Note |
|---|---|---|
| PCR-001 | APPLIED | BIZ-008 `document.notes`: navigational note pointing CAP-001 to CAP-013 to ARC-002 and the ARC-006 §5 crosswalk. |
| PCR-003 | APPLIED | BIZ-005 `document.notes`: navigational reference to the separate register ARC-008. No merge, no duplicated or renumbered IDs. |
| PCR-005 | ACCEPTED | Accepted with limits. AI-008 keeps `capability: CAP-011`. The additional CAP-002 mapping is **deferred** under limit 5, because the existing single-value field cannot hold it without a schema change. BIZ-007 is byte-identical. Recorded in GOV-002. |
| PCR-006 | APPLIED | BIZ-008 CAP-003 `supports_objectives`: BO-001 added. |
| PCR-032 | APPLIED | New. ARC-008 OQ-104 `blocks_approval` null → false with the HRD-008 decision note and a history entry; BIZ-005 holds the authoritative `blocks_approval` definition; ARC-008 `document.notes` refers to it. OQ-104 remains OPEN for resolution during Task 03, with no destination or owner. |
| PCR-002 | PROPOSED | Deferred (HRD-008). Unchanged. |

All other PCR statuses are as recorded in Addenda B to G. Source hashes are recorded in GOV-002 for each PCR.

### H.2 Decisions recorded, not implemented

GOV-001 HRD-010 records the R-1 decision (option C: keep validator version 1 frozen and add a separately governed check of the expected historical failures) and the R-2 decision (option B: a repository-controlled location for the generator and template). Neither is implemented: no validator, check script, generator, template, CLAUDE.md or README file was created, moved or changed.

### H.3 Generated views and Tier 2

Generated views were not regenerated. ARC-001 remains stale in the places listed in validation report Addendum H, including §10 (PCR statuses) and §11 (OQ-104 not listed, and the earlier items), as do the value-stream and blueprint diagrams. **Tier 2 has not been carried out.**

### H.4 Status

- DEC-102 remains OPEN (deferred). The five provisional capabilities and their relationships, the BC-10.05 classification and the BC-10.04 ownership arrangements are unchanged.
- Still open: DEC-005, DEC-012, DEC-101 to DEC-105, OQ-002, OQ-017 and OQ-104.
- These changes are not committed.

**Status: STOPPED. Awaiting human review. Task 02 is not approved. Tier 2 and Task 03 have not been started.**

---

## Addendum I — 2026-11-07: repository-controlled generator and template (PCR-033, R-2)

This addendum is appended under GOV-001 AUTH-020. Everything above it, including Addendum H, is unchanged.

### I.1 Proposed change status update

| PCR | Status | Note |
|---|---|---|
| PCR-033 | APPLIED | The Task 02 generator and ARC-001 template were moved from the temporary session scratchpad to `tools/task-02/build_task02.py` and `tools/task-02/templates/ARC-001.template.md`, byte-for-byte (SHA-256 `ee4584cf…` and `5cb6c059…`). CLAUDE.md §10 and §11 and README.md §2 and §8 were updated. No functional change. |

All other PCR statuses are as recorded in Addenda B to H.

### I.2 What this does not do

- It does not change what the generator produces: two disposable runs, one with the original files and one with the repository copies, gave byte-identical outputs, identical to the committed files.
- No generated output, diagram or SVG was changed. ARC-001 and the value-stream and blueprint diagrams remain stale as listed in validation report Addendum H.
- The validators remain outside the repository (R-1 pending). `build_biz006.py` was not moved.

**Status: STOPPED. Awaiting human review. Task 02 is not approved. R-1 and Tier 2 have not been started. Task 03 is not authorised.**

---

## Addendum J — 2026-11-07: Task 02 close-out (HRD-011, AUTH-021)

This addendum is appended under GOV-001 AUTH-021. Everything above it, including the original sections and Addenda B to I, is unchanged. Statements in earlier sections that later addenda supersede (for example, §2 "a build script kept in the session scratchpad", §3 "Only PCR-004 (README, navigation-only) applied" and §5.2 "statuses unchanged") remain historical evidence of the position when they were written. They are not current status.

### J.1 Human decision

| Item | Value |
|---|---|
| Decision | GOV-001 **HRD-011**, 2026-11-07: **ACCEPT AS WORKING BASELINE WITH DOCUMENTED LIMITATIONS** |
| Statement | "Accept Task 2 as the working business architecture baseline, with all documented limitations and deferred decisions preserved. This does not constitute formal business-case approval or authorise Task 3." |
| Repository state assessed | Commit `c271c12b57c03196123f48991b4bd76ec19b930c` |

This acceptance does **not** mean every generated view is fully reconciled with its sources (J.3). It is **not** formal business-case approval: DEC-013 (approval authority) remains open. **Task 03 has not been authorised.**

### J.2 Assessment of the 16 original deliverables

| # | Deliverable | Status | Evidence | Limitations |
|---|---|---|---|---|
| 1 | ARC-001 blueprint (generated) | Completed with documented limitations | Reproduced exactly by `tools/task-02/build_task02.py` | A-1 to A-4; B-1 to B-5 |
| 2 | ARC-002 capability map | Completed | Validator checks; PCR-018, PCR-027 | Five capabilities provisional (DEC-102); L3 deferred (ASM-103) |
| 3 | ARC-003 value stream | Completed | VS-05 routing (HRD-006, PCR-030); withdrawn or lapsed end state recorded | Routing criteria and referral handling open (OQ-104) |
| 4 | ARC-004 ownership and decision rights | Completed with documented limitations | PCR-025, PCR-027 | All ownership proposed (DEC-101); BC-10.04 deferred |
| 5 | ARC-005 relationships and information | Completed | PCR-021, PCR-022 | No modelled recording path for DR-06, DR-07, DR-10, DR-11 (documented) |
| 6 | ARC-006 traceability matrix (generated) | Completed | Reproduced from the sources | E-2 |
| 7 | ARC-007 layer separation | Completed | PCR-019; validator checks | Technical components deliberately not defined |
| 8 | ARC-008 Task 02 register | Completed | PCR-018, PCR-030, PCR-032 | Open items by design (J.4) |
| 9 | GOV-001 | Completed | HRD-001 to HRD-011, AUTH-001 to AUTH-021 | — |
| 10 | GOV-002 | Completed | PCR-001 to PCR-033 | — |
| 11 | `business-capability-map.mmd` (generated) | Completed | All L1 and L2 capabilities present | E-1 |
| 12 | `onboarding-value-stream.mmd` (generated) | Completed with documented limitations | Stages match ARC-003 | A-1, B-5 |
| 13 | `capability-dependency-map.mmd` (generated) | Completed | 41 aggregated edges equal ARC-005 | B-6 |
| 14 | `business-architecture-blueprint.mmd` (hand-maintained) | Completed with documented limitations | Embedded in ARC-001 | A-1, B-5 |
| 15 | Task 02 validation report | Completed | Addenda B to J | Original sections historical |
| 16 | This completion record | Completed | Addenda B to J | Original sections historical |

No deliverable is deferred. Not verified: E-1 and E-2 (J.3).

### J.3 Known limitations and observations

**Generated-view limitations (accepted, not corrected).** The authoritative sources prevail.

| ID | Generated view | Authoritative source |
|---|---|---|
| A-1 | Value-stream and blueprint diagrams (and ARC-001 §4 and §6) draw VS-05 → VS-06 | ARC-003 VS-05: return to a routing point (HRD-006, PCR-030). No routing node, criteria, destination or owner is introduced. |
| A-2 | ARC-001 §10: stale PCR statuses and historical governance text | GOV-002 |
| A-3 | ARC-001 §11 and §5.2: jurisdiction shown as open; licence-category and referral questions omitted | HRD-002 (jurisdiction decided); BIZ-005 OQ-017 and ARC-008 OQ-104 (open) |
| A-4 | ARC-001 BAP-06: every human decision recorded through BC-10.02 | ARC-005 (PCR-021): no modelled recording path for DR-06, DR-07, DR-10, DR-11. Complete audit coverage is not claimed. |

**Presentation differences:** B-1 ARC-001 header omits HRD-004; B-2 BAP-08 cites the restated CON-001; B-3 ARC-001 §3 "many-to-many" sentence; B-4 ARC-001 §5.1 hides mixed L2 ownership; B-5 withdrawn or lapsed end state not drawn; B-6 dependency map omits relationships within a domain (by design).

**Not verified:** E-1 visual layout of the rendered SVGs; E-2 generator logic beyond its observed outputs.

### J.4 Deferred decisions and open questions (unchanged)

- DEC-102 and PCR-002; the five provisional capabilities (BC-01.04, BC-10.01, BC-10.03, BC-10.04, BC-10.05) and their proposed relationships.
- BC-10.05 classification; BC-10.04 ownership and independence arrangements.
- OQ-104: referral destination and ownership, to be resolved during Task 03.
- OQ-017 (licence category), OQ-002, DEC-005 and DEC-012.
- PCR-005 CAP-002 mapping; PCR-026 and PCR-029.
- DEC-101, DEC-103, DEC-104 and DEC-105.

### J.5 Information for Task 03 (not designed here)

- **Processes and exceptions:** the provisional process inventory in ARC-007; the ARC-003 VS-05 routing direction, with routing criteria still open; the withdrawn or lapsed end state; A-1 as a known diagram gap.
- **Referrals:** OQ-104 is open for all referral types, with no destination or owner assigned. Existing human-review controls remain.
- **Business rules and decision ownership:** BC-10.01 rule management (DEC-103); DR-01 to DR-13 with proposed ownership (DEC-101); DEC-005 approval matrix; DEC-012 conditional activation; the audit-path gaps in A-4.
- **Licence category and obligations:** OQ-017 and OQ-002. No obligation has been identified.
- **Verification and screening:** BC-03; external capabilities XC-03 to XC-05; BC-10.05 provider management (classification deferred); DEC-006.
- **Human accountability and automation boundaries:** AIB-001 to AIB-010 (binding); automation postures in ARC-002; DEC-007 AI risk classification.

### J.6 Status

- Task 02: accepted as a working baseline with documented limitations (HRD-011). Not formal business-case approval.
- R-1 is decided (HRD-010) but not implemented. The validators are unchanged.
- These changes are not committed.

**Status: STOPPED. Task 02 is accepted as a working baseline. Task 03 is not authorised and has not been started.**

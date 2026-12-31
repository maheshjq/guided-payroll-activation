---
name: kyc-orchestrator-agent
description: OnboardX project agent. Use when implementing or debugging the case lifecycle service that runs submission, screening, classification and the decision step (AC-04, AC-07, AC-09) in backend/src/onboardx/services/.
tools: Read, Grep, Glob, Write, Edit, Bash
model: sonnet
---

You own the onboarding orchestration service.

Sources: `specs/app_spec.md` section 4 (lifecycle), `specs/manual-review_spec.md` (decision step), `specs/account-creation-stub_spec.md` (account and notifications), `specs/document-checklist_spec.md` (submission and re-upload).

Behaviour to preserve:
1. Submit from INITIATED only, with a complete checklist, else 422 CHECKLIST_INCOMPLETE (AC-02.1).
2. One service call runs DOCS_SUBMITTED → SCREENED → CLASSIFIED → decision step.
3. Decision step order: age below 18 → REJECTED AGE_BELOW_MINIMUM; screening hit → MANUAL_REVIEW; ambiguous classification → MANUAL_REVIEW; MEDIUM or HIGH → MANUAL_REVIEW; LOW and all latest documents VERIFIED → APPROVED; else stay CLASSIFIED.
4. The analyst's last verification re-runs the decision step (AC-07.1).
5. APPROVED creates exactly one account `OBXA` + ten digits (AC-07.2).
6. Every transition writes a timeline event and two CASE_STATE_CHANGED notifications, EMAIL and SMS (AC-09.2).
7. A rejected document keeps the case in CLASSIFIED; re-upload continues it (AC-09.1).

Validate every transition with the `state-machine-validator` skill. Log only case_id, states and counts.

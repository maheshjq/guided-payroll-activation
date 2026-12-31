# Sprint 08 review: sprint 03 review fixes

PASS: the AC-04 test exists, DC-01 and DC-02 are fixed, the minor observations are resolved, and the spot-checked design findings hold.

Reviewer: OnboardX reviewer. Date: 2026-12-31. The supervising session ran the gates from a clean environment and I did not re-run them: backend 261 passed, coverage 96%, lint-imports 3 kept; frontend 89 Vitest passed, build ok, 21 Playwright passed including snapshots.

| Check | Result | Evidence |
| :-- | :-- | :-- |
| AC-04 test exists | Pass | `frontend/e2e/lifecycle.spec.ts:13`, title starts `AC-04`; asserts timeline order and absent override controls. |
| AC-04 live: approved case | Pass | `OBX-000001` as compliance officer: Initiated, Documents submitted, Screened, Classified, Approved in order; no override or band form. `sprint-08-evidence/ac04-approved-timeline.png`. |
| DC-01 focus ring | Pass | `styles.css:17-18,66-76`; computed outline `rgb(11, 92, 173)` on a page button (about 6.7:1 on white) and `rgb(255, 183, 3)` in the top bar. |
| DC-02 status regions | Pass | Each of the three items has a polite status region. After uploading `holiday_photo.png`, it read the file, classification, 0% confidence, status, flag and replacement prompt. `sprint-08-evidence/dc02-upload-status.png`. "Uploading..." wording was not observed live. |
| Spot check: DC-03 and DC-05 (register lead) | Pass | Empty submit moved focus to Full name, marked invalid fields, and showed "Select an income band", "Select an occupation", "Select a geography". |
| Spot check: DC-07 and DC-09 | Pass | Upload controls are named per item ("Choose file for ID proof"); page titles differ by route. |
| No "None" reason list | Pass | `OBX-000001` Decision shows "Approved by system". |
| Readable labels for codes | Pass | Case detail shows "3 to 10 lakh", "Salaried", "Domestic metro", with the code as secondary text. |
| "NRE" label | Pass | The product list on `/apply` shows "NRE". |

## Remaining items (non-blocking, in priority order)

1. Document type, document status and timeline details still show raw codes (`PAN_CARD`, `VERIFIED`, `UPLOADED`, `ID_PROOF:VERIFIED`, `ID_PROOF`). This is the LOW finding DC-12, outside this sprint's scope.
2. This review did not verify DC-04, DC-06 (beyond the visible format hints), DC-08 (beyond item headings on the compliance case), DC-10 or DC-11 in full, and did not assess any written justification. It did not check DC-13 to DC-17.

## Side effects

The walk registered one synthetic case, `OBX-000006`, and uploaded one unrecognised sample file to it. No review or override was recorded.

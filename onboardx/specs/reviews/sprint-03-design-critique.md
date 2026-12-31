# Sprint 03 design critique

Verdict: CHANGES REQUESTED. Labelling and page structure are sound, but the focus indicator is too faint and asynchronous results, including upload outcomes, are not reliably announced (2 HIGH, 9 MEDIUM, 6 LOW).

| ID | Screen | Severity | WCAG criterion | Evidence | Recommended fix |
| :-- | :-- | :-- | :-- | :-- | :-- |
| DC-01 | All | HIGH | 1.4.11 Non-text contrast (AA) | `styles.css:58` draws the focus ring in `#ffb703`, about 1.7:1 on white and lower on the page background. | Use a ring colour with at least 3:1 on light surfaces (for example `#0b5cad`), and keep a light ring on the dark top bar. |
| DC-02 | Upload documents | HIGH | 4.1.3 Status messages (AA) | After an upload, the result, flags and replacement prompt appear with no `role="status"` or live region. "Uploading..." is also silent (`ProspectCase.tsx:61-83`). | Add a persistent polite live region per item that announces progress, classification, flags and the next action. |
| DC-03 | Register lead, compliance override | MEDIUM | 4.1.3 (AA), 2.4.3 Focus order (A) | Submitting an invalid form adds errors but raises no alert. Focus stays off the first invalid field. | Move focus to the first invalid field on submit, or show an error summary with `role="alert"`. |
| DC-04 | Compliance case (band form) | MEDIUM | 1.3.1 (A), 3.3.1 Error identification (A) | `#band-comment` has `aria-invalid="true"` but no `aria-describedby`, and its error span has no id (`Compliance.tsx:212-220`). | Give the error an id and reference it, as the override comment does. Show the 10 to 500 character rule before submission. |
| DC-05 | Register lead | MEDIUM | 3.3.3 Error suggestion (AA) | Errors expose codes, for example "must be one of BELOW_3L, 3L_TO_10L, ..." and the same for occupation and geography. | Use plain messages such as "Select an income band". |
| DC-06 | Register lead | MEDIUM | 3.3.2 Labels or instructions (A) | The phone and date of birth formats appear only as placeholders, which vanish on typing. | Show persistent hint text and include it in `aria-describedby`. |
| DC-07 | Upload documents, analyst case | MEDIUM | 2.4.6 Headings and labels (AA) | Each item repeats "Choose file", "Sample documents", "Verify", "Reject" and "Rejection reason" with no item name. | Include the item in the accessible name, for example "Verify ID proof". |
| DC-08 | Compliance case | MEDIUM | 1.3.1 Info and relationships (A) | Document cards with a file have no item heading, so the file is not tied to its checklist item (`Compliance.tsx:238-245`). | Add an `h3` with the item label, as the analyst view does. |
| DC-09 | All | MEDIUM | 2.4.2 Page titled (A) | Every route has the title "OnboardX". | Set a title per route, for example "Reports - OnboardX". |
| DC-10 | All | MEDIUM | 2.4.3 Focus order (A) | After in-app navigation (observed on Reports), focus falls to `body` and the new page is not announced. | On route change, focus the page `h1` or `main` (with `tabindex="-1"`). |
| DC-11 | Admin console, reports | MEDIUM | 1.4.10 Reflow (AA) | At 375px the page scrolls sideways: admin is 443px wide and reports 401px. Some tables have no `.table-wrap`. | Wrap all tables in `.table-wrap`, set `min-width: 0` on grid children, then verify at 320px. |
| DC-12 | Upload documents, case status | LOW | 3.3.3 (AA), clarity | The missing-items alert shows run-together codes ("ID_PROOFADDRESS_PROOFPHOTOGRAPH" as text). Type, status and timeline also show raw enums. | Use `itemLabel` and readable labels, in a list. |
| DC-13 | All at 375px | LOW | Advisory: 2.5.5 is AAA, not part of 2.1 AA | Small buttons are 33px high, sample summaries and admin section links 24px, and checkboxes 13px. | Give touch targets a 44px minimum height on mobile. |
| DC-14 | Staff login | LOW | 3.3.3 (AA), clarity | The failure message reads "UNAUTHENTICATED: Invalid username or password". `errorText` prefixes the code on all API errors. | Show the message only. |
| DC-15 | Compliance queue | LOW | None (AC-08 usability) | The queue shows "In review since" as a timestamp, not the case age. | Add an age column and keep oldest first. |
| DC-16 | All (navigation) | LOW | 1.4.11 (AA) | The current page is marked only by a 15% white tint (`styles.css:116-120`). | Add an underline or solid indicator. |
| DC-17 | Analyst case, admin console | LOW | 4.1.3 (AA) | From source, "Query sent." has no status role, and publish, add and create actions give no success message. | Add a polite status message after each action. |

## Coverage and limits

The review covered all nine listed screens. The 375px check covered upload documents, staff login, compliance queue, admin console and reports, not landing, register lead or analyst workbench. Label checks, heading order and native controls showed no further problems. The text colour pairs checked in `styles.css` meet 4.5:1.

Keyboard reachability rests on the use of native links, buttons and inputs; a full tab-through of each screen was not performed. The rejected-document re-upload view (AC-09.1) and the draft rule editor were not exercised live. No screen reader was used.

The review registered one synthetic case (OBX-000008) and uploaded one unrecognised sample file to it. No review or override was recorded.

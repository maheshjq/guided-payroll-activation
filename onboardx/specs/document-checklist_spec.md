# Feature spec: Document checklist, upload and re-upload

Covers AC-02 and the re-upload part of AC-09. Parent: `app_spec.md`.

## Checklist

Each product has a versioned checklist (see `app_spec.md` section 3). Each checklist item accepts certain document types:

| Checklist item | Accepted document types |
| :-- | :-- |
| ID_PROOF | PAN_CARD, AADHAAR, PASSPORT |
| ADDRESS_PROOF | AADHAAR, UTILITY_BILL, PASSPORT |
| PHOTOGRAPH | PHOTOGRAPH |
| BUSINESS_PROOF | BUSINESS_REGISTRATION |
| PASSPORT | PASSPORT |
| OVERSEAS_ADDRESS_PROOF | OVERSEAS_ADDRESS_PROOF, UTILITY_BILL |

Checklists are seeded by migration. An admin publishes a new checklist version by inserting it; earlier versions are never changed. A case uses the checklist version current at lead registration.

## Upload

A prospect uploads one file per checklist item while the case is INITIATED, or later to replace a REJECTED or flagged document. Each upload inserts a new document record (append-only, NFR-02) with: checklist_item, original filename, size in bytes, SHA-256 of content, classification result (see `document-classification-stub_spec.md`) and status UPLOADED. Only metadata and hash are stored; storage of content is stubbed.

A checklist item is satisfied when its latest document is recognised, its document type is accepted for that item, and its status is not REJECTED.

## Submission

Submit is allowed only from INITIATED and only when every checklist item is satisfied. Otherwise it returns 422 with code `CHECKLIST_INCOMPLETE` and the list of missing items.

## Re-upload (AC-09)

When an analyst rejects a document, the case does not restart. The prospect uploads a replacement for that checklist item; the new record becomes the item's latest document with status UPLOADED; the analyst reviews it; the case continues from its current state.

## Acceptance criteria

- AC-02.1 Given a SAVINGS case missing PHOTOGRAPH, when the prospect submits, then the response is 422 `CHECKLIST_INCOMPLETE` listing PHOTOGRAPH, and the case stays INITIATED.
- AC-02.2 Given a NRE case, when the checklist is requested, then it includes PASSPORT and OVERSEAS_ADDRESS_PROOF.
- AC-02.3 Given all items satisfied, when the prospect submits, then the case leaves INITIATED.
- AC-09.1 Given a CLASSIFIED case with a REJECTED ADDRESS_PROOF, when the prospect re-uploads a recognised utility bill, then the case keeps its case_id and state, and the new document is the item's latest.

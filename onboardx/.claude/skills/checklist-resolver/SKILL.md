---
name: checklist-resolver
description: Work out which OnboardX checklist items a product needs, which document types satisfy each, and whether a case can be submitted. Use for AC-02 and AC-09.1 tests and for debugging CHECKLIST_INCOMPLETE.
---

# Checklist resolver

Sources: `specs/app_spec.md` section 3, `specs/document-checklist_spec.md`.

## Procedure

1. Find the product's checklist (the version current at lead registration):
   - SAVINGS: ID_PROOF, ADDRESS_PROOF, PHOTOGRAPH.
   - CURRENT: those plus BUSINESS_PROOF.
   - NRE: ID_PROOF, ADDRESS_PROOF, PHOTOGRAPH, PASSPORT, OVERSEAS_ADDRESS_PROOF.
2. For each item take the latest document (highest upload time or id for that item).
3. The item is satisfied when the document is recognised, its type is accepted, and its status is not REJECTED. Accepted types: ID_PROOF PAN_CARD, AADHAAR, PASSPORT; ADDRESS_PROOF AADHAAR, UTILITY_BILL, PASSPORT; PHOTOGRAPH PHOTOGRAPH; BUSINESS_PROOF BUSINESS_REGISTRATION; PASSPORT PASSPORT; OVERSEAS_ADDRESS_PROOF OVERSEAS_ADDRESS_PROOF, UTILITY_BILL.
4. Use `document-classifier-stub` to get each fixture's type. AMBIGUOUS_CLASSIFICATION still satisfies the item.
5. Submission is allowed only from INITIATED with every item satisfied; otherwise 422 CHECKLIST_INCOMPLETE with `details.missing_items` in checklist order.

## Worked checks

- AC-02.1: SAVINGS with pan_card.pdf (ID_PROOF) and utility_bill.pdf (ADDRESS_PROOF) only → missing [PHOTOGRAPH], state stays INITIATED.
- AC-02.2: NRE checklist contains PASSPORT and OVERSEAS_ADDRESS_PROOF.
- AC-09.1: ADDRESS_PROOF REJECTED, then utility_bill.pdf re-uploaded → new latest document, status UPLOADED, same case_id and state.

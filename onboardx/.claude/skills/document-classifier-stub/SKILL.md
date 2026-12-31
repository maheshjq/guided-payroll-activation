---
name: document-classifier-stub
description: Predict the OnboardX stub classifier's result (type, recognised, confidence in basis points, flags) for an uploaded filename and checklist item. Use for AC-03 tests and upload debugging.
---

# Document classifier stub

Source: `specs/document-classification-stub_spec.md`. Real OCR is out of scope.

## Procedure

1. Normalise the filename: strip any path (keep text after the last `/` or `\`), lower case.
2. Look it up:

| Filename | Type | Confidence (bp) |
| :-- | :-- | :-- |
| pan_card.pdf | PAN_CARD | 9800 |
| aadhaar_card.pdf | AADHAAR | 9700 |
| passport.pdf | PASSPORT | 9900 |
| utility_bill.pdf | UTILITY_BILL | 9500 |
| photograph.jpg | PHOTOGRAPH | 9600 |
| business_registration.pdf | BUSINESS_REGISTRATION | 9400 |
| overseas_address_proof.pdf | OVERSEAS_ADDRESS_PROOF | 9300 |
| blurry_aadhaar.jpg | AADHAAR | 6200 |

3. Not found: type UNRECOGNISED, recognised false, confidence 0, flag UNRECOGNISED_DOCUMENT.
4. Found but type not accepted for the checklist item (see `checklist-resolver`): add DOCUMENT_TYPE_MISMATCH.
5. Confidence below 8000: add AMBIGUOUS_CLASSIFICATION.

## Worked checks

AC-03.1 pan_card.pdf as ID_PROOF → PAN_CARD, 9800, no flags. AC-03.2 holiday_photo.png → UNRECOGNISED_DOCUMENT. AC-03.3 photograph.jpg as ID_PROOF → DOCUMENT_TYPE_MISMATCH. AC-03.4 blurry_aadhaar.jpg → AMBIGUOUS_CLASSIFICATION (sends the case to MANUAL_REVIEW at the decision step).

Confidence is an integer; show percentages only in the UI.

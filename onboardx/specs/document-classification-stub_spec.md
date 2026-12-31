# Feature spec: Document classification stub

Covers AC-03. Parent: `app_spec.md`. Real OCR is out of scope.

## Behaviour

The classifier is a deterministic stub. It normalises the uploaded filename (lower case, path removed) and looks it up in a canned fixture table. Known fixture files live in `backend/seed/fixtures/` so testers and the UI can use them.

| Fixture filename | Document type | Confidence (basis points) |
| :-- | :-- | :-- |
| pan_card.pdf | PAN_CARD | 9800 |
| aadhaar_card.pdf | AADHAAR | 9700 |
| passport.pdf | PASSPORT | 9900 |
| utility_bill.pdf | UTILITY_BILL | 9500 |
| photograph.jpg | PHOTOGRAPH | 9600 |
| business_registration.pdf | BUSINESS_REGISTRATION | 9400 |
| overseas_address_proof.pdf | OVERSEAS_ADDRESS_PROOF | 9300 |
| blurry_aadhaar.jpg | AADHAAR | 6200 |

Any other filename returns `recognised = false`, document type UNRECOGNISED, confidence 0, and the flag `UNRECOGNISED_DOCUMENT`. A recognised type that the checklist item does not accept is flagged `DOCUMENT_TYPE_MISMATCH`. A confidence below 8000 basis points is flagged `AMBIGUOUS_CLASSIFICATION`.

Confidence is an integer in basis points (NFR-01). The result is returned immediately on upload so the prospect gets feedback.

## Effect on the case

- UNRECOGNISED_DOCUMENT and DOCUMENT_TYPE_MISMATCH: the item is not satisfied, so submission is blocked.
- AMBIGUOUS_CLASSIFICATION: the item is satisfied, but the decision step sends the case to MANUAL_REVIEW with reason `AMBIGUOUS_CLASSIFICATION`.

## Acceptance criteria

- AC-03.1 Given `pan_card.pdf` uploaded as ID_PROOF, then the result is PAN_CARD, recognised, 9800, no flags.
- AC-03.2 Given `holiday_photo.png`, then the result is UNRECOGNISED with flag UNRECOGNISED_DOCUMENT.
- AC-03.3 Given `photograph.jpg` uploaded as ID_PROOF, then the flag is DOCUMENT_TYPE_MISMATCH.
- AC-03.4 Given `blurry_aadhaar.jpg`, then the flag is AMBIGUOUS_CLASSIFICATION.

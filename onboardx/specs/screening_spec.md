# Feature spec: AML and PEP screening

Covers AC-05. Parent: `app_spec.md`.

## Watchlist

A small static watchlist of fictitious names, seeded by migration (append-only, NFR-05). Each entry: entry_id (for example `WL-0001`), full_name, list_type (SANCTIONS or PEP), source reference and added_at. Admins add entries by insert; entries are never edited or deleted.

Seed entries (fictitious):

| entry_id | full_name | list_type |
| :-- | :-- | :-- |
| WL-0001 | Viktor Andrel Kasimov | SANCTIONS |
| WL-0002 | Maria Lucia Fenwright | PEP |
| WL-0003 | Rajan Pratap Sethuraman | PEP |
| WL-0004 | Orlo Benedikt Strand | SANCTIONS |
| WL-0005 | Amara Okonjo Bell | PEP |

## Matching rule

Normalise both names: lower case, remove punctuation, collapse spaces. A hit occurs when the normalised names are equal, or when every token of the watchlist name appears in the prospect's name tokens (token-set match). The rule reference is `SCR-EXACT-v1` or `SCR-TOKENSET-v1`.

## Result

Screening runs automatically on submission (DOCS_SUBMITTED to SCREENED). Every run inserts a screening result (append-only) with: case_id, watchlist snapshot size, hits (entry_id, list_type, rule reference), screened_at. A SANCTIONS hit gives reason code `AML_WATCHLIST_HIT`; a PEP hit gives `PEP_MATCH`. Any hit sends the case to MANUAL_REVIEW at the decision step, whatever its risk band.

The prospect's name is PII: logs carry only the case_id and the hit count.

## Acceptance criteria

- AC-05.1 Given prospect "Viktor Andrel Kasimov", when screened, then one SANCTIONS hit with rule SCR-EXACT-v1 is recorded and the case ends in MANUAL_REVIEW with reason AML_WATCHLIST_HIT.
- AC-05.2 Given prospect "Dr. Maria Lucia Fenwright", then a PEP hit with rule SCR-TOKENSET-v1 is recorded with reason PEP_MATCH.
- AC-05.3 Given prospect "Maria Fenwright" (missing a token), then there is no hit.
- AC-05.4 Given any screening, then the screening record cannot be updated or deleted.

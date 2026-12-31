---
name: watchlist-matcher
description: Apply the OnboardX AML and PEP name-matching rule (SCR-EXACT-v1, SCR-TOKENSET-v1) by hand to a name against the seeded watchlist. Use when writing AC-05 tests, running /screen-name, or debugging a screening result.
---

# Watchlist matcher

Source: `specs/screening_spec.md`. All names are fictitious.

## Procedure

1. Normalise the prospect name: lower case; remove punctuation (anything not a letter, digit or space); collapse runs of whitespace to one space; trim.
2. Normalise each watchlist name the same way.
3. For each entry, in entry_id order:
   - If the normalised strings are equal: hit with rule SCR-EXACT-v1.
   - Else split both into token sets. If every watchlist token is in the prospect token set: hit with SCR-TOKENSET-v1.
   - Else no hit for this entry.
4. Map each hit: SANCTIONS → reason AML_WATCHLIST_HIT; PEP → PEP_MATCH.
5. Any hit means MANUAL_REVIEW at the decision step, whatever the band.

## Seed watchlist

WL-0001 Viktor Andrel Kasimov (SANCTIONS); WL-0002 Maria Lucia Fenwright (PEP); WL-0003 Rajan Pratap Sethuraman (PEP); WL-0004 Orlo Benedikt Strand (SANCTIONS); WL-0005 Amara Okonjo Bell (PEP).

## Worked checks

| AC | Prospect name | Normalised tokens | Result |
| :-- | :-- | :-- | :-- |
| AC-05.1 | Viktor Andrel Kasimov | viktor andrel kasimov | WL-0001, SCR-EXACT-v1, AML_WATCHLIST_HIT |
| AC-05.2 | Dr. Maria Lucia Fenwright | dr maria lucia fenwright | WL-0002, SCR-TOKENSET-v1, PEP_MATCH |
| AC-05.3 | Maria Fenwright | maria fenwright | no hit (missing lucia) |

Token-set is one-directional: extra prospect tokens are allowed; missing watchlist tokens are not. Never print a real person's name in tests or logs.

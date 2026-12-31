import { describe, expect, it } from 'vitest';
import { flagLabel, humanise, itemLabel, reasonLabel, stateLabel, stateTone } from './labels';

describe('labels', () => {
  it('AC-04 labels every lifecycle state', () => {
    expect(stateLabel('INITIATED')).toBe('Initiated');
    expect(stateLabel('DOCS_SUBMITTED')).toBe('Documents submitted');
    expect(stateLabel('MANUAL_REVIEW')).toBe('Manual review');
    expect(stateLabel('APPROVED')).toBe('Approved');
  });

  it('AC-04 assigns a tone to terminal and review states', () => {
    expect(stateTone('APPROVED')).toBe('good');
    expect(stateTone('REJECTED')).toBe('bad');
    expect(stateTone('MANUAL_REVIEW')).toBe('warn');
    expect(stateTone('SCREENED')).toBe('neutral');
  });

  it('AC-05 labels screening and decision reason codes', () => {
    expect(reasonLabel('AML_WATCHLIST_HIT')).toBe('Sanctions watchlist hit');
    expect(reasonLabel('PEP_MATCH')).toBe('Politically exposed person match');
    expect(reasonLabel('DOC_ILLEGIBLE')).toBe('Document illegible');
  });

  it('AC-03 labels classification flags and falls back for unknown codes', () => {
    expect(flagLabel('UNRECOGNISED_DOCUMENT')).toBe('Unrecognised document');
    expect(flagLabel('DOCUMENT_TYPE_MISMATCH')).toBe('Document type not accepted for this item');
    expect(flagLabel('AMBIGUOUS_CLASSIFICATION')).toBe('Low confidence classification');
    expect(reasonLabel('SOMETHING_NEW')).toBe('Something new');
  });

  it('labels checklist items and humanises codes', () => {
    expect(itemLabel('ID_PROOF')).toBe('ID proof');
    expect(itemLabel('OVERSEAS_ADDRESS_PROOF')).toBe('Overseas address proof');
    expect(humanise('3L_TO_10L')).toBe('3L to 10L');
  });
});

import { describe, expect, it } from 'vitest';
import { checklistProgress, latestDocument, needsReupload } from './checklist';
import type { CaseDocument, ChecklistEntry } from '../api/types';

const entry = (item: string, satisfied: boolean, latest: number | null = null): ChecklistEntry => ({
  item,
  satisfied,
  latest_document_id: latest,
  accepted_types: [],
});

const doc = (over: Partial<CaseDocument>): CaseDocument => ({
  document_id: 1,
  checklist_item: 'ID_PROOF',
  filename: 'pan_card.pdf',
  size_bytes: 10,
  document_type: 'PAN_CARD',
  recognised: true,
  confidence_bp: 9800,
  flags: [],
  status: 'UPLOADED',
  rejection_reason: null,
  uploaded_at: '2026-01-01T00:00:00Z',
  ...over,
});

describe('checklist progress', () => {
  it('AC-02 reports missing items and blocks completion until all are satisfied', () => {
    const p = checklistProgress([entry('ID_PROOF', true), entry('ADDRESS_PROOF', true), entry('PHOTOGRAPH', false)]);
    expect(p).toEqual({ satisfied: 2, total: 3, percent: 66, complete: false, missing: ['PHOTOGRAPH'] });
  });

  it('AC-02 is complete when every item is satisfied', () => {
    const p = checklistProgress([entry('ID_PROOF', true), entry('PHOTOGRAPH', true)]);
    expect(p.complete).toBe(true);
    expect(p.percent).toBe(100);
    expect(p.missing).toEqual([]);
  });

  it('handles an empty checklist without dividing by zero', () => {
    expect(checklistProgress([]).percent).toBe(0);
    expect(checklistProgress([]).complete).toBe(false);
  });

  it('AC-09 finds the latest document of an item by id', () => {
    const docs = [doc({ document_id: 1 }), doc({ document_id: 7, filename: 'passport.pdf' })];
    expect(latestDocument(entry('ID_PROOF', true, 7), docs)?.filename).toBe('passport.pdf');
    expect(latestDocument(entry('ID_PROOF', false, null), docs)).toBeUndefined();
  });

  it('AC-09 asks for a re-upload when a document is rejected or flagged', () => {
    expect(needsReupload(doc({ status: 'REJECTED', rejection_reason: 'DOC_ILLEGIBLE' }))).toBe(true);
    expect(needsReupload(doc({ flags: ['UNRECOGNISED_DOCUMENT'], recognised: false }))).toBe(true);
    expect(needsReupload(doc({}))).toBe(false);
    expect(needsReupload(undefined)).toBe(false);
  });
});

import { describe, expect, it } from 'vitest';
import type { CaseDocument } from '../api/types';
import { uploadAnnouncement } from './announce';

const doc: CaseDocument = {
  document_id: 2,
  checklist_item: 'PHOTOGRAPH',
  filename: 'holiday_photo.png',
  size_bytes: 10,
  document_type: 'UNRECOGNISED',
  recognised: false,
  confidence_bp: 0,
  flags: ['UNRECOGNISED_DOCUMENT'],
  status: 'UPLOADED',
  rejection_reason: null,
  uploaded_at: '2026-01-01T00:00:00Z',
};

describe('uploadAnnouncement', () => {
  it('AC-03 announces progress while an upload is running', () => {
    expect(uploadAnnouncement('ID_PROOF', undefined, true, false)).toBe('Uploading file for ID proof.');
  });

  it('AC-03 is empty before any document exists', () => {
    expect(uploadAnnouncement('ID_PROOF', undefined, false, false)).toBe('');
  });

  it('AC-03.2 announces the result, flags and the replacement prompt', () => {
    expect(uploadAnnouncement('PHOTOGRAPH', doc, false, true)).toBe(
      'Photograph: holiday_photo.png classified as Unrecognised, 0% confidence. Status uploaded. ' +
        'Flags: Unrecognised document. Please upload a replacement for this item.',
    );
  });

  it('AC-09 includes the rejection reason', () => {
    const rejected = { ...doc, flags: [], status: 'REJECTED' as const, rejection_reason: 'DOC_ILLEGIBLE' };
    expect(uploadAnnouncement('PHOTOGRAPH', rejected, false, true)).toContain('Rejected: Document illegible.');
  });
});

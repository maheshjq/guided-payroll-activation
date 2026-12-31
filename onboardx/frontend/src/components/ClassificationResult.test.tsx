import { describe, expect, it } from 'vitest';
import { render, screen } from '@testing-library/react';
import { ClassificationResult } from './ClassificationResult';
import type { CaseDocument } from '../api/types';

const base: CaseDocument = {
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
};

describe('ClassificationResult', () => {
  it('AC-03.1 shows the type and confidence as a percentage with no flags', () => {
    render(<ClassificationResult doc={base} />);
    expect(screen.getByTestId('doc-type')).toHaveTextContent('PAN_CARD');
    expect(screen.getByTestId('doc-confidence')).toHaveTextContent('98%');
    expect(screen.queryByTestId('doc-flags')).not.toBeInTheDocument();
  });

  it('AC-03.2 shows the UNRECOGNISED_DOCUMENT flag', () => {
    render(
      <ClassificationResult
        doc={{ ...base, document_type: 'UNRECOGNISED', recognised: false, confidence_bp: 0, flags: ['UNRECOGNISED_DOCUMENT'] }}
      />,
    );
    expect(screen.getByTestId('flag-UNRECOGNISED_DOCUMENT')).toHaveTextContent('Unrecognised document');
    expect(screen.getByTestId('doc-confidence')).toHaveTextContent('0%');
  });

  it('AC-09 shows the rejection reason of a rejected document', () => {
    render(<ClassificationResult doc={{ ...base, status: 'REJECTED', rejection_reason: 'DOC_ILLEGIBLE' }} />);
    expect(screen.getByTestId('doc-status')).toHaveTextContent('REJECTED');
    expect(screen.getByTestId('doc-rejection')).toHaveTextContent('Document illegible');
  });
});

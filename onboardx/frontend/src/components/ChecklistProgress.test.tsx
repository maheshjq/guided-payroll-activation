import { describe, expect, it } from 'vitest';
import { render, screen } from '@testing-library/react';
import { ChecklistProgress } from './ChecklistProgress';

describe('ChecklistProgress', () => {
  it('AC-02 shows how many checklist items are ready and which are missing', () => {
    render(
      <ChecklistProgress
        checklist={[
          { item: 'ID_PROOF', satisfied: true, latest_document_id: 1, accepted_types: [] },
          { item: 'PHOTOGRAPH', satisfied: false, latest_document_id: null, accepted_types: [] },
        ]}
      />,
    );
    expect(screen.getByTestId('checklist-progress')).toHaveTextContent('1 of 2 items ready');
    expect(screen.getByRole('progressbar')).toHaveAttribute('aria-valuenow', '50');
    expect(screen.getByTestId('checklist-missing')).toHaveTextContent('Photograph');
  });
});

import { describe, expect, it, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { SampleDocuments } from './SampleDocuments';

describe('SampleDocuments', () => {
  it('AC-03 lists the classifier fixture files and creates a File with the chosen name', async () => {
    const onPick = vi.fn();
    render(<SampleDocuments onPick={onPick} />);
    expect(screen.getByRole('button', { name: 'pan_card.pdf' })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'blurry_aadhaar.jpg' })).toBeInTheDocument();
    await userEvent.setup().click(screen.getByRole('button', { name: 'holiday_photo.png' }));
    const file = onPick.mock.calls[0][0] as File;
    expect(file).toBeInstanceOf(File);
    expect(file.name).toBe('holiday_photo.png');
    expect(file.size).toBeGreaterThan(0);
  });

  it('AC-03 names the checklist item in the summary for screen readers', () => {
    render(<SampleDocuments onPick={vi.fn()} item="ID proof" />);
    expect(screen.getByText('Sample documents', { exact: false }).closest('summary')).toHaveTextContent(
      'Sample documents for ID proof',
    );
  });
});

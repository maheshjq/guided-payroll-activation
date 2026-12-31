import { describe, expect, it } from 'vitest';
import { render, screen } from '@testing-library/react';
import { StateBadge } from './StateBadge';
import { Timeline } from './Timeline';

describe('StateBadge and Timeline', () => {
  it('AC-04 shows a labelled, toned state badge', () => {
    render(<StateBadge state="MANUAL_REVIEW" />);
    const badge = screen.getByTestId('state-badge');
    expect(badge).toHaveTextContent('Manual review');
    expect(badge).toHaveClass('badge-warn');
    expect(badge).toHaveAttribute('data-state', 'MANUAL_REVIEW');
  });

  it('AC-08 lists timeline events with transitions, actors and detail', () => {
    render(
      <Timeline
        events={[
          { at: '2026-01-01T10:00:00Z', event: 'CASE_CREATED', from: null, to: 'INITIATED', actor: 'prospect', detail: null },
          { at: '2026-01-01T11:00:00Z', event: 'OVERRIDE', from: null, to: null, actor: 'compliance', detail: 'CLEARED_FALSE_POSITIVE' },
        ]}
      />,
    );
    const items = screen.getAllByTestId('timeline-event');
    expect(items).toHaveLength(2);
    expect(items[0]).toHaveTextContent('Case created');
    expect(items[0]).toHaveTextContent('Initiated');
    expect(items[1]).toHaveTextContent('compliance');
    expect(items[1]).toHaveTextContent('CLEARED_FALSE_POSITIVE');
  });
});

import { describe, expect, it } from 'vitest';
import { barPercent, funnelRows } from './reports';

describe('report helpers', () => {
  it('AC-10 orders the funnel by lifecycle and scales bars to the largest value', () => {
    const rows = funnelRows({ APPROVED: 1, INITIATED: 4, MANUAL_REVIEW: 1, DOCS_SUBMITTED: 3 });
    expect(rows.map((r) => r.state)).toEqual(['INITIATED', 'DOCS_SUBMITTED', 'MANUAL_REVIEW', 'APPROVED']);
    expect(rows[0].percent).toBe(100);
    expect(rows[1].percent).toBe(75);
    expect(rows[2].percent).toBe(25);
  });

  it('NFR-01 computes bar widths with integer division and no zero divisor', () => {
    expect(barPercent(1, 3)).toBe(33);
    expect(barPercent(0, 0)).toBe(0);
    expect(barPercent(5, 5)).toBe(100);
  });
});

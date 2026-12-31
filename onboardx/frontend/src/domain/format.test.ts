import { describe, expect, it } from 'vitest';
import { bpToPercent, formatDateTime, formatDuration } from './format';

describe('format helpers', () => {
  it('AC-03 converts basis points to a percentage with integer math', () => {
    expect(bpToPercent(9800)).toBe('98%');
    expect(bpToPercent(6200)).toBe('62%');
    expect(bpToPercent(0)).toBe('0%');
    expect(bpToPercent(10000)).toBe('100%');
  });

  it('NFR-01 keeps fractional basis points exact without floating point', () => {
    expect(bpToPercent(6250)).toBe('62.5%');
    expect(bpToPercent(9805)).toBe('98.05%');
    expect(bpToPercent(1)).toBe('0.01%');
  });

  it('formats durations in whole seconds and handles missing values', () => {
    expect(formatDuration(null)).toBe('n/a');
    expect(formatDuration(0)).toBe('0s');
    expect(formatDuration(75)).toBe('1m 15s');
    expect(formatDuration(3700)).toBe('1h 1m');
    expect(formatDuration(2 * 86400 + 3600)).toBe('2d 1h');
  });

  it('formats ISO timestamps deterministically in UTC', () => {
    expect(formatDateTime('2026-12-31T18:59:27Z')).toBe('2026-12-31 18:59 UTC');
    expect(formatDateTime(null)).toBe('n/a');
  });
});

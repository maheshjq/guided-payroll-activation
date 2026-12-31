import { describe, expect, it } from 'vitest';
import { commentError, parseInteger } from './forms';

describe('form helpers', () => {
  it('AC-08 requires an override comment of 10 to 500 characters', () => {
    expect(commentError('too short')).toBe('Comment must be 10 to 500 characters');
    expect(commentError('          ')).toBe('Comment must be 10 to 500 characters');
    expect(commentError('ten chars!')).toBeNull();
    expect(commentError('x'.repeat(500))).toBeNull();
    expect(commentError('x'.repeat(501))).not.toBeNull();
  });

  it('NFR-01 accepts only whole numbers for rule thresholds and points', () => {
    expect(parseInteger('30')).toBe(30);
    expect(parseInteger(' 55 ')).toBe(55);
    expect(parseInteger('-5')).toBe(-5);
    expect(parseInteger('3.5')).toBeNull();
    expect(parseInteger('1e3')).toBeNull();
    expect(parseInteger('')).toBeNull();
  });
});

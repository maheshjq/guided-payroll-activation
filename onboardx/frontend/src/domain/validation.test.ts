import { describe, expect, it } from 'vitest';
import { emptyLead, firstInvalidField, plainFieldError, validateLead } from './validation';

const TODAY = '2026-06-01';
const valid = {
  ...emptyLead(),
  full_name: 'Asha Test',
  email: 'asha@example.test',
  phone: '+919812345678',
  date_of_birth: '1995-01-01',
  product: 'SAVINGS',
  income_band: '3L_TO_10L',
  occupation_category: 'SALARIED',
  geography: 'DOMESTIC_METRO',
};

describe('lead validation', () => {
  it('AC-01 accepts valid lead details', () => {
    expect(validateLead(valid, TODAY)).toEqual({});
  });

  it('AC-01 rejects a short name, a bad email and a bad phone', () => {
    const errors = validateLead({ ...valid, full_name: 'A', email: 'a@b', phone: '12345' }, TODAY);
    expect(errors.full_name).toBe('must be 2 to 100 characters');
    expect(errors.email).toBe('must contain one @ and a dot in the domain');
    expect(errors.phone).toBe('must be 10 to 15 digits with an optional leading +');
  });

  it('AC-01 rejects emails with two @ or an empty domain part', () => {
    expect(validateLead({ ...valid, email: 'a@@b.co' }, TODAY).email).toBeDefined();
    expect(validateLead({ ...valid, email: 'a@b.' }, TODAY).email).toBeDefined();
    expect(validateLead({ ...valid, email: '@b.co' }, TODAY).email).toBeDefined();
  });

  it('AC-01 requires a date of birth in the past', () => {
    expect(validateLead({ ...valid, date_of_birth: '2026-06-01' }, TODAY).date_of_birth).toBe('must be in the past');
    expect(validateLead({ ...valid, date_of_birth: 'not-a-date' }, TODAY).date_of_birth).toBe(
      'must be an ISO date (YYYY-MM-DD)',
    );
  });

  it('AC-01.3 rejects an unknown product and missing enumerations', () => {
    const errors = validateLead({ ...valid, product: 'GOLD', geography: '' }, TODAY);
    expect(errors.product).toBe('Select a product');
    expect(errors.geography).toBe('Select a geography');
  });

  it('AC-01 picks the first invalid field in form order', () => {
    expect(firstInvalidField({ geography: 'x', email: 'y' })).toBe('email');
    expect(firstInvalidField({})).toBeNull();
  });

  it('AC-01.3 replaces server enum messages with plain wording', () => {
    expect(plainFieldError('income_band', 'must be one of BELOW_3L, 3L_TO_10L')).toBe('Select an income band');
    expect(plainFieldError('full_name', 'must be 2 to 100 characters')).toBe('must be 2 to 100 characters');
    expect(plainFieldError('geography', 'is required')).toBe('is required');
  });
});

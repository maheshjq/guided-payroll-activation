import type { LeadInput } from '../api/types';
import { GEOGRAPHIES, INCOME_BANDS, OCCUPATION_CATEGORIES, PRODUCTS } from './constants';

export type LeadErrors = Partial<Record<keyof LeadInput, string>>;

export function emptyLead(): LeadInput {
  return {
    full_name: '',
    email: '',
    phone: '',
    date_of_birth: '',
    product: 'SAVINGS',
    income_band: '',
    occupation_category: '',
    geography: '',
  };
}

function validEmail(value: string): boolean {
  const parts = value.split('@');
  if (parts.length !== 2) return false;
  const [local, domain] = parts;
  if (!local || !domain.includes('.')) return false;
  return domain.split('.').every((p) => p.length > 0);
}

function isIsoDate(value: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const [y, m, d] = value.split('-').map(Number);
  const probe = new Date(Date.UTC(y, m - 1, d));
  return probe.getUTCFullYear() === y && probe.getUTCMonth() === m - 1 && probe.getUTCDate() === d;
}

const ENUMS: [keyof LeadInput, readonly string[]][] = [
  ['product', PRODUCTS],
  ['income_band', INCOME_BANDS],
  ['occupation_category', OCCUPATION_CATEGORIES],
  ['geography', GEOGRAPHIES],
];

/** Mirrors lead-capture_spec.md and the backend messages. `today` is an ISO date. */
export function validateLead(lead: LeadInput, today: string): LeadErrors {
  const errors: LeadErrors = {};
  const name = lead.full_name.trim();
  if (name.length < 2 || name.length > 100) errors.full_name = 'must be 2 to 100 characters';
  if (!validEmail(lead.email.trim())) errors.email = 'must contain one @ and a dot in the domain';
  if (!/^\+?\d{10,15}$/.test(lead.phone.trim())) errors.phone = 'must be 10 to 15 digits with an optional leading +';
  const dob = lead.date_of_birth.trim();
  if (!isIsoDate(dob)) errors.date_of_birth = 'must be an ISO date (YYYY-MM-DD)';
  else if (dob >= today) errors.date_of_birth = 'must be in the past';
  for (const [field, allowed] of ENUMS) {
    if (!allowed.includes(lead[field])) errors[field] = `must be one of ${allowed.join(', ')}`;
  }
  return errors;
}

export function todayIso(now: Date = new Date()): string {
  return now.toISOString().slice(0, 10);
}

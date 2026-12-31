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

/** Plain-language messages for the select fields (WCAG 3.3.3): no internal codes. */
export const SELECT_MESSAGES: Partial<Record<keyof LeadInput, string>> = {
  product: 'Select a product',
  income_band: 'Select an income band',
  occupation_category: 'Select an occupation',
  geography: 'Select a geography',
};

/** Field order on the form, used to move focus to the first invalid field. */
export const LEAD_FIELD_ORDER: (keyof LeadInput)[] = [
  'full_name',
  'email',
  'phone',
  'date_of_birth',
  'product',
  'income_band',
  'occupation_category',
  'geography',
];

export function firstInvalidField(errors: Partial<Record<string, string | undefined>>): keyof LeadInput | null {
  return LEAD_FIELD_ORDER.find((f) => errors[f]) ?? null;
}

/** Replaces a server enum message ("must be one of A, B") with the plain message for that field. */
export function plainFieldError(field: string, message: string): string {
  const plain = SELECT_MESSAGES[field as keyof LeadInput];
  return plain && message.startsWith('must be one of') ? plain : message;
}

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
    if (!allowed.includes(lead[field])) errors[field] = SELECT_MESSAGES[field];
  }
  return errors;
}

export function todayIso(now: Date = new Date()): string {
  return now.toISOString().slice(0, 10);
}

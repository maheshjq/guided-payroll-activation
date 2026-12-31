import type { CaseState } from '../api/types';

const STATE_LABELS: Record<string, string> = {
  INITIATED: 'Initiated',
  DOCS_SUBMITTED: 'Documents submitted',
  SCREENED: 'Screened',
  CLASSIFIED: 'Classified',
  MANUAL_REVIEW: 'Manual review',
  APPROVED: 'Approved',
  REJECTED: 'Rejected',
};

const REASON_LABELS: Record<string, string> = {
  AML_WATCHLIST_HIT: 'Sanctions watchlist hit',
  PEP_MATCH: 'Politically exposed person match',
  AMBIGUOUS_CLASSIFICATION: 'Low confidence classification',
  RISK_BAND_MEDIUM: 'Medium risk band',
  RISK_BAND_HIGH: 'High risk band',
  AGE_BELOW_MINIMUM: 'Applicant under 18',
  DOC_ILLEGIBLE: 'Document illegible',
  DOC_EXPIRED: 'Document expired',
  DOC_MISMATCH: 'Document does not match',
  DOC_INCOMPLETE: 'Document incomplete',
  CLEARED_FALSE_POSITIVE: 'Cleared as false positive',
  RISK_ACCEPTED_EDD: 'Risk accepted with enhanced due diligence',
  CONFIRMED_WATCHLIST_MATCH: 'Confirmed watchlist match',
  INSUFFICIENT_DOCUMENTATION: 'Insufficient documentation',
  POLICY_DECLINE: 'Policy decline',
};

const FLAG_LABELS: Record<string, string> = {
  UNRECOGNISED_DOCUMENT: 'Unrecognised document',
  DOCUMENT_TYPE_MISMATCH: 'Document type not accepted for this item',
  AMBIGUOUS_CLASSIFICATION: 'Low confidence classification',
};

/** Readable labels for products and lead enumerations; the code stays visible beside them for staff. */
const CODE_LABELS: Record<string, string> = {
  SAVINGS: 'Savings',
  CURRENT: 'Current',
  NRE: 'NRE',
  BELOW_3L: 'Below 3 lakh',
  '3L_TO_10L': '3 to 10 lakh',
  '10L_TO_25L': '10 to 25 lakh',
  ABOVE_25L: 'Above 25 lakh',
  CASH_INTENSIVE_BUSINESS: 'Cash-intensive business',
  FATF_GREY_LIST: 'FATF grey list',
  FATF_BLACK_LIST: 'FATF black list',
  SANCTIONS: 'Sanctions',
  PEP: 'Politically exposed person',
};

/** "SOME_CODE" to "Some code"; keeps tokens with digits as written. */
export function humanise(code: string): string {
  const words = code.split('_').map((w) => (/\d/.test(w) ? w : w.toLowerCase()));
  const text = words.join(' ');
  return text.charAt(0).toUpperCase() + text.slice(1);
}

export function stateLabel(state: CaseState | string): string {
  return STATE_LABELS[state] ?? humanise(state);
}

export type Tone = 'good' | 'bad' | 'warn' | 'neutral';

export function stateTone(state: CaseState | string): Tone {
  if (state === 'APPROVED') return 'good';
  if (state === 'REJECTED') return 'bad';
  if (state === 'MANUAL_REVIEW') return 'warn';
  return 'neutral';
}

export function reasonLabel(code: string): string {
  return REASON_LABELS[code] ?? humanise(code);
}

export function flagLabel(flag: string): string {
  return FLAG_LABELS[flag] ?? humanise(flag);
}

export function itemLabel(item: string): string {
  return item === 'ID_PROOF' ? 'ID proof' : humanise(item);
}

/** Readable label for a product, income band, occupation, geography or list type code. */
export function codeLabel(code: string): string {
  return CODE_LABELS[code] ?? humanise(code);
}

/** True when the value looks like an internal code (upper case with underscores or digits). */
export function isCode(value: string): boolean {
  return /^[A-Z0-9]+(_[A-Z0-9]+)*$/.test(value) && /[A-Z]/.test(value);
}

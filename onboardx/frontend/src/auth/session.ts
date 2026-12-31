// Tokens live in sessionStorage only. No prospect PII is stored in the browser.
import type { StaffRole } from '../api/types';

export interface StaffSession {
  token: string;
  role: StaffRole;
  username: string;
}

export interface ProspectSession {
  caseId: string;
  token: string;
}

const STAFF_KEY = 'onboardx.staff';
const PROSPECT_KEY = 'onboardx.prospect';
const ROLES: readonly string[] = ['KYC_ANALYST', 'COMPLIANCE_OFFICER', 'ADMIN'];

function read(key: string): Record<string, unknown> | null {
  const raw = sessionStorage.getItem(key);
  if (!raw) return null;
  try {
    const value: unknown = JSON.parse(raw);
    return value && typeof value === 'object' ? (value as Record<string, unknown>) : null;
  } catch {
    return null;
  }
}

export function loadStaff(): StaffSession | null {
  const v = read(STAFF_KEY);
  if (!v || typeof v.token !== 'string' || typeof v.username !== 'string' || !ROLES.includes(String(v.role))) {
    return null;
  }
  return { token: v.token, role: v.role as StaffRole, username: v.username };
}

export function saveStaff(session: StaffSession): void {
  sessionStorage.setItem(STAFF_KEY, JSON.stringify(session));
}

export function clearStaff(): void {
  sessionStorage.removeItem(STAFF_KEY);
}

export function loadProspect(): ProspectSession | null {
  const v = read(PROSPECT_KEY);
  if (!v || typeof v.caseId !== 'string' || typeof v.token !== 'string') return null;
  return { caseId: v.caseId, token: v.token };
}

export function saveProspect(session: ProspectSession): void {
  sessionStorage.setItem(PROSPECT_KEY, JSON.stringify(session));
}

export function clearProspect(): void {
  sessionStorage.removeItem(PROSPECT_KEY);
}

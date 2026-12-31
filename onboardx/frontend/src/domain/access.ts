import type { Role } from '../api/types';

export type Area = 'prospect' | 'analyst' | 'compliance' | 'admin' | 'reports';

const AREAS: Record<Role, Area[]> = {
  PROSPECT: ['prospect'],
  KYC_ANALYST: ['analyst'],
  COMPLIANCE_OFFICER: ['compliance'],
  ADMIN: ['admin', 'reports'],
};

const NAV: Record<Area, { to: string; label: string }> = {
  prospect: { to: '/case', label: 'My application' },
  analyst: { to: '/analyst', label: 'Analyst workbench' },
  compliance: { to: '/compliance', label: 'Compliance queue' },
  admin: { to: '/admin', label: 'Admin console' },
  reports: { to: '/reports', label: 'Reports' },
};

export function canAccess(role: Role | null | undefined, area: Area): boolean {
  return role ? AREAS[role].includes(area) : false;
}

export function navFor(role: Role): { to: string; label: string }[] {
  return AREAS[role].map((a) => NAV[a]);
}

export function homeFor(role: Role): string {
  return NAV[AREAS[role][0]].to;
}

export function roleLabel(role: Role): string {
  return {
    PROSPECT: 'Prospect',
    KYC_ANALYST: 'KYC analyst',
    COMPLIANCE_OFFICER: 'Compliance officer',
    ADMIN: 'Admin',
  }[role];
}

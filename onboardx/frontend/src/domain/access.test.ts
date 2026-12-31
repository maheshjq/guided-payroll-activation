import { describe, expect, it } from 'vitest';
import { canAccess, homeFor, navFor } from './access';

describe('role access', () => {
  it('NFR-04 lets each staff role reach only its own area', () => {
    expect(canAccess('KYC_ANALYST', 'analyst')).toBe(true);
    expect(canAccess('KYC_ANALYST', 'compliance')).toBe(false);
    expect(canAccess('COMPLIANCE_OFFICER', 'compliance')).toBe(true);
    expect(canAccess('COMPLIANCE_OFFICER', 'admin')).toBe(false);
    expect(canAccess('ADMIN', 'reports')).toBe(true);
    expect(canAccess('ADMIN', 'analyst')).toBe(false);
    expect(canAccess(null, 'analyst')).toBe(false);
  });

  it('AC-10.3 keeps reports for admins only', () => {
    expect(canAccess('KYC_ANALYST', 'reports')).toBe(false);
    expect(canAccess('COMPLIANCE_OFFICER', 'reports')).toBe(false);
  });

  it('sends each role to its home page and hides other routes', () => {
    expect(homeFor('KYC_ANALYST')).toBe('/analyst');
    expect(homeFor('COMPLIANCE_OFFICER')).toBe('/compliance');
    expect(homeFor('ADMIN')).toBe('/admin');
    expect(navFor('ADMIN').map((n) => n.to)).toEqual(['/admin', '/reports']);
    expect(navFor('KYC_ANALYST').map((n) => n.to)).toEqual(['/analyst']);
  });
});

import { describe, expect, it } from 'vitest';
import { clearProspect, clearStaff, loadProspect, loadStaff, saveProspect, saveStaff } from './session';

describe('session storage', () => {
  it('AC-01.4 keeps the case-scoped prospect token in sessionStorage only', () => {
    saveProspect({ caseId: 'OBX-000001', token: 'ptok' });
    expect(loadProspect()).toEqual({ caseId: 'OBX-000001', token: 'ptok' });
    expect(localStorage.length).toBe(0);
    clearProspect();
    expect(loadProspect()).toBeNull();
  });

  it('NFR-04 stores the staff token with its role and clears it on logout', () => {
    saveStaff({ token: 'stok', role: 'KYC_ANALYST', username: 'analyst' });
    expect(loadStaff()?.role).toBe('KYC_ANALYST');
    clearStaff();
    expect(loadStaff()).toBeNull();
  });

  it('ignores corrupted session values', () => {
    sessionStorage.setItem('onboardx.staff', '{not json');
    sessionStorage.setItem('onboardx.prospect', '{"caseId":1}');
    expect(loadStaff()).toBeNull();
    expect(loadProspect()).toBeNull();
  });
});

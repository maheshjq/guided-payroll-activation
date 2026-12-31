import { createContext, useCallback, useContext, useMemo, useState, type ReactNode } from 'react';
import type { Role } from '../api/types';
import {
  clearProspect,
  clearStaff,
  loadProspect,
  loadStaff,
  saveProspect,
  saveStaff,
  type ProspectSession,
  type StaffSession,
} from './session';

interface AuthValue {
  staff: StaffSession | null;
  prospect: ProspectSession | null;
  role: Role | null;
  signInStaff: (s: StaffSession) => void;
  startProspect: (p: ProspectSession) => void;
  logout: () => void;
}

const AuthContext = createContext<AuthValue | null>(null);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [staff, setStaff] = useState<StaffSession | null>(() => loadStaff());
  const [prospect, setProspect] = useState<ProspectSession | null>(() => loadProspect());

  const signInStaff = useCallback((s: StaffSession) => {
    clearProspect();
    setProspect(null);
    saveStaff(s);
    setStaff(s);
  }, []);

  const startProspect = useCallback((p: ProspectSession) => {
    clearStaff();
    setStaff(null);
    saveProspect(p);
    setProspect(p);
  }, []);

  const logout = useCallback(() => {
    clearStaff();
    clearProspect();
    setStaff(null);
    setProspect(null);
  }, []);

  const value = useMemo<AuthValue>(
    () => ({
      staff,
      prospect,
      role: staff ? staff.role : prospect ? 'PROSPECT' : null,
      signInStaff,
      startProspect,
      logout,
    }),
    [staff, prospect, signInStaff, startProspect, logout],
  );
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth(): AuthValue {
  const value = useContext(AuthContext);
  if (!value) throw new Error('useAuth must be used inside AuthProvider');
  return value;
}

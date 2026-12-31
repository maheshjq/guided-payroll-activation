import type { ReactNode } from 'react';
import { Link, Navigate } from 'react-router-dom';
import { canAccess, homeFor, type Area } from '../domain/access';
import { useAuth } from './AuthContext';

export function RequireArea({ area, children }: { area: Area; children: ReactNode }) {
  const { role } = useAuth();
  if (!role) return <Navigate to={area === 'prospect' ? '/' : '/login'} replace />;
  if (!canAccess(role, area)) {
    return (
      <section className="panel" data-testid="forbidden" role="alert">
        <h1>Access denied</h1>
        <p>Your role cannot open this page.</p>
        <Link to={homeFor(role)}>Go to your home page</Link>
      </section>
    );
  }
  return <>{children}</>;
}

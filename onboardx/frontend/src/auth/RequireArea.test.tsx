import { describe, expect, it } from 'vitest';
import { render, screen } from '@testing-library/react';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { AuthProvider } from './AuthContext';
import { RequireArea } from './RequireArea';
import { saveProspect, saveStaff } from './session';

function renderAt(path: string) {
  return render(
    <AuthProvider>
      <MemoryRouter initialEntries={[path]}>
        <Routes>
          <Route path="/login" element={<p>login page</p>} />
          <Route path="/" element={<p>landing page</p>} />
          <Route
            path="/compliance"
            element={
              <RequireArea area="compliance">
                <p>compliance page</p>
              </RequireArea>
            }
          />
          <Route
            path="/case"
            element={
              <RequireArea area="prospect">
                <p>case page</p>
              </RequireArea>
            }
          />
        </Routes>
      </MemoryRouter>
    </AuthProvider>,
  );
}

describe('RequireArea route guard', () => {
  it('NFR-04 sends an anonymous visitor to the staff login', () => {
    renderAt('/compliance');
    expect(screen.getByText('login page')).toBeInTheDocument();
  });

  it('AC-08.2 shows a forbidden notice when an analyst opens the compliance page', () => {
    saveStaff({ token: 't', role: 'KYC_ANALYST', username: 'analyst' });
    renderAt('/compliance');
    expect(screen.getByTestId('forbidden')).toBeInTheDocument();
    expect(screen.queryByText('compliance page')).not.toBeInTheDocument();
  });

  it('NFR-04 lets a compliance officer open the compliance page', () => {
    saveStaff({ token: 't', role: 'COMPLIANCE_OFFICER', username: 'compliance' });
    renderAt('/compliance');
    expect(screen.getByText('compliance page')).toBeInTheDocument();
  });

  it('AC-01.4 lets a prospect with a case token open their case and sends others to the landing page', () => {
    renderAt('/case');
    expect(screen.getByText('landing page')).toBeInTheDocument();
  });

  it('AC-01.4 renders the case page with a stored prospect token', () => {
    saveProspect({ caseId: 'OBX-000001', token: 'p' });
    renderAt('/case');
    expect(screen.getByText('case page')).toBeInTheDocument();
  });
});

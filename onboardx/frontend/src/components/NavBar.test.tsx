import { describe, expect, it } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { AuthProvider } from '../auth/AuthContext';
import { saveStaff } from '../auth/session';
import { NavBar } from './NavBar';

function renderNav() {
  return render(
    <AuthProvider>
      <MemoryRouter>
        <NavBar />
      </MemoryRouter>
    </AuthProvider>,
  );
}

describe('NavBar', () => {
  it('NFR-04 shows the role and only the routes the role may use', () => {
    saveStaff({ token: 't', role: 'ADMIN', username: 'admin' });
    renderNav();
    expect(screen.getByTestId('role-label')).toHaveTextContent('Admin');
    expect(screen.getByRole('link', { name: 'Reports' })).toBeInTheDocument();
    expect(screen.queryByRole('link', { name: 'Compliance queue' })).not.toBeInTheDocument();
  });

  it('logs out and returns to the anonymous navigation', async () => {
    saveStaff({ token: 't', role: 'KYC_ANALYST', username: 'analyst' });
    renderNav();
    await userEvent.setup().click(screen.getByRole('button', { name: 'Log out' }));
    expect(screen.queryByTestId('role-label')).not.toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Staff login' })).toBeInTheDocument();
    expect(sessionStorage.getItem('onboardx.staff')).toBeNull();
  });
});

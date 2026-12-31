import { describe, expect, it } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { Link, MemoryRouter, Route, Routes } from 'react-router-dom';
import { RouteFocus } from './RouteFocus';

function renderApp() {
  return render(
    <MemoryRouter initialEntries={['/']}>
      <RouteFocus />
      <Link to="/reports">Reports</Link>
      <main id="main" tabIndex={-1}>
        <Routes>
          <Route path="/" element={<h1>Home</h1>} />
          <Route path="/reports" element={<h1>Reports</h1>} />
        </Routes>
      </main>
    </MemoryRouter>,
  );
}

describe('RouteFocus', () => {
  it('AC-10 sets the title and moves focus to main after navigation', async () => {
    renderApp();
    expect(document.title).toBe('Home - OnboardX');
    expect(screen.getByRole('main')).not.toHaveFocus();
    await userEvent.setup().click(screen.getByRole('link', { name: 'Reports' }));
    expect(document.title).toBe('Reports - OnboardX');
    expect(screen.getByRole('main')).toHaveFocus();
  });
});

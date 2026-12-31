import { Link, NavLink, useNavigate } from 'react-router-dom';
import { useAuth } from '../auth/AuthContext';
import { navFor, roleLabel } from '../domain/access';

export function NavBar() {
  const { role, staff, logout } = useAuth();
  const navigate = useNavigate();
  const links = role ? navFor(role) : [
    { to: '/apply', label: 'Apply' },
    { to: '/login', label: 'Staff login' },
  ];

  function handleLogout() {
    logout();
    navigate('/');
  }

  return (
    <header className="topbar">
      <Link to="/" className="brand" aria-label="OnboardX home">
        OnboardX
      </Link>
      <nav aria-label="Main" className="nav">
        <ul>
          {links.map((l) => (
            <li key={l.to}>
              <NavLink to={l.to}>{l.label}</NavLink>
            </li>
          ))}
        </ul>
      </nav>
      {role && (
        <div className="session">
          <span className="role" data-testid="role-label">
            {roleLabel(role)}
            {staff ? ` (${staff.username})` : ''}
          </span>
          <button type="button" className="btn btn-small" onClick={handleLogout}>
            Log out
          </button>
        </div>
      )}
    </header>
  );
}

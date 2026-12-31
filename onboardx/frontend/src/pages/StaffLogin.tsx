import { useState, type FormEvent } from 'react';
import { useNavigate } from 'react-router-dom';
import { login } from '../api/client';
import { useAuth } from '../auth/AuthContext';
import { ErrorBanner } from '../components/ErrorBanner';
import { homeFor } from '../domain/access';

const DEMO_USERS = [
  { username: 'analyst', password: 'analyst123', label: 'KYC analyst' },
  { username: 'compliance', password: 'compliance123', label: 'Compliance officer' },
  { username: 'admin', password: 'admin123', label: 'Admin' },
];

export function StaffLogin() {
  const { signInStaff } = useAuth();
  const navigate = useNavigate();
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState<unknown>(null);
  const [busy, setBusy] = useState(false);

  async function handleSubmit(e: FormEvent) {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const res = await login(username, password);
      signInStaff({ token: res.token, role: res.role, username: res.username });
      navigate(homeFor(res.role));
    } catch (err) {
      setError(err);
    } finally {
      setBusy(false);
    }
  }

  return (
    <section className="panel narrow" data-testid="login-page">
      <h1>Staff login</h1>
      <ErrorBanner error={error} />
      <form className="form-grid single" onSubmit={handleSubmit}>
        <div className="field">
          <label htmlFor="username">Username</label>
          <input id="username" autoComplete="username" value={username} onChange={(e) => setUsername(e.target.value)} />
        </div>
        <div className="field">
          <label htmlFor="password">Password</label>
          <input
            id="password"
            type="password"
            autoComplete="current-password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
        </div>
        <div className="form-actions">
          <button type="submit" className="btn btn-primary" disabled={busy}>
            Log in
          </button>
        </div>
      </form>
      <h2>Demo users</h2>
      <ul className="demo-users">
        {DEMO_USERS.map((u) => (
          <li key={u.username}>
            <button
              type="button"
              className="btn btn-small"
              onClick={() => {
                setUsername(u.username);
                setPassword(u.password);
              }}
            >
              Use {u.label}
            </button>{' '}
            <code>{u.username}</code>
          </li>
        ))}
      </ul>
    </section>
  );
}

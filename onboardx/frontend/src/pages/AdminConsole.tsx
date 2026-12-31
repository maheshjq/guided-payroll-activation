import { useState, type FormEvent, type ReactNode } from 'react';
import {
  addWatchlistEntry,
  createChecklist,
  createRuleDraft,
  createUser,
  listChecklists,
  listRuleVersions,
  listUsers,
  listWatchlist,
  publishRuleVersion,
  updateRuleVersion,
} from '../api/client';
import type { RulePoints, RuleVersion } from '../api/types';
import { useAuth } from '../auth/AuthContext';
import { ErrorBanner } from '../components/ErrorBanner';
import { useLoad } from '../components/useLoad';
import { CHECKLIST_ITEMS, LIST_TYPES, PRODUCTS, STAFF_ROLES } from '../domain/constants';
import { formatDateTime } from '../domain/format';
import { humanise, itemLabel } from '../domain/labels';

/** Parses a whole-number input; returns null for anything that is not an integer (NFR-01). */
export function parseInteger(value: string): number | null {
  return /^-?\d+$/.test(value.trim()) ? Number(value.trim()) : null;
}

function useAction() {
  const [error, setError] = useState<unknown>(null);
  const [busy, setBusy] = useState(false);
  async function run(fn: () => Promise<unknown>) {
    setBusy(true);
    setError(null);
    try {
      await fn();
      return true;
    } catch (err) {
      setError(err);
      return false;
    } finally {
      setBusy(false);
    }
  }
  return { error, busy, run };
}

function Section({ id, title, children }: { id: string; title: string; children: ReactNode }) {
  return (
    <section className="panel" id={id} data-testid={`admin-${id}`} aria-labelledby={`${id}-title`}>
      <h2 id={`${id}-title`}>{title}</h2>
      {children}
    </section>
  );
}

function Checklists({ token }: { token: string }) {
  const list = useLoad(() => listChecklists(token), 'checklists');
  const action = useAction();
  const [product, setProduct] = useState<string>('SAVINGS');
  const [items, setItems] = useState<string[]>(['ID_PROOF', 'ADDRESS_PROOF', 'PHOTOGRAPH']);

  async function submit(e: FormEvent) {
    e.preventDefault();
    if (await action.run(() => createChecklist(product, items, token))) await list.reload();
  }

  return (
    <Section id="checklists" title="Checklists">
      <ErrorBanner error={list.error} />
      <div className="table-wrap">
        <table className="table">
          <thead>
            <tr>
              <th scope="col">Product</th>
              <th scope="col">Version</th>
              <th scope="col">Items</th>
              <th scope="col">Created</th>
            </tr>
          </thead>
          <tbody>
            {list.data?.map((c) => (
              <tr key={c.checklist_version_id}>
                <td>{c.product}</td>
                <td>{c.version}</td>
                <td>{c.items.map((i) => itemLabel(i.item)).join(', ')}</td>
                <td data-testid="timestamp">{formatDateTime(c.created_at)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <form onSubmit={(e) => void submit(e)} className="form-grid">
        <div className="field">
          <label htmlFor="checklist-product">Product</label>
          <select id="checklist-product" value={product} onChange={(e) => setProduct(e.target.value)}>
            {PRODUCTS.map((p) => (
              <option key={p}>{p}</option>
            ))}
          </select>
        </div>
        <fieldset className="field wide">
          <legend>Items</legend>
          <div className="checks">
            {CHECKLIST_ITEMS.map((i) => (
              <label key={i} className="radio">
                <input
                  type="checkbox"
                  checked={items.includes(i)}
                  onChange={(e) => setItems((cur) => (e.target.checked ? [...cur, i] : cur.filter((x) => x !== i)))}
                />
                {itemLabel(i)}
              </label>
            ))}
          </div>
        </fieldset>
        <div className="form-actions">
          <button className="btn" type="submit" disabled={action.busy}>
            Publish new checklist version
          </button>
        </div>
      </form>
      <ErrorBanner error={action.error} />
    </Section>
  );
}

function RuleEditor({ rule, token, onSaved }: { rule: RuleVersion; token: string; onSaved: () => Promise<void> }) {
  const [lowMax, setLowMax] = useState(String(rule.low_max));
  const [mediumMax, setMediumMax] = useState(String(rule.medium_max));
  const [points, setPoints] = useState<Record<string, Record<string, string>>>(() =>
    Object.fromEntries(
      Object.entries(rule.points).map(([f, vals]) => [f, Object.fromEntries(Object.entries(vals).map(([k, v]) => [k, String(v)]))]),
    ),
  );
  const [invalid, setInvalid] = useState<string | null>(null);
  const action = useAction();
  const prefix = `rule-${rule.version_id}`;

  function collect(): { low_max: number; medium_max: number; points: RulePoints } | null {
    const low = parseInteger(lowMax);
    const med = parseInteger(mediumMax);
    const out: RulePoints = {};
    for (const [factor, vals] of Object.entries(points)) {
      out[factor] = {};
      for (const [k, v] of Object.entries(vals)) {
        const n = parseInteger(v);
        if (n === null) return null;
        out[factor][k] = n;
      }
    }
    if (low === null || med === null) return null;
    return { low_max: low, medium_max: med, points: out };
  }

  async function save() {
    const body = collect();
    if (!body) {
      setInvalid('All thresholds and points must be whole numbers.');
      return;
    }
    setInvalid(null);
    if (await action.run(() => updateRuleVersion(rule.version_id, body, token))) await onSaved();
  }

  async function publish() {
    if (await action.run(() => publishRuleVersion(rule.version_id, token))) await onSaved();
  }

  return (
    <div className="rule-editor" data-testid={`rule-editor-${rule.version_id}`}>
      <div className="form-grid">
        <div className="field">
          <label htmlFor={`${prefix}-low`}>LOW up to (low_max)</label>
          <input id={`${prefix}-low`} inputMode="numeric" value={lowMax} onChange={(e) => setLowMax(e.target.value)} />
        </div>
        <div className="field">
          <label htmlFor={`${prefix}-medium`}>MEDIUM up to (medium_max)</label>
          <input id={`${prefix}-medium`} inputMode="numeric" value={mediumMax} onChange={(e) => setMediumMax(e.target.value)} />
        </div>
      </div>
      <div className="points-grid">
        {Object.entries(points).map(([factor, vals]) => (
          <fieldset key={factor} className="points-group">
            <legend>{humanise(factor)}</legend>
            {Object.entries(vals).map(([k, v]) => {
              const id = `${prefix}-${factor}-${k}`;
              return (
                <div className="field inline" key={k}>
                  <label htmlFor={id}>{k}</label>
                  <input
                    id={id}
                    inputMode="numeric"
                    className="num"
                    value={v}
                    onChange={(e) => setPoints((p) => ({ ...p, [factor]: { ...p[factor], [k]: e.target.value } }))}
                  />
                </div>
              );
            })}
          </fieldset>
        ))}
      </div>
      {invalid && (
        <p className="field-error" role="alert">
          {invalid}
        </p>
      )}
      <div className="form-actions">
        <button type="button" className="btn" onClick={() => void save()} disabled={action.busy}>
          Save draft
        </button>
        <button type="button" className="btn btn-primary" onClick={() => void publish()} disabled={action.busy}>
          Publish
        </button>
      </div>
      <ErrorBanner error={action.error} />
    </div>
  );
}

function RuleReadOnly({ rule }: { rule: RuleVersion }) {
  return (
    <div data-testid={`rule-readonly-${rule.version_id}`}>
      <p>
        LOW up to {rule.low_max}, MEDIUM up to {rule.medium_max}, HIGH above.
      </p>
      <div className="points-grid">
        {Object.entries(rule.points).map(([factor, vals]) => (
          <table key={factor} className="table compact">
            <caption>{humanise(factor)}</caption>
            <tbody>
              {Object.entries(vals).map(([k, v]) => (
                <tr key={k}>
                  <th scope="row">{k}</th>
                  <td>{v}</td>
                </tr>
              ))}
            </tbody>
          </table>
        ))}
      </div>
    </div>
  );
}

function RuleVersions({ token }: { token: string }) {
  const list = useLoad(() => listRuleVersions(token), 'rules');
  const action = useAction();
  const [name, setName] = useState('');

  async function createDraft(e: FormEvent) {
    e.preventDefault();
    if (await action.run(() => createRuleDraft(name.trim(), token))) {
      setName('');
      await list.reload();
    }
  }

  return (
    <Section id="rules" title="Risk rule versions">
      <ErrorBanner error={list.error} />
      {list.data?.map((r) => (
        <details key={r.version_id} className="rule" open={r.status === 'DRAFT'}>
          <summary>
            <strong>{r.name}</strong> <span className={`badge badge-${r.status === 'DRAFT' ? 'warn' : 'good'}`}>{r.status}</span>{' '}
            {r.published_at && (
              <span className="muted" data-testid="timestamp">
                published {formatDateTime(r.published_at)}
              </span>
            )}
          </summary>
          {r.status === 'DRAFT' ? <RuleEditor rule={r} token={token} onSaved={list.reload} /> : <RuleReadOnly rule={r} />}
        </details>
      ))}
      <form onSubmit={(e) => void createDraft(e)} className="form-row">
        <div className="field inline">
          <label htmlFor="draft-name">New draft name</label>
          <input id="draft-name" value={name} onChange={(e) => setName(e.target.value)} />
        </div>
        <button type="submit" className="btn" disabled={action.busy || !name.trim()}>
          Create draft from active version
        </button>
      </form>
      <ErrorBanner error={action.error} />
    </Section>
  );
}

function Watchlist({ token }: { token: string }) {
  const list = useLoad(() => listWatchlist(token), 'watchlist');
  const action = useAction();
  const [fullName, setFullName] = useState('');
  const [listType, setListType] = useState<string>('SANCTIONS');
  const [source, setSource] = useState('SYNTHETIC-ADMIN-ENTRY');

  async function submit(e: FormEvent) {
    e.preventDefault();
    if (await action.run(() => addWatchlistEntry(fullName.trim(), listType, source.trim(), token))) {
      setFullName('');
      await list.reload();
    }
  }

  return (
    <Section id="watchlist" title="Watchlist">
      <ErrorBanner error={list.error} />
      <div className="table-wrap">
        <table className="table" data-testid="watchlist-table">
          <thead>
            <tr>
              <th scope="col">Entry</th>
              <th scope="col">Name</th>
              <th scope="col">List</th>
              <th scope="col">Source</th>
            </tr>
          </thead>
          <tbody>
            {list.data?.map((w) => (
              <tr key={w.entry_id}>
                <td>{w.entry_id}</td>
                <td>{w.full_name}</td>
                <td>{w.list_type}</td>
                <td>{w.source}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <form onSubmit={(e) => void submit(e)} className="form-grid">
        <div className="field">
          <label htmlFor="wl-name">Full name</label>
          <input id="wl-name" value={fullName} onChange={(e) => setFullName(e.target.value)} />
        </div>
        <div className="field">
          <label htmlFor="wl-type">List type</label>
          <select id="wl-type" value={listType} onChange={(e) => setListType(e.target.value)}>
            {LIST_TYPES.map((t) => (
              <option key={t}>{t}</option>
            ))}
          </select>
        </div>
        <div className="field">
          <label htmlFor="wl-source">Source</label>
          <input id="wl-source" value={source} onChange={(e) => setSource(e.target.value)} />
        </div>
        <div className="form-actions">
          <button type="submit" className="btn" disabled={action.busy || !fullName.trim()}>
            Add entry
          </button>
        </div>
      </form>
      <ErrorBanner error={action.error} />
    </Section>
  );
}

function Users({ token }: { token: string }) {
  const list = useLoad(() => listUsers(token), 'users');
  const action = useAction();
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [role, setRole] = useState<string>('KYC_ANALYST');

  async function submit(e: FormEvent) {
    e.preventDefault();
    if (await action.run(() => createUser(username.trim(), password, role, token))) {
      setUsername('');
      setPassword('');
      await list.reload();
    }
  }

  return (
    <Section id="users" title="Staff users">
      <ErrorBanner error={list.error} />
      <div className="table-wrap">
        <table className="table" data-testid="users-table">
          <thead>
            <tr>
              <th scope="col">Username</th>
              <th scope="col">Role</th>
              <th scope="col">Created</th>
            </tr>
          </thead>
          <tbody>
            {list.data?.map((u) => (
              <tr key={u.username}>
                <td>{u.username}</td>
                <td>{humanise(u.role)}</td>
                <td data-testid="timestamp">{formatDateTime(u.created_at)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <form onSubmit={(e) => void submit(e)} className="form-grid">
        <div className="field">
          <label htmlFor="user-name">Username</label>
          <input id="user-name" autoComplete="off" value={username} onChange={(e) => setUsername(e.target.value)} />
        </div>
        <div className="field">
          <label htmlFor="user-password">Password</label>
          <input
            id="user-password"
            type="password"
            autoComplete="new-password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
        </div>
        <div className="field">
          <label htmlFor="user-role">Role</label>
          <select id="user-role" value={role} onChange={(e) => setRole(e.target.value)}>
            {STAFF_ROLES.map((r) => (
              <option key={r} value={r}>
                {humanise(r)}
              </option>
            ))}
          </select>
        </div>
        <div className="form-actions">
          <button type="submit" className="btn" disabled={action.busy || !username.trim() || !password}>
            Create user
          </button>
        </div>
      </form>
      <ErrorBanner error={action.error} />
    </Section>
  );
}

export function AdminConsole() {
  const { staff } = useAuth();
  const token = staff?.token ?? '';
  return (
    <div className="page" data-testid="admin-console">
      <h1>Admin console</h1>
      <nav aria-label="Admin sections" className="subnav">
        <a href="#checklists">Checklists</a>
        <a href="#rules">Rule versions</a>
        <a href="#watchlist">Watchlist</a>
        <a href="#users">Users</a>
      </nav>
      <Checklists token={token} />
      <RuleVersions token={token} />
      <Watchlist token={token} />
      <Users token={token} />
    </div>
  );
}

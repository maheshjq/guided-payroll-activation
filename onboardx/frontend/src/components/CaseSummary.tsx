import type { CaseObject } from '../api/types';
import { formatDateTime } from '../domain/format';
import { humanise, reasonLabel } from '../domain/labels';
import { CodeText } from './CodeText';
import { BandBadge, StateBadge } from './StateBadge';

/** Renders nothing when there are no reason codes, for example on an automatic approval. */
export function ReasonList({ codes }: { codes: string[] }) {
  if (codes.length === 0) return null;
  return (
    <ul className="reasons" data-testid="reason-codes">
      {codes.map((c) => (
        <li key={c} className="reason" data-code={c} title={c}>
          {reasonLabel(c)} <code>{c}</code>
        </li>
      ))}
    </ul>
  );
}

/** `staff` keeps internal codes visible as secondary text beside readable labels. */
export function CaseSummary({ data, staff = false }: { data: CaseObject; staff?: boolean }) {
  return (
    <dl className="kv summary" data-testid="case-summary">
      <dt>Case</dt>
      <dd data-testid="case-id">{data.case_id}</dd>
      <dt>Product</dt>
      <dd data-testid="case-product">
        <CodeText value={data.product} secondary={staff} />
      </dd>
      <dt>State</dt>
      <dd>
        <StateBadge state={data.state} />
      </dd>
      <dt>Created</dt>
      <dd data-testid="timestamp">{formatDateTime(data.created_at)}</dd>
      <dt>Risk band</dt>
      <dd>
        <BandBadge band={data.risk?.band} />
        {data.risk && (
          <span className="muted" data-testid="risk-score">
            {' '}
            score {data.risk.score}, {data.risk.rule_version}
          </span>
        )}
      </dd>
      <dt>Decision</dt>
      <dd data-testid="decision">
        {data.decision ? (
          <>
            <span data-testid="decision-outcome">{humanise(data.decision.outcome)}</span>
            <span className="muted"> by {data.decision.actor}</span>
            <ReasonList codes={data.decision.reason_codes} />
          </>
        ) : (
          <span className="muted">Pending</span>
        )}
      </dd>
      <dt>Account</dt>
      <dd data-testid="account-number">{data.account ? data.account.account_number : <span className="muted">Not yet</span>}</dd>
    </dl>
  );
}

export function ScreeningHits({ data }: { data: CaseObject }) {
  if (!data.screening) return <p className="muted">Not screened yet.</p>;
  if (data.screening.hits.length === 0) return <p data-testid="screening-hits">No watchlist hits.</p>;
  return (
    <div className="table-wrap">
      <table className="table" data-testid="screening-hits">
        <thead>
          <tr>
            <th scope="col">Entry</th>
            <th scope="col">List</th>
            <th scope="col">Rule</th>
          </tr>
        </thead>
        <tbody>
          {data.screening.hits.map((h) => (
            <tr key={h.entry_id}>
              <td>{h.entry_id}</td>
              <td>
              <CodeText value={h.list_type} />
            </td>
              <td>{h.rule}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export function ProspectDetails({ data }: { data: CaseObject }) {
  if (!data.prospect) return null;
  return (
    <dl className="kv" data-testid="prospect-details">
      {Object.entries(data.prospect).map(([k, v]) => (
        <div key={k} className="kv-row">
          <dt>{humanise(k)}</dt>
          <dd>
            <CodeText value={String(v)} />
          </dd>
        </div>
      ))}
    </dl>
  );
}

export function OverridesList({ data }: { data: CaseObject }) {
  const rows = data.overrides ?? [];
  if (rows.length === 0) return <p className="muted">No overrides.</p>;
  return (
    <ul className="overrides" data-testid="overrides">
      {rows.map((o, i) => (
        <li key={i} data-testid="override-record" data-type={o.type}>
          <strong>{o.type === 'DECISION' ? 'Decision override' : 'Risk band override'}</strong> {o.from ?? 'n/a'} to{' '}
          {o.to ?? 'n/a'} by {o.actor}, {o.reason_code}: {o.comment}{' '}
          <span className="muted" data-testid="timestamp">
            {formatDateTime(o.created_at)}
          </span>
        </li>
      ))}
    </ul>
  );
}

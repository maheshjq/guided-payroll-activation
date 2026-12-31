import { reportsSummary } from '../api/client';
import { useAuth } from '../auth/AuthContext';
import { Bar } from '../components/Bar';
import { ErrorBanner } from '../components/ErrorBanner';
import { useLoad } from '../components/useLoad';
import { formatDuration } from '../domain/format';
import { reasonLabel, stateLabel } from '../domain/labels';
import { barPercent, funnelRows } from '../domain/reports';

export function Reports() {
  const { staff } = useAuth();
  const token = staff?.token ?? '';
  const summary = useLoad(() => reportsSummary(token), 'reports');
  const s = summary.data;
  const maxReason = s ? Math.max(0, ...s.top_rejection_reasons.map((r) => r.count)) : 0;

  return (
    <div className="page" data-testid="reports">
      <div className="panel-head">
        <h1>Reports</h1>
        <button type="button" className="btn btn-small" onClick={() => void summary.reload()}>
          Refresh
        </button>
      </div>
      <ErrorBanner error={summary.error} />
      {s && (
        <div className="report-grid">
          <section className="panel stat" data-testid="report-backlog">
            <h2>Manual review backlog</h2>
            <p className="stat-value" data-testid="backlog-count">
              {s.manual_review_backlog.count}
            </p>
            <p className="muted">
              Oldest: <span data-testid="duration">{formatDuration(s.manual_review_backlog.oldest_age_seconds)}</span>
            </p>
          </section>
          <section className="panel stat" data-testid="report-dropped">
            <h2>Dropped leads</h2>
            <p className="stat-value" data-testid="dropped-count">
              {s.dropped_leads}
            </p>
            <p className="muted">Still initiated after 72 hours</p>
          </section>
          <section className="panel wide" data-testid="report-funnel">
            <h2>Funnel</h2>
            {funnelRows(s.funnel).map((r) => (
              <Bar key={r.state} label={stateLabel(r.state)} value={String(r.count)} percent={r.percent} testId={`funnel-${r.state}`} />
            ))}
          </section>
          <section className="panel" data-testid="report-tat">
            <h2>Turnaround by product</h2>
            <div className="table-wrap">
              <table className="table">
                <thead>
                  <tr>
                    <th scope="col">Product</th>
                    <th scope="col">Decided cases</th>
                    <th scope="col">Average</th>
                  </tr>
                </thead>
                <tbody>
                  {Object.entries(s.tat_by_product).map(([product, t]) => (
                    <tr key={product}>
                      <td>{product}</td>
                      <td>{t.decided_cases}</td>
                      <td data-testid="duration">{formatDuration(t.avg_seconds)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>
          <section className="panel" data-testid="report-stages">
            <h2>Average time per stage</h2>
            {s.avg_time_per_stage.length === 0 ? (
              <p className="muted">No transitions yet.</p>
            ) : (
              <div className="table-wrap">
                <table className="table">
                  <thead>
                    <tr>
                      <th scope="col">From</th>
                      <th scope="col">To</th>
                      <th scope="col">Count</th>
                      <th scope="col">Average</th>
                    </tr>
                  </thead>
                  <tbody>
                    {s.avg_time_per_stage.map((st) => (
                      <tr key={`${st.from}-${st.to}`}>
                        <td>{stateLabel(st.from)}</td>
                        <td>{stateLabel(st.to)}</td>
                        <td>{st.count}</td>
                        <td data-testid="duration">{formatDuration(st.avg_seconds)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </section>
          <section className="panel wide" data-testid="report-reasons">
            <h2>Top rejection reasons</h2>
            {s.top_rejection_reasons.length === 0 ? (
              <p className="muted">No rejections yet.</p>
            ) : (
              s.top_rejection_reasons.map((r) => (
                <Bar
                  key={r.reason_code}
                  label={reasonLabel(r.reason_code)}
                  value={String(r.count)}
                  percent={barPercent(r.count, maxReason)}
                  testId={`reason-${r.reason_code}`}
                />
              ))
            )}
          </section>
        </div>
      )}
    </div>
  );
}

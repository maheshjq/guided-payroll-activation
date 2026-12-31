import { useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { analystCases, getCase, raiseQuery, reviewDocument } from '../api/client';
import type { CaseDocument } from '../api/types';
import { useAuth } from '../auth/AuthContext';
import { CaseSummary, ProspectDetails, ScreeningHits } from '../components/CaseSummary';
import { CodeText } from '../components/CodeText';
import { ClassificationResult } from '../components/ClassificationResult';
import { ErrorBanner } from '../components/ErrorBanner';
import { StateBadge } from '../components/StateBadge';
import { Timeline } from '../components/Timeline';
import { useLoad } from '../components/useLoad';
import { latestDocument } from '../domain/checklist';
import { DOCUMENT_REJECTION_REASONS, QUERY_MAX, WORKBENCH_STATES } from '../domain/constants';
import { formatDateTime } from '../domain/format';
import { itemLabel, reasonLabel, stateLabel } from '../domain/labels';

export function AnalystWorkbench() {
  const { staff } = useAuth();
  const token = staff?.token ?? '';
  const [state, setState] = useState('');
  const queue = useLoad(() => analystCases(token, state || undefined), state);

  return (
    <section className="panel" data-testid="analyst-workbench">
      <div className="panel-head">
        <h1>KYC analyst workbench</h1>
        <div className="field inline">
          <label htmlFor="state-filter">State</label>
          <select id="state-filter" value={state} onChange={(e) => setState(e.target.value)}>
            <option value="">All awaiting review</option>
            {WORKBENCH_STATES.map((s) => (
              <option key={s} value={s}>
                {stateLabel(s)}
              </option>
            ))}
          </select>
        </div>
      </div>
      <ErrorBanner error={queue.error} />
      {queue.data && queue.data.length === 0 && <p className="muted">No cases are waiting.</p>}
      {queue.data && queue.data.length > 0 && (
        <div className="table-wrap">
          <table className="table" data-testid="analyst-queue">
            <thead>
              <tr>
                <th scope="col">Case</th>
                <th scope="col">Product</th>
                <th scope="col">State</th>
                <th scope="col">Pending documents</th>
                <th scope="col">Created</th>
              </tr>
            </thead>
            <tbody>
              {queue.data.map((row) => (
                <tr key={row.case_id} data-testid={`analyst-row-${row.case_id}`}>
                  <td>
                    <Link to={`/analyst/cases/${row.case_id}`} data-testid="case-id">
                      {row.case_id}
                    </Link>
                  </td>
                  <td>
                    <CodeText value={row.product} secondary={false} />
                  </td>
                  <td>
                    <StateBadge state={row.state} />
                  </td>
                  <td>{row.pending_documents}</td>
                  <td data-testid="timestamp">{formatDateTime(row.created_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}

function ReviewControls({
  doc,
  item,
  onReview,
}: {
  doc: CaseDocument;
  item: string;
  onReview: (d: 'VERIFIED' | 'REJECTED', r: string | null) => Promise<void>;
}) {
  const [reason, setReason] = useState<string>(DOCUMENT_REJECTION_REASONS[0]);
  const [error, setError] = useState<unknown>(null);
  const [busy, setBusy] = useState(false);
  const selectId = `reason-${doc.document_id}`;

  async function act(decision: 'VERIFIED' | 'REJECTED') {
    setBusy(true);
    setError(null);
    try {
      await onReview(decision, decision === 'REJECTED' ? reason : null);
    } catch (err) {
      setError(err);
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="review-controls">
      <button
        type="button"
        className="btn btn-good"
        disabled={busy}
        onClick={() => void act('VERIFIED')}
        data-testid="verify"
        aria-label={`Verify ${item}`}
      >
        Verify
      </button>
      <label htmlFor={selectId} className="sr-only">
        Rejection reason for {item}
      </label>
      <select id={selectId} value={reason} onChange={(e) => setReason(e.target.value)} data-testid="reject-reason">
        {DOCUMENT_REJECTION_REASONS.map((r) => (
          <option key={r} value={r}>
            {reasonLabel(r)}
          </option>
        ))}
      </select>
      <button
        type="button"
        className="btn btn-bad"
        disabled={busy}
        onClick={() => void act('REJECTED')}
        data-testid="reject"
        aria-label={`Reject ${item}`}
      >
        Reject
      </button>
      <ErrorBanner error={error} />
    </div>
  );
}

export function AnalystCaseDetail() {
  const { caseId = '' } = useParams();
  const { staff } = useAuth();
  const token = staff?.token ?? '';
  const detail = useLoad(() => getCase(caseId, token), caseId);
  const [message, setMessage] = useState('');
  const [queryError, setQueryError] = useState<unknown>(null);
  const [queryDone, setQueryDone] = useState(false);

  async function handleReview(documentId: number, decision: 'VERIFIED' | 'REJECTED', reason: string | null) {
    const updated = await reviewDocument(documentId, decision, reason, token);
    detail.setData(updated);
  }

  async function handleQuery() {
    setQueryError(null);
    setQueryDone(false);
    try {
      await raiseQuery(caseId, message.trim(), token);
      setMessage('');
      setQueryDone(true);
      await detail.reload();
    } catch (err) {
      setQueryError(err);
    }
  }

  const data = detail.data;
  return (
    <div className="page" data-testid="analyst-case">
      <p>
        <Link to="/analyst">Back to the workbench</Link>
      </p>
      <ErrorBanner error={detail.error} />
      {data && (
        <>
          <section className="panel">
            <h1>
              Case <span data-testid="case-id">{data.case_id}</span>
            </h1>
            <div className="two-col">
              <CaseSummary data={data} staff />
              <ProspectDetails data={data} />
            </div>
          </section>
          <section className="panel">
            <h2>Latest documents</h2>
            <ul className="item-grid">
              {data.checklist.map((entry) => {
                const doc = latestDocument(entry, data.documents);
                return (
                  <li key={entry.item} className="item-card" data-testid={`review-${entry.item}`}>
                    <h3>{itemLabel(entry.item)}</h3>
                    {doc ? (
                      <>
                        <ClassificationResult doc={doc} />
                        {doc.status === 'UPLOADED' && (
                          <ReviewControls
                            doc={doc}
                            item={itemLabel(entry.item)}
                            onReview={(d, r) => handleReview(doc.document_id, d, r)} />
                        )}
                      </>
                    ) : (
                      <p className="muted">No document uploaded.</p>
                    )}
                  </li>
                );
              })}
            </ul>
          </section>
          <section className="panel">
            <h2>Screening</h2>
            <ScreeningHits data={data} />
          </section>
          <section className="panel">
            <h2>Raise a query</h2>
            <div className="field">
              <label htmlFor="query-message">Message to the prospect</label>
              <textarea
                id="query-message"
                maxLength={QUERY_MAX}
                value={message}
                onChange={(e) => setMessage(e.target.value)}
                rows={3}
              />
              <span className="muted small">
                {message.length} / {QUERY_MAX}
              </span>
            </div>
            <button
              type="button"
              className="btn"
              disabled={message.trim().length === 0}
              onClick={() => void handleQuery()}
              data-testid="raise-query"
            >
              Send query
            </button>
            {queryDone && <p className="alert alert-ok">Query sent.</p>}
            <ErrorBanner error={queryError} />
          </section>
          <section className="panel">
            <h2>Timeline</h2>
            <Timeline events={data.timeline} />
          </section>
        </>
      )}
    </div>
  );
}

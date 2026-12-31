import { useRef, useState, type FormEvent } from 'react';
import { Link, useParams } from 'react-router-dom';
import { complianceQueue, getCase, overrideDecision, overrideRiskBand } from '../api/client';
import { useAuth } from '../auth/AuthContext';
import { CaseSummary, OverridesList, ProspectDetails, ReasonList, ScreeningHits } from '../components/CaseSummary';
import { CodeText } from '../components/CodeText';
import { ClassificationResult } from '../components/ClassificationResult';
import { ErrorBanner } from '../components/ErrorBanner';
import { BandBadge } from '../components/StateBadge';
import { Timeline } from '../components/Timeline';
import { useLoad } from '../components/useLoad';
import { latestDocument } from '../domain/checklist';
import { COMMENT_MAX, COMMENT_MIN, OVERRIDE_REASON_CODES, RISK_BANDS } from '../domain/constants';
import { commentError } from '../domain/forms';
import { formatDateTime } from '../domain/format';
import { itemLabel, reasonLabel } from '../domain/labels';

export function ComplianceQueue() {
  const { staff } = useAuth();
  const token = staff?.token ?? '';
  const queue = useLoad(() => complianceQueue(token), 'queue');

  return (
    <section className="panel" data-testid="compliance-queue">
      <h1>Compliance manual review queue</h1>
      <p className="muted">Oldest first.</p>
      <ErrorBanner error={queue.error} />
      {queue.data && queue.data.length === 0 && <p className="muted">The queue is empty.</p>}
      {queue.data && queue.data.length > 0 && (
        <div className="table-wrap">
          <table className="table">
            <thead>
              <tr>
                <th scope="col">Case</th>
                <th scope="col">Product</th>
                <th scope="col">Risk band</th>
                <th scope="col">Reasons</th>
                <th scope="col">In review since</th>
              </tr>
            </thead>
            <tbody>
              {queue.data.map((row) => (
                <tr key={row.case_id} data-testid={`queue-row-${row.case_id}`}>
                  <td>
                    <Link to={`/compliance/cases/${row.case_id}`} data-testid="case-id">
                      {row.case_id}
                    </Link>
                  </td>
                  <td>
                    <CodeText value={row.product} secondary={false} />
                  </td>
                  <td>
                    <BandBadge band={row.risk_band} />
                  </td>
                  <td>
                    <ReasonList codes={row.reason_codes} />
                  </td>
                  <td data-testid="timestamp">{formatDateTime(row.entered_review_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}

function ReasonSelect({ id, value, onChange }: { id: string; value: string; onChange: (v: string) => void }) {
  return (
    <select id={id} value={value} onChange={(e) => onChange(e.target.value)}>
      {OVERRIDE_REASON_CODES.map((r) => (
        <option key={r} value={r}>
          {reasonLabel(r)}
        </option>
      ))}
    </select>
  );
}

export function ComplianceCaseDetail() {
  const { caseId = '' } = useParams();
  const { staff } = useAuth();
  const token = staff?.token ?? '';
  const detail = useLoad(() => getCase(caseId, token), caseId);

  const [decision, setDecision] = useState<'APPROVE' | 'REJECT'>('APPROVE');
  const [reason, setReason] = useState<string>(OVERRIDE_REASON_CODES[0]);
  const [comment, setComment] = useState('');
  const [overrideErr, setOverrideErr] = useState<unknown>(null);
  const [touched, setTouched] = useState(false);

  const [band, setBand] = useState<string>('LOW');
  const [bandReason, setBandReason] = useState<string>(OVERRIDE_REASON_CODES[1]);
  const [bandComment, setBandComment] = useState('');
  const [bandErr, setBandErr] = useState<unknown>(null);
  const [bandTouched, setBandTouched] = useState(false);
  const commentRef = useRef<HTMLTextAreaElement>(null);
  const bandCommentRef = useRef<HTMLTextAreaElement>(null);

  async function submitOverride(e: FormEvent) {
    e.preventDefault();
    setTouched(true);
    if (commentError(comment)) {
      commentRef.current?.focus();
      return;
    }
    setOverrideErr(null);
    try {
      detail.setData(await overrideDecision(caseId, decision, reason, comment.trim(), token));
      setComment('');
      setTouched(false);
    } catch (err) {
      setOverrideErr(err);
    }
  }

  async function submitBand(e: FormEvent) {
    e.preventDefault();
    setBandTouched(true);
    if (commentError(bandComment)) {
      bandCommentRef.current?.focus();
      return;
    }
    setBandErr(null);
    try {
      detail.setData(await overrideRiskBand(caseId, band, bandReason, bandComment.trim(), token));
      setBandComment('');
      setBandTouched(false);
    } catch (err) {
      setBandErr(err);
    }
  }

  const data = detail.data;
  const inReview = data?.state === 'MANUAL_REVIEW';
  const terminal = data?.state === 'APPROVED' || data?.state === 'REJECTED';
  const cErr = touched ? commentError(comment) : null;
  const bErr = bandTouched ? commentError(bandComment) : null;

  return (
    <div className="page" data-testid="compliance-case">
      <p>
        <Link to="/compliance">Back to the queue</Link>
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
            <h2>Screening hits</h2>
            <ScreeningHits data={data} />
          </section>
          {inReview && (
            <section className="panel">
              <h2>Override decision</h2>
              <form className="form-grid" onSubmit={(e) => void submitOverride(e)} data-testid="override-form">
                <fieldset className="field">
                  <legend>Decision</legend>
                  {(['APPROVE', 'REJECT'] as const).map((d) => (
                    <label key={d} className="radio">
                      <input type="radio" name="decision" value={d} checked={decision === d} onChange={() => setDecision(d)} />
                      {d === 'APPROVE' ? 'Approve' : 'Reject'}
                    </label>
                  ))}
                </fieldset>
                <div className="field">
                  <label htmlFor="override-reason">Reason code</label>
                  <ReasonSelect id="override-reason" value={reason} onChange={setReason} />
                </div>
                <div className="field wide">
                  <label htmlFor="override-comment">Comment</label>
                  <textarea
                    id="override-comment"
                    ref={commentRef}
                    rows={3}
                    maxLength={COMMENT_MAX}
                    value={comment}
                    aria-invalid={cErr ? true : undefined}
                    aria-describedby="override-comment-help"
                    onChange={(e) => setComment(e.target.value)}
                  />
                  <span id="override-comment-help" className={cErr ? 'field-error' : 'muted small'} data-testid="comment-help">
                    {cErr ?? `${comment.trim().length} / ${COMMENT_MAX} characters, at least ${COMMENT_MIN}`}
                  </span>
                </div>
                <div className="form-actions">
                  <button type="submit" className="btn btn-primary" data-testid="submit-override">
                    Record override
                  </button>
                </div>
              </form>
              <ErrorBanner error={overrideErr} />
            </section>
          )}
          {!terminal && (
            <section className="panel">
              <h2>Re-assign risk band</h2>
              <form className="form-grid" onSubmit={(e) => void submitBand(e)} data-testid="band-form">
                <div className="field">
                  <label htmlFor="band-select">New band</label>
                  <select id="band-select" value={band} onChange={(e) => setBand(e.target.value)}>
                    {RISK_BANDS.map((b) => (
                      <option key={b} value={b}>
                        {b}
                      </option>
                    ))}
                  </select>
                </div>
                <div className="field">
                  <label htmlFor="band-reason">Reason code</label>
                  <ReasonSelect id="band-reason" value={bandReason} onChange={setBandReason} />
                </div>
                <div className="field wide">
                  <label htmlFor="band-comment">Comment</label>
                  <textarea
                    id="band-comment"
                    ref={bandCommentRef}
                    rows={2}
                    maxLength={COMMENT_MAX}
                    value={bandComment}
                    aria-invalid={bErr ? true : undefined}
                    aria-describedby="band-comment-help"
                    onChange={(e) => setBandComment(e.target.value)}
                  />
                  <span id="band-comment-help" className={bErr ? 'field-error' : 'muted small'} data-testid="band-comment-help">
                    {bErr ?? `${bandComment.trim().length} / ${COMMENT_MAX} characters, at least ${COMMENT_MIN}`}
                  </span>
                </div>
                <div className="form-actions">
                  <button type="submit" className="btn" data-testid="submit-band">
                    Re-assign band
                  </button>
                </div>
              </form>
              <ErrorBanner error={bandErr} />
            </section>
          )}
          <section className="panel">
            <h2>Overrides</h2>
            <OverridesList data={data} />
          </section>
          <section className="panel">
            <h2>Documents</h2>
            <ul className="item-grid">
              {data.checklist.map((entry) => {
                const doc = latestDocument(entry, data.documents);
                return (
                  <li key={entry.item} className="item-card" data-testid={`compliance-doc-${entry.item}`}>
                    <h3>{itemLabel(entry.item)}</h3>
                    {doc ? <ClassificationResult doc={doc} /> : <p className="muted">No document uploaded.</p>}
                  </li>
                );
              })}
            </ul>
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

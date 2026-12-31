import { useState } from 'react';
import { ApiError, getCase, listNotifications, submitCase, uploadDocument } from '../api/client';
import type { CaseDocument, CaseObject, ChecklistEntry, NotificationRow } from '../api/types';
import { useAuth } from '../auth/AuthContext';
import { CaseSummary } from '../components/CaseSummary';
import { ChecklistProgress } from '../components/ChecklistProgress';
import { ClassificationResult } from '../components/ClassificationResult';
import { ErrorBanner } from '../components/ErrorBanner';
import { SampleDocuments } from '../components/SampleDocuments';
import { Timeline } from '../components/Timeline';
import { useLoad } from '../components/useLoad';
import { uploadAnnouncement } from '../domain/announce';
import { latestDocument, needsReupload } from '../domain/checklist';
import { formatDateTime } from '../domain/format';
import { itemLabel } from '../domain/labels';

interface Track {
  data: CaseObject;
  notifications: NotificationRow[];
}

const TERMINAL = ['APPROVED', 'REJECTED'];

function ItemCard({
  entry,
  doc,
  canUpload,
  onUpload,
}: {
  entry: ChecklistEntry;
  doc: CaseDocument | undefined;
  canUpload: boolean;
  onUpload: (item: string, file: File) => Promise<void>;
}) {
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<unknown>(null);
  const inputId = `file-${entry.item}`;

  async function send(file: File | undefined) {
    if (!file) return;
    setBusy(true);
    setError(null);
    try {
      await onUpload(entry.item, file);
    } catch (err) {
      setError(err);
    } finally {
      setBusy(false);
    }
  }

  const reupload = needsReupload(doc);
  return (
    <li className={`item-card${entry.satisfied ? ' item-ok' : ''}`} data-testid={`item-${entry.item}`}>
      <div className="item-head">
        <h3>{itemLabel(entry.item)}</h3>
        <span className={`badge badge-${entry.satisfied ? 'good' : 'neutral'}`} data-testid="item-satisfied">
          {entry.satisfied ? 'Ready' : 'Needed'}
        </span>
      </div>
      <p className="muted small">Accepted: {entry.accepted_types.join(', ')}</p>
      {doc && <ClassificationResult doc={doc} />}
      {reupload && canUpload && (
        <p className="alert alert-warn" data-testid="reupload-prompt">
          Please upload a replacement for this item.
        </p>
      )}
      {canUpload && (
        <div className="upload">
          <label htmlFor={inputId}>
            {doc ? 'Replace file' : 'Choose file'}
            <span className="sr-only"> for {itemLabel(entry.item)}</span>
          </label>
          <input
            id={inputId}
            type="file"
            data-testid={`upload-${entry.item}`}
            disabled={busy}
            onChange={(e) => {
              void send(e.target.files?.[0]);
              e.target.value = '';
            }}
          />
          <SampleDocuments item={itemLabel(entry.item)} onPick={(f) => void send(f)} />
        </div>
      )}
      {busy && (
        <p className="muted" aria-hidden="true">
          Uploading...
        </p>
      )}
      <p className="sr-only" role="status" aria-live="polite" aria-atomic="true" data-testid={`upload-status-${entry.item}`}>
        {uploadAnnouncement(entry.item, doc, busy, reupload && canUpload)}
      </p>
      <ErrorBanner error={error} />
    </li>
  );
}

export function ProspectCase() {
  const { prospect } = useAuth();
  const caseId = prospect?.caseId ?? '';
  const token = prospect?.token ?? '';
  const track = useLoad<Track>(
    async () => {
      const [data, notifications] = await Promise.all([getCase(caseId, token), listNotifications(caseId, token)]);
      return { data, notifications };
    },
    caseId,
  );
  const [submitError, setSubmitError] = useState<unknown>(null);
  const [missing, setMissing] = useState<string[]>([]);
  const [submitting, setSubmitting] = useState(false);

  async function handleUpload(item: string, file: File) {
    await uploadDocument(caseId, item, file, token);
    await track.reload();
  }

  async function handleSubmit() {
    setSubmitting(true);
    setSubmitError(null);
    setMissing([]);
    try {
      await submitCase(caseId, token);
      await track.reload();
    } catch (err) {
      if (err instanceof ApiError && err.code === 'CHECKLIST_INCOMPLETE') {
        const items = err.details.missing_items;
        setMissing(Array.isArray(items) ? items.map(String) : []);
      }
      setSubmitError(err);
    } finally {
      setSubmitting(false);
    }
  }

  if (!track.data) {
    return (
      <section className="panel">
        {track.loading ? <p>Loading your application...</p> : <ErrorBanner error={track.error} />}
      </section>
    );
  }

  const { data, notifications } = track.data;
  const initiated = data.state === 'INITIATED';
  const terminal = TERMINAL.includes(data.state);

  return (
    <div className="page" data-testid="prospect-case">
      <section className="panel">
        <div className="panel-head">
          <h1>My application</h1>
          <button type="button" className="btn btn-small" onClick={() => void track.reload()}>
            Refresh
          </button>
        </div>
        <CaseSummary data={data} />
      </section>

      <section className="panel">
        <h2>Documents</h2>
        <ChecklistProgress checklist={data.checklist} />
        <ul className="item-grid">
          {data.checklist.map((entry) => {
            const doc = latestDocument(entry, data.documents);
            const canUpload = initiated || (!terminal && needsReupload(doc));
            return <ItemCard key={entry.item} entry={entry} doc={doc} canUpload={canUpload} onUpload={handleUpload} />;
          })}
        </ul>
        {initiated && (
          <div className="form-actions">
            <button
              type="button"
              className="btn btn-primary"
              onClick={() => void handleSubmit()}
              disabled={submitting}
              data-testid="submit-case"
            >
              Submit application
            </button>
          </div>
        )}
        {missing.length > 0 && (
          <div className="alert alert-error" data-testid="missing-items" role="alert">
            Checklist incomplete. Missing: {missing.map((m) => <code key={m}>{m}</code>)}
          </div>
        )}
        {missing.length === 0 && <ErrorBanner error={submitError} />}
      </section>

      <section className="panel">
        <h2>Status timeline</h2>
        <Timeline events={data.timeline} />
      </section>

      <section className="panel">
        <h2>Notifications</h2>
        {notifications.length === 0 ? (
          <p className="muted">No notifications yet.</p>
        ) : (
          <div className="table-wrap">
            <table className="table" data-testid="notifications">
              <thead>
                <tr>
                  <th scope="col">Channel</th>
                  <th scope="col">Template</th>
                  <th scope="col">State</th>
                  <th scope="col">Created</th>
                </tr>
              </thead>
              <tbody>
                {notifications.map((n, i) => (
                  <tr key={i}>
                    <td>{n.channel}</td>
                    <td>{n.template}</td>
                    <td>{n.state}</td>
                    <td data-testid="timestamp">{formatDateTime(n.created_at)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  );
}

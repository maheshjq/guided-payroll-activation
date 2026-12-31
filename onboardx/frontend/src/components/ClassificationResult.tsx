import type { CaseDocument } from '../api/types';
import { bpToPercent } from '../domain/format';
import { flagLabel, reasonLabel } from '../domain/labels';

export function ClassificationResult({ doc }: { doc: CaseDocument }) {
  const tone = doc.status === 'REJECTED' || doc.flags.length > 0 ? 'warn' : 'ok';
  return (
    <div className={`classification classification-${tone}`} data-testid="classification-result">
      <dl className="kv">
        <dt>File</dt>
        <dd data-testid="doc-filename">{doc.filename}</dd>
        <dt>Type</dt>
        <dd data-testid="doc-type">{doc.document_type}</dd>
        <dt>Confidence</dt>
        <dd data-testid="doc-confidence">{bpToPercent(doc.confidence_bp)}</dd>
        <dt>Status</dt>
        <dd data-testid="doc-status">{doc.status}</dd>
      </dl>
      {doc.rejection_reason && (
        <p className="field-error" data-testid="doc-rejection">
          Rejected: {reasonLabel(doc.rejection_reason)}
        </p>
      )}
      {doc.flags.length > 0 && (
        <ul className="flags" data-testid="doc-flags">
          {doc.flags.map((f) => (
            <li key={f} className="flag" data-testid={`flag-${f}`} title={f}>
              {flagLabel(f)}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

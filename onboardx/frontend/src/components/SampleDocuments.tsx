import { SAMPLE_DOCUMENTS } from '../domain/constants';
import { bpToPercent } from '../domain/format';

/** Builds an in-browser file named after a classifier fixture so uploads can be tried without real files. */
export function sampleFile(filename: string): File {
  return new File([`OnboardX synthetic sample: ${filename}\n`], filename, { type: 'application/octet-stream' });
}

export function SampleDocuments({ onPick }: { onPick: (file: File) => void }) {
  return (
    <details className="samples" data-testid="sample-documents">
      <summary>Sample documents</summary>
      <p className="muted">
        The classifier is a stub that reads only the file name. Pick a sample to create a synthetic file with that name.
      </p>
      <ul className="sample-list">
        {SAMPLE_DOCUMENTS.map((s) => (
          <li key={s.filename}>
            <button type="button" className="btn btn-small" onClick={() => onPick(sampleFile(s.filename))}>
              {s.filename}
            </button>
            <span className="muted">
              {' '}
              {s.documentType}, {bpToPercent(s.confidenceBp)}
            </span>
          </li>
        ))}
      </ul>
    </details>
  );
}

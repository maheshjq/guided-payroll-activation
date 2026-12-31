import type { ChecklistEntry } from '../api/types';
import { checklistProgress } from '../domain/checklist';
import { itemLabel } from '../domain/labels';

export function ChecklistProgress({ checklist }: { checklist: ChecklistEntry[] }) {
  const p = checklistProgress(checklist);
  return (
    <div className="progress-block" data-testid="checklist-progress">
      <p>
        {p.satisfied} of {p.total} items ready
      </p>
      <div
        className="progress"
        role="progressbar"
        aria-label="Checklist progress"
        aria-valuemin={0}
        aria-valuemax={100}
        aria-valuenow={p.percent}
      >
        <div className="progress-fill" style={{ width: `${p.percent}%` }} />
      </div>
      {p.missing.length > 0 && (
        <p className="muted" data-testid="checklist-missing">
          Still needed: {p.missing.map(itemLabel).join(', ')}
        </p>
      )}
    </div>
  );
}

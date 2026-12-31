import type { TimelineEvent } from '../api/types';
import { formatDateTime } from '../domain/format';
import { humanise, stateLabel } from '../domain/labels';

export function Timeline({ events }: { events: TimelineEvent[] }) {
  if (events.length === 0) return <p className="muted">No events yet.</p>;
  return (
    <ol className="timeline" data-testid="timeline">
      {events.map((e, i) => (
        <li
          key={`${e.at}-${i}`}
          className="timeline-item"
          data-testid="timeline-event"
          data-event={e.event}
          data-from={e.from ?? undefined}
          data-to={e.to ?? undefined}
        >
          <span className="timeline-time" data-testid="timestamp">
            {formatDateTime(e.at)}
          </span>
          <span className="timeline-body">
            <strong>{humanise(e.event)}</strong>
            {e.to && (
              <span>
                {' '}
                {e.from ? `${stateLabel(e.from)} to ` : ''}
                {stateLabel(e.to)}
              </span>
            )}
            {e.detail && <span className="timeline-detail"> {e.detail}</span>}
            <span className="muted"> by {e.actor}</span>
          </span>
        </li>
      ))}
    </ol>
  );
}

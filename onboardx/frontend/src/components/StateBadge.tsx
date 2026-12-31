import { stateLabel, stateTone } from '../domain/labels';

export function StateBadge({ state }: { state: string }) {
  return (
    <span className={`badge badge-${stateTone(state)}`} data-testid="state-badge" data-state={state}>
      {stateLabel(state)}
    </span>
  );
}

export function BandBadge({ band }: { band: string | null | undefined }) {
  if (!band) return <span className="muted">n/a</span>;
  const tone = band === 'LOW' ? 'good' : band === 'HIGH' ? 'bad' : 'warn';
  return (
    <span className={`badge badge-${tone}`} data-testid="risk-band">
      {band}
    </span>
  );
}

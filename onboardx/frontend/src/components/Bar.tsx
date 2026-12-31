export function Bar({ label, value, percent, testId }: { label: string; value: string; percent: number; testId?: string }) {
  return (
    <div className="bar-row" data-testid={testId}>
      <span className="bar-label">{label}</span>
      <span className="bar-track" aria-hidden="true">
        <span className="bar-fill" style={{ width: `${percent}%` }} />
      </span>
      <span className="bar-value">{value}</span>
    </div>
  );
}

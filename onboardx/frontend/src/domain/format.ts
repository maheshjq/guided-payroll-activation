/** Basis points (0 to 10000) to a percent string using integer math only (NFR-01). */
export function bpToPercent(bp: number): string {
  const whole = Math.trunc(bp / 100);
  const rest = bp % 100;
  if (rest === 0) return `${whole}%`;
  const digits = String(rest).padStart(2, '0').replace(/0$/, '');
  return `${whole}.${digits}%`;
}

/** Whole seconds to a short human duration. */
export function formatDuration(seconds: number | null | undefined): string {
  if (seconds === null || seconds === undefined) return 'n/a';
  const units: [string, number][] = [
    ['d', 86400],
    ['h', 3600],
    ['m', 60],
    ['s', 1],
  ];
  const parts: string[] = [];
  let left = seconds;
  for (const [label, size] of units) {
    const n = Math.trunc(left / size);
    if (n > 0) parts.push(`${n}${label}`);
    left -= n * size;
    if (parts.length === 2) break;
  }
  return parts.length ? parts.join(' ') : '0s';
}

/** ISO timestamp to "YYYY-MM-DD HH:MM UTC" without timezone conversion. */
export function formatDateTime(iso: string | null | undefined): string {
  if (!iso) return 'n/a';
  const match = /^(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2})/.exec(iso);
  return match ? `${match[1]} ${match[2]} UTC` : iso;
}

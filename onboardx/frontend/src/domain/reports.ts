import { CASE_STATES } from './constants';

/** Integer bar width in percent of the maximum (NFR-01). */
export function barPercent(value: number, max: number): number {
  if (max <= 0) return 0;
  return Math.trunc((value * 100) / max);
}

export function funnelRows(funnel: Record<string, number>): { state: string; count: number; percent: number }[] {
  const order = [...CASE_STATES, ...Object.keys(funnel).filter((k) => !(CASE_STATES as readonly string[]).includes(k))];
  const present = order.filter((s) => s in funnel);
  const max = Math.max(0, ...present.map((s) => funnel[s]));
  return present.map((state) => ({ state, count: funnel[state], percent: barPercent(funnel[state], max) }));
}

import type { MetricTileProps, TableValue } from '../types';
import { UNAVAILABLE_TEXT } from '../types';

// Created under GOV-001 AUTH-060 (HRD-046 D-46-1).
//
// MetricTile shows one labelled value. The value is either a single string
// copied verbatim from a report, or a small table (overview.integrity,
// findings.oracle_by_skill). Scores and fractions are shown as text: nothing
// is parsed, calculated, totalled or rounded (R-5, A-7). A missing value is
// shown as "Unavailable". React text only; no dangerouslySetInnerHTML.

function isTable(value: unknown): value is TableValue {
  return (
    !!value &&
    typeof value === 'object' &&
    Array.isArray((value as TableValue).columns) &&
    Array.isArray((value as TableValue).rows)
  );
}

function cellText(value: unknown): string {
  return typeof value === 'string' && value !== '' ? value : UNAVAILABLE_TEXT;
}

export function MetricTile({ label, value }: MetricTileProps) {
  return (
    <section className="metric-tile">
      <h3 className="metric-tile__label">{label}</h3>
      {isTable(value) ? (
        <table className="metric-tile__table">
          <thead>
            <tr>
              {value.columns.map((column, c) => (
                <th key={c} scope="col">
                  {cellText(column)}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {value.rows.map((row, r) => (
              <tr key={r}>
                {value.columns.map((_column, c) => (
                  <td key={c}>{cellText(Array.isArray(row) ? row[c] : undefined)}</td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      ) : (
        <p className="metric-tile__value">{cellText(value)}</p>
      )}
    </section>
  );
}

import type { FindingsTableProps, TableValue } from '../types';
import { UNAVAILABLE_TEXT } from '../types';
import { StatusBadge } from './StatusBadge';

// Created under ref-raa-demo GOV-001 AUTH-060 (HRD-046 D-46-1).
//
// FindingsTable shows a table copied verbatim from a report, in source row
// order (R-1 to R-4). Empty or missing cells are shown as "Unavailable".
// If badgeColumn names a column (findings.reporter_criteria: "Result"),
// that column's cells are shown with StatusBadge. No severity, confidence
// or evidence-class column is added (A-4). React text only; no
// dangerouslySetInnerHTML.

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

export function FindingsTable({ caption, table, badgeColumn }: FindingsTableProps) {
  if (!isTable(table)) {
    return (
      <section className="findings-table findings-table--unavailable">
        {caption ? <h3 className="findings-table__caption">{caption}</h3> : null}
        <p>{UNAVAILABLE_TEXT}</p>
      </section>
    );
  }
  const badgeIndex = badgeColumn ? table.columns.indexOf(badgeColumn) : -1;
  return (
    <table className="findings-table">
      {caption ? <caption className="findings-table__caption">{caption}</caption> : null}
      <thead>
        <tr>
          {table.columns.map((column, c) => (
            <th key={c} scope="col">
              {cellText(column)}
            </th>
          ))}
        </tr>
      </thead>
      <tbody>
        {table.rows.map((row, r) => (
          <tr key={r}>
            {table.columns.map((_column, c) => {
              const cell = Array.isArray(row) ? row[c] : undefined;
              return (
                <td key={c}>
                  {c === badgeIndex ? (
                    <StatusBadge status={typeof cell === 'string' ? cell : null} />
                  ) : (
                    cellText(cell)
                  )}
                </td>
              );
            })}
          </tr>
        ))}
      </tbody>
    </table>
  );
}

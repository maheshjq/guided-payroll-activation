import type { EvidenceListProps, ListItemValue, TableValue } from '../types';
import { UNAVAILABLE_TEXT } from '../types';

// Created under ref-raa-demo GOV-001 AUTH-060 (HRD-046 D-46-1).
//
// EvidenceList shows governance evidence copied verbatim from a report,
// either as list items ({title, body}, split per R-7) or as table rows
// (each row shown as column: value pairs). Missing values are shown as
// "Unavailable". React text only; no dangerouslySetInnerHTML.

function isTable(value: unknown): value is TableValue {
  return (
    !!value &&
    typeof value === 'object' &&
    !Array.isArray(value) &&
    Array.isArray((value as TableValue).columns) &&
    Array.isArray((value as TableValue).rows)
  );
}

function text(value: unknown): string {
  return typeof value === 'string' && value !== '' ? value : UNAVAILABLE_TEXT;
}

function TableRows({ table }: { table: TableValue }) {
  return (
    <ul className="evidence-list__items">
      {table.rows.map((row, r) => (
        <li key={r} className="evidence-list__item">
          <dl>
            {table.columns.map((column, c) => (
              <div key={c} className="evidence-list__pair">
                <dt>{text(column)}</dt>
                <dd>{text(Array.isArray(row) ? row[c] : undefined)}</dd>
              </div>
            ))}
          </dl>
        </li>
      ))}
    </ul>
  );
}

function ListItems({ items }: { items: readonly ListItemValue[] }) {
  return (
    <ul className="evidence-list__items">
      {items.map((item, i) => {
        const title = item && typeof item.title === 'string' && item.title !== '' ? item.title : null;
        return (
          <li key={i} className="evidence-list__item">
            {title ? <strong className="evidence-list__title">{title} </strong> : null}
            <span className="evidence-list__body">{text(item ? item.body : undefined)}</span>
          </li>
        );
      })}
    </ul>
  );
}

export function EvidenceList({ title, items }: EvidenceListProps) {
  let content;
  if (isTable(items)) {
    content = <TableRows table={items} />;
  } else if (Array.isArray(items)) {
    content = <ListItems items={items} />;
  } else {
    content = <p>{UNAVAILABLE_TEXT}</p>;
  }
  return (
    <section className="evidence-list">
      {title ? <h3 className="evidence-list__heading">{title}</h3> : null}
      {content}
    </section>
  );
}

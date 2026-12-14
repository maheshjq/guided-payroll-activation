import type { RecommendationListProps } from '../types';
import { UNAVAILABLE_TEXT } from '../types';

// Created under ref-raa-demo GOV-001 AUTH-060 (HRD-046 D-46-1).
//
// RecommendationList shows the report's recommendations in source order,
// each split into title and body per R-7. These are recommendations for
// human decision; none is authorised or applied. Item status is not in the
// reports and is always null (A-6), so it is shown as "Unavailable" — it is
// never cross-checked or inferred. React text only; no dangerouslySetInnerHTML.

function text(value: unknown): string {
  return typeof value === 'string' && value !== '' ? value : UNAVAILABLE_TEXT;
}

export function RecommendationList({ title, items }: RecommendationListProps) {
  return (
    <section className="recommendation-list">
      {title ? <h2 className="recommendation-list__heading">{title}</h2> : null}
      {Array.isArray(items) ? (
        <ol className="recommendation-list__items">
          {items.map((item, i) => {
            const itemTitle =
              item && typeof item.title === 'string' && item.title !== '' ? item.title : null;
            return (
              <li key={i} className="recommendation-list__item">
                {itemTitle ? <strong className="recommendation-list__title">{itemTitle} </strong> : null}
                <span className="recommendation-list__body">{text(item ? item.body : undefined)}</span>
                <span className="recommendation-list__status"> Status: {UNAVAILABLE_TEXT}</span>
              </li>
            );
          })}
        </ol>
      ) : (
        <p>{UNAVAILABLE_TEXT}</p>
      )}
    </section>
  );
}

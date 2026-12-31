import type { StatusBadgeProps } from '../types';
import { UNAVAILABLE_TEXT } from '../types';

// Created under ref-raa-demo GOV-001 AUTH-060 (HRD-046 D-46-1).
//
// StatusBadge shows a status string exactly as written in the report
// (R-6: statuses such as NOT COMPUTED or PROVISIONAL PASS are kept verbatim).
// A missing or non-string value is shown as "Unavailable", never invented.
// The value is rendered as React text only; no dangerouslySetInnerHTML.

export function StatusBadge({ label, status }: StatusBadgeProps) {
  const shown = typeof status === 'string' && status !== '' ? status : UNAVAILABLE_TEXT;
  return (
    <div className="status-badge">
      {label ? <span className="status-badge__label">{label}</span> : null}
      <span
        className={`status-badge__value${shown === UNAVAILABLE_TEXT ? ' status-badge__value--unavailable' : ''}`}
      >
        {shown}
      </span>
    </div>
  );
}

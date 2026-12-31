import { useState, type FormEvent } from 'react';
import type { LeadInput } from '../api/types';
import { GEOGRAPHIES, INCOME_BANDS, OCCUPATION_CATEGORIES, PRODUCTS } from '../domain/constants';
import { humanise } from '../domain/labels';
import { emptyLead, validateLead, type LeadErrors } from '../domain/validation';

interface Props {
  onSubmit: (lead: LeadInput) => void;
  today: string;
  busy?: boolean;
  serverErrors?: Record<string, string>;
}

type Field = keyof LeadInput;

const TEXT_FIELDS: { name: Field; label: string; type: string; autoComplete: string; hint?: string }[] = [
  { name: 'full_name', label: 'Full name', type: 'text', autoComplete: 'name' },
  { name: 'email', label: 'Email', type: 'email', autoComplete: 'email' },
  { name: 'phone', label: 'Phone', type: 'tel', autoComplete: 'tel', hint: '10 to 15 digits, optional leading +' },
  { name: 'date_of_birth', label: 'Date of birth', type: 'text', autoComplete: 'bday', hint: 'YYYY-MM-DD' },
];

const SELECTS: { name: Field; label: string; options: readonly string[] }[] = [
  { name: 'product', label: 'Product', options: PRODUCTS },
  { name: 'income_band', label: 'Income band', options: INCOME_BANDS },
  { name: 'occupation_category', label: 'Occupation', options: OCCUPATION_CATEGORIES },
  { name: 'geography', label: 'Geography', options: GEOGRAPHIES },
];

export function LeadForm({ onSubmit, today, busy = false, serverErrors = {} }: Props) {
  const [lead, setLead] = useState<LeadInput>(emptyLead);
  const [errors, setErrors] = useState<LeadErrors>({});
  const shown: Record<string, string | undefined> = { ...serverErrors, ...errors };

  const set = (name: Field, value: string) => setLead((l) => ({ ...l, [name]: value }));

  function handleSubmit(e: FormEvent) {
    e.preventDefault();
    const found = validateLead(lead, today);
    setErrors(found);
    if (Object.keys(found).length > 0) return;
    const trimmed = Object.fromEntries(Object.entries(lead).map(([k, v]) => [k, v.trim()])) as unknown as LeadInput;
    onSubmit(trimmed);
  }

  const errorFor = (name: Field) =>
    shown[name] ? (
      <span className="field-error" id={`${name}-error`} data-testid={`error-${name}`}>
        {shown[name]}
      </span>
    ) : null;

  return (
    <form className="form-grid" onSubmit={handleSubmit} noValidate data-testid="lead-form">
      {TEXT_FIELDS.map((f) => (
        <div className="field" key={f.name}>
          <label htmlFor={f.name}>{f.label}</label>
          <input
            id={f.name}
            name={f.name}
            type={f.type}
            autoComplete={f.autoComplete}
            value={lead[f.name]}
            placeholder={f.hint}
            aria-invalid={shown[f.name] ? true : undefined}
            aria-describedby={shown[f.name] ? `${f.name}-error` : undefined}
            onChange={(e) => set(f.name, e.target.value)}
          />
          {errorFor(f.name)}
        </div>
      ))}
      {SELECTS.map((s) => (
        <div className="field" key={s.name}>
          <label htmlFor={s.name}>{s.label}</label>
          <select
            id={s.name}
            name={s.name}
            value={lead[s.name]}
            aria-invalid={shown[s.name] ? true : undefined}
            aria-describedby={shown[s.name] ? `${s.name}-error` : undefined}
            onChange={(e) => set(s.name, e.target.value)}
          >
            {s.name !== 'product' && <option value="">Select</option>}
            {s.options.map((o) => (
              <option key={o} value={o}>
                {humanise(o)}
              </option>
            ))}
          </select>
          {errorFor(s.name)}
        </div>
      ))}
      <div className="form-actions">
        <button type="submit" className="btn btn-primary" disabled={busy}>
          Register
        </button>
      </div>
    </form>
  );
}

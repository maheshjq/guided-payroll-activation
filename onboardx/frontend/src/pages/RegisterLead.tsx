import { useState } from 'react';
import { Link } from 'react-router-dom';
import { ApiError, registerLead } from '../api/client';
import type { LeadInput, LeadResponse } from '../api/types';
import { useAuth } from '../auth/AuthContext';
import { ErrorBanner } from '../components/ErrorBanner';
import { LeadForm } from '../components/LeadForm';
import { itemLabel } from '../domain/labels';
import { todayIso } from '../domain/validation';

export function RegisterLead() {
  const { startProspect } = useAuth();
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<unknown>(null);
  const [serverErrors, setServerErrors] = useState<Record<string, string>>({});
  const [created, setCreated] = useState<LeadResponse | null>(null);

  async function handleSubmit(lead: LeadInput) {
    setBusy(true);
    setError(null);
    setServerErrors({});
    try {
      const res = await registerLead(lead);
      startProspect({ caseId: res.case_id, token: res.prospect_token });
      setCreated(res);
    } catch (err) {
      if (err instanceof ApiError && err.code === 'VALIDATION_ERROR') setServerErrors(err.fields);
      setError(err);
    } finally {
      setBusy(false);
    }
  }

  if (created) {
    return (
      <section className="panel" data-testid="registration-success">
        <h1>Application started</h1>
        <p>
          Your case number is <strong data-testid="case-id">{created.case_id}</strong>. Keep this browser tab open: your
          access token is held for this session only.
        </p>
        <h2>Your document checklist</h2>
        <ul className="checklist-names" data-testid="checklist">
          {created.checklist.map((c) => (
            <li key={c.item} data-testid={`checklist-item-${c.item}`}>
              {itemLabel(c.item)} <span className="muted">({c.accepted_types.join(', ')})</span>
            </li>
          ))}
        </ul>
        <Link className="btn btn-primary" to="/case" data-testid="continue-to-documents">
          Upload documents
        </Link>
      </section>
    );
  }

  return (
    <section className="panel" data-testid="register-page">
      <h1>Apply for an account</h1>
      <p className="muted">All fields are required. Use synthetic details only.</p>
      <ErrorBanner error={error} />
      <LeadForm onSubmit={handleSubmit} today={todayIso()} busy={busy} serverErrors={serverErrors} />
    </section>
  );
}

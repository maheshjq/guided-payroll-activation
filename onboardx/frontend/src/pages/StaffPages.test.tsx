import { describe, expect, it } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { AuthProvider } from '../auth/AuthContext';
import { saveStaff } from '../auth/session';
import { caseFixture, fakeApi } from '../test/fakeApi';
import { AnalystCaseDetail } from './AnalystWorkbench';
import { ComplianceCaseDetail } from './Compliance';
import { Reports } from './Reports';
import { StaffLogin } from './StaffLogin';

function renderAt(path: string, pattern: string, element: React.ReactNode) {
  return render(
    <AuthProvider>
      <MemoryRouter initialEntries={[path]}>
        <Routes>
          <Route path={pattern} element={element} />
          <Route path="/analyst" element={<p>analyst home</p>} />
        </Routes>
      </MemoryRouter>
    </AuthProvider>,
  );
}

describe('staff pages', () => {
  it('NFR-04 logs a demo analyst in and opens the workbench', async () => {
    fakeApi({ 'POST /auth/login': { token: 'k', role: 'KYC_ANALYST', username: 'analyst' } });
    renderAt('/login', '/login', <StaffLogin />);
    const user = userEvent.setup();
    await user.click(screen.getByRole('button', { name: 'Use KYC analyst' }));
    await user.click(screen.getByRole('button', { name: 'Log in' }));
    expect(await screen.findByText('analyst home')).toBeInTheDocument();
    expect(JSON.parse(sessionStorage.getItem('onboardx.staff') ?? '{}').role).toBe('KYC_ANALYST');
  });

  it('AC-09.3 lets the analyst reject a document with a reason code', async () => {
    saveStaff({ token: 'k', role: 'KYC_ANALYST', username: 'analyst' });
    const calls = fakeApi({
      'GET /cases/OBX-000042': caseFixture({ state: 'CLASSIFIED' }),
      'POST /analyst/documents/1/review': (init: RequestInit | undefined) => {
        const body = JSON.parse(String(init?.body));
        const doc = { ...caseFixture().documents[0], status: body.decision, rejection_reason: body.reason_code };
        return { body: caseFixture({ state: 'CLASSIFIED', documents: [doc] }) };
      },
    });
    renderAt('/analyst/cases/OBX-000042', '/analyst/cases/:caseId', <AnalystCaseDetail />);
    const user = userEvent.setup();
    await user.selectOptions(await screen.findByTestId('reject-reason'), 'DOC_EXPIRED');
    expect(screen.getByTestId('verify')).toHaveAccessibleName('Verify ID proof');
    expect(screen.getByTestId('reject')).toHaveAccessibleName('Reject ID proof');
    expect(screen.getByLabelText('Rejection reason for ID proof')).toBe(screen.getByTestId('reject-reason'));
    await user.click(screen.getByTestId('reject'));
    expect(await screen.findByTestId('doc-rejection')).toHaveTextContent('Document expired');
    const review = calls.find((c) => c.key === 'POST /analyst/documents/1/review');
    expect(JSON.parse(String(review?.init?.body))).toEqual({ decision: 'REJECTED', reason_code: 'DOC_EXPIRED' });
  });

  it('AC-08.1 validates the comment and records a compliance override', async () => {
    saveStaff({ token: 'c', role: 'COMPLIANCE_OFFICER', username: 'compliance' });
    const review = caseFixture({
      state: 'MANUAL_REVIEW',
      screening: { hits: [{ entry_id: 'WL-0001', list_type: 'SANCTIONS', rule: 'SCR-EXACT-v1' }], screened_at: 'x' },
    });
    const calls = fakeApi({
      'GET /cases/OBX-000042': review,
      'POST /compliance/cases/OBX-000042/override': () => ({
        body: {
          ...review,
          state: 'APPROVED',
          overrides: [
            {
              type: 'DECISION',
              actor: 'compliance',
              from: 'MANUAL_REVIEW',
              to: 'APPROVED',
              reason_code: 'CLEARED_FALSE_POSITIVE',
              comment: 'Different person entirely',
              created_at: '2026-01-01T12:00:00Z',
            },
          ],
        },
      }),
    });
    renderAt('/compliance/cases/OBX-000042', '/compliance/cases/:caseId', <ComplianceCaseDetail />);
    const user = userEvent.setup();
    expect(await screen.findByTestId('screening-hits')).toHaveTextContent('WL-0001');
    await user.type(screen.getByLabelText('Comment', { selector: '#override-comment' }), 'short');
    await user.click(screen.getByTestId('submit-override'));
    expect(screen.getByTestId('comment-help')).toHaveTextContent('Comment must be 10 to 500 characters');
    expect(screen.getByLabelText('Comment', { selector: '#override-comment' })).toHaveFocus();
    expect(calls.some((c) => c.key.startsWith('POST'))).toBe(false);
    await user.type(screen.getByLabelText('Comment', { selector: '#override-comment' }), ' but now long enough');
    await user.click(screen.getByTestId('submit-override'));
    expect(await screen.findByTestId('override-record')).toHaveTextContent('CLEARED_FALSE_POSITIVE');
    expect(screen.getByTestId('state-badge')).toHaveTextContent('Approved');
  });

  it('AC-08.3 links the band comment rule and error, and heads each document card', async () => {
    saveStaff({ token: 'c', role: 'COMPLIANCE_OFFICER', username: 'compliance' });
    fakeApi({ 'GET /cases/OBX-000042': caseFixture({ state: 'MANUAL_REVIEW' }) });
    renderAt('/compliance/cases/OBX-000042', '/compliance/cases/:caseId', <ComplianceCaseDetail />);
    const band = await screen.findByLabelText('Comment', { selector: '#band-comment' });
    expect(band).toHaveAccessibleDescription('0 / 500 characters, at least 10');
    await userEvent.setup().click(screen.getByTestId('submit-band'));
    expect(band).toHaveFocus();
    expect(band).toHaveAttribute('aria-invalid', 'true');
    expect(band).toHaveAccessibleDescription('Comment must be 10 to 500 characters');
    expect(screen.getByRole('heading', { level: 3, name: 'ID proof' })).toBeInTheDocument();
  });

  it('AC-10.1 renders the funnel, backlog and rejection reasons', async () => {
    saveStaff({ token: 'a', role: 'ADMIN', username: 'admin' });
    fakeApi({
      'GET /reports/summary': {
        tat_by_product: { SAVINGS: { decided_cases: 1, avg_seconds: 1800 } },
        funnel: { INITIATED: 2, APPROVED: 1, MANUAL_REVIEW: 1 },
        manual_review_backlog: { count: 1, oldest_age_seconds: 600 },
        avg_time_per_stage: [{ from: 'INITIATED', to: 'DOCS_SUBMITTED', count: 2, avg_seconds: 450 }],
        top_rejection_reasons: [{ reason_code: 'POLICY_DECLINE', count: 1 }],
        dropped_leads: 0,
      },
    });
    renderAt('/reports', '/reports', <Reports />);
    expect(await screen.findByTestId('backlog-count')).toHaveTextContent('1');
    expect(screen.getByTestId('funnel-INITIATED')).toHaveTextContent('2');
    expect(screen.getByTestId('funnel-APPROVED')).toHaveTextContent('1');
    expect(screen.getByTestId('reason-POLICY_DECLINE')).toHaveTextContent('Policy decline');
    expect(screen.getByTestId('report-tat')).toHaveTextContent('30m');
  });
});

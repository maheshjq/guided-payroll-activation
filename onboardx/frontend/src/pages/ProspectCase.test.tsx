import { describe, expect, it } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { AuthProvider } from '../auth/AuthContext';
import { saveProspect } from '../auth/session';
import { caseFixture, fakeApi } from '../test/fakeApi';
import { ProspectCase } from './ProspectCase';

function renderPage() {
  saveProspect({ caseId: 'OBX-000042', token: 'ptok' });
  return render(
    <AuthProvider>
      <MemoryRouter>
        <ProspectCase />
      </MemoryRouter>
    </AuthProvider>,
  );
}

describe('ProspectCase page', () => {
  it('AC-02.1 shows the missing items when submit returns CHECKLIST_INCOMPLETE', async () => {
    fakeApi({
      'GET /cases/OBX-000042': caseFixture(),
      'GET /cases/OBX-000042/notifications': [],
      'POST /cases/OBX-000042/submit': () => ({
        status: 422,
        body: { error: 'CHECKLIST_INCOMPLETE', message: 'Checklist incomplete', details: { missing_items: ['PHOTOGRAPH'] } },
      }),
    });
    renderPage();
    await userEvent.setup().click(await screen.findByTestId('submit-case'));
    expect(await screen.findByTestId('missing-items')).toHaveTextContent('PHOTOGRAPH');
    expect(screen.getByTestId('state-badge')).toHaveTextContent('Initiated');
  });

  it('AC-03 uploads a sample file and shows the classification feedback', async () => {
    let uploaded = false;
    const calls = fakeApi({
      'GET /cases/OBX-000042': () => ({
        body: uploaded
          ? caseFixture({
              checklist: [
                { item: 'ID_PROOF', satisfied: true, latest_document_id: 1, accepted_types: ['PAN_CARD'] },
                { item: 'PHOTOGRAPH', satisfied: false, latest_document_id: 2, accepted_types: ['PHOTOGRAPH'] },
              ],
              documents: [
                ...caseFixture().documents,
                {
                  ...caseFixture().documents[0],
                  document_id: 2,
                  checklist_item: 'PHOTOGRAPH',
                  filename: 'holiday_photo.png',
                  document_type: 'UNRECOGNISED',
                  recognised: false,
                  confidence_bp: 0,
                  flags: ['UNRECOGNISED_DOCUMENT'],
                },
              ],
            })
          : caseFixture(),
      }),
      'GET /cases/OBX-000042/notifications': [],
      'POST /cases/OBX-000042/documents': () => {
        uploaded = true;
        return { status: 201, body: {} };
      },
    });
    renderPage();
    const card = await screen.findByTestId('item-PHOTOGRAPH');
    expect(screen.getByLabelText('Choose file for Photograph')).toBeInTheDocument();
    const user = userEvent.setup();
    await user.click(card.querySelector('summary') as HTMLElement);
    await user.click(screen.getAllByRole('button', { name: 'holiday_photo.png' })[1]);
    expect(await screen.findByTestId('flag-UNRECOGNISED_DOCUMENT')).toBeInTheDocument();
    const status = screen.getByTestId('upload-status-PHOTOGRAPH');
    expect(status).toHaveAttribute('role', 'status');
    expect(status).toHaveAttribute('aria-live', 'polite');
    expect(status).toHaveTextContent('holiday_photo.png classified as Unrecognised');
    expect(status).toHaveTextContent('Flags: Unrecognised document.');
    expect(calls.some((c) => c.key === 'POST /cases/OBX-000042/documents')).toBe(true);
  });

  it('AC-07 shows the account number and notifications of an approved case', async () => {
    fakeApi({
      'GET /cases/OBX-000042': caseFixture({
        state: 'APPROVED',
        risk: { band: 'LOW', score: 25, rule_version: 'RISK-v1' },
        decision: { outcome: 'APPROVED', reason_codes: [], actor: 'system', decided_at: '2026-01-01T11:00:00Z' },
        account: { account_number: 'OBXA0000000001' },
      }),
      'GET /cases/OBX-000042/notifications': [
        { channel: 'EMAIL', template: 'CASE_STATE_CHANGED', state: 'APPROVED', created_at: '2026-01-01T11:00:00Z' },
      ],
    });
    renderPage();
    expect(await screen.findByTestId('account-number')).toHaveTextContent('OBXA0000000001');
    expect(screen.getByTestId('risk-band')).toHaveTextContent('LOW');
    expect(screen.getByTestId('notifications')).toHaveTextContent('CASE_STATE_CHANGED');
    expect(screen.queryByTestId('submit-case')).not.toBeInTheDocument();
  });
});

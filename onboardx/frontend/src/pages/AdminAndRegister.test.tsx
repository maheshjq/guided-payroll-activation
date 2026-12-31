import { describe, expect, it } from 'vitest';
import { render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { AuthProvider } from '../auth/AuthContext';
import { saveStaff } from '../auth/session';
import { fakeApi } from '../test/fakeApi';
import { AdminConsole } from './AdminConsole';
import { RegisterLead } from './RegisterLead';

const points = { age: { '18_25': 15 }, geography: { DOMESTIC_METRO: 5 } };
const published = { version_id: 'RISK-v1', name: 'RISK-v1', status: 'PUBLISHED', low_max: 30, medium_max: 55, points, published_at: '2026-01-01T00:00:00Z' };
const draft = { ...published, version_id: 'RISK-v2', name: 'Draft two', status: 'DRAFT', published_at: null };

function wrap(node: React.ReactNode) {
  return render(
    <AuthProvider>
      <MemoryRouter>{node}</MemoryRouter>
    </AuthProvider>,
  );
}

describe('admin console and registration', () => {
  it('AC-06.5 shows published rules read-only and saves a draft only with integer values', async () => {
    saveStaff({ token: 'a', role: 'ADMIN', username: 'admin' });
    const calls = fakeApi({
      'GET /admin/checklists': [{ checklist_version_id: 1, product: 'SAVINGS', version: 1, items: [{ item: 'ID_PROOF', accepted_types: [] }], created_at: '2026-01-01T00:00:00Z' }],
      'GET /admin/rule-versions': [published, draft],
      'GET /admin/watchlist': [{ entry_id: 'WL-0001', full_name: 'Viktor Andrel Kasimov', list_type: 'SANCTIONS', source: 'S', added_at: 'x' }],
      'GET /admin/users': [{ username: 'analyst', role: 'KYC_ANALYST', created_at: '2026-01-01T00:00:00Z' }],
      'PUT /admin/rule-versions/RISK-v2': (init: RequestInit | undefined) => ({ body: { ...draft, ...JSON.parse(String(init?.body)) } }),
      'POST /admin/rule-versions/RISK-v2/publish': { ...draft, status: 'PUBLISHED' },
      'POST /admin/watchlist': { status: 201, body: {} },
    });
    wrap(<AdminConsole />);
    expect(await screen.findByTestId('rule-readonly-RISK-v1')).toHaveTextContent('LOW up to 30');
    const editor = await screen.findByTestId('rule-editor-RISK-v2');
    const user = userEvent.setup();
    const low = within(editor).getByLabelText('LOW up to (low_max)');
    await user.clear(low);
    await user.type(low, '2.5');
    await user.click(within(editor).getByRole('button', { name: 'Save draft' }));
    expect(within(editor).getByRole('alert')).toHaveTextContent('whole numbers');
    expect(calls.some((c) => c.key.startsWith('PUT'))).toBe(false);

    await user.clear(low);
    await user.type(low, '28');
    await user.click(within(editor).getByRole('button', { name: 'Save draft' }));
    const put = calls.find((c) => c.key === 'PUT /admin/rule-versions/RISK-v2');
    expect(JSON.parse(String(put?.init?.body))).toEqual({ low_max: 28, medium_max: 55, points });
    await user.click(within(editor).getByRole('button', { name: 'Publish' }));
    expect(calls.some((c) => c.key === 'POST /admin/rule-versions/RISK-v2/publish')).toBe(true);

    expect(screen.getByTestId('watchlist-table')).toHaveTextContent('Viktor Andrel Kasimov');
    expect(screen.getByTestId('users-table')).toHaveTextContent('analyst');
    await user.type(screen.getByLabelText('Full name'), 'Synthetic Added Person');
    await user.click(screen.getByRole('button', { name: 'Add entry' }));
    const add = calls.find((c) => c.key === 'POST /admin/watchlist');
    expect(JSON.parse(String(add?.init?.body))).toMatchObject({ full_name: 'Synthetic Added Person', list_type: 'SANCTIONS' });
  });

  it('AC-01.1 registers a lead and shows the case id and checklist', async () => {
    fakeApi({
      'POST /leads': {
        status: 201,
        body: {
          case_id: 'OBX-000007',
          prospect_token: 'p',
          state: 'INITIATED',
          checklist: [
            { item: 'ID_PROOF', satisfied: false, latest_document_id: null, accepted_types: ['PAN_CARD'] },
            { item: 'PHOTOGRAPH', satisfied: false, latest_document_id: null, accepted_types: ['PHOTOGRAPH'] },
          ],
        },
      },
    });
    wrap(<RegisterLead />);
    const user = userEvent.setup();
    await user.type(screen.getByLabelText('Full name'), 'Asha Test');
    await user.type(screen.getByLabelText('Email'), 'asha@example.test');
    await user.type(screen.getByLabelText('Phone'), '9812345678');
    await user.type(screen.getByLabelText('Date of birth'), '1990-01-01');
    await user.selectOptions(screen.getByLabelText('Income band'), 'BELOW_3L');
    await user.selectOptions(screen.getByLabelText('Occupation'), 'STUDENT');
    await user.selectOptions(screen.getByLabelText('Geography'), 'DOMESTIC_METRO');
    await user.click(screen.getByRole('button', { name: 'Register' }));
    expect(await screen.findByTestId('case-id')).toHaveTextContent('OBX-000007');
    expect(screen.getByTestId('checklist-item-PHOTOGRAPH')).toBeInTheDocument();
    expect(JSON.parse(sessionStorage.getItem('onboardx.prospect') ?? '{}')).toEqual({ caseId: 'OBX-000007', token: 'p' });
  });

  it('AC-01.3 shows server validation errors next to the fields', async () => {
    fakeApi({
      'POST /leads': {
        status: 422,
        body: { error: 'VALIDATION_ERROR', message: 'Lead details are invalid', details: { fields: { email: 'already used (synthetic)' } } },
      },
    });
    wrap(<RegisterLead />);
    const user = userEvent.setup();
    await user.type(screen.getByLabelText('Full name'), 'Asha Test');
    await user.type(screen.getByLabelText('Email'), 'asha@example.test');
    await user.type(screen.getByLabelText('Phone'), '9812345678');
    await user.type(screen.getByLabelText('Date of birth'), '1990-01-01');
    await user.selectOptions(screen.getByLabelText('Income band'), 'BELOW_3L');
    await user.selectOptions(screen.getByLabelText('Occupation'), 'STUDENT');
    await user.selectOptions(screen.getByLabelText('Geography'), 'DOMESTIC_METRO');
    await user.click(screen.getByRole('button', { name: 'Register' }));
    expect(await screen.findByTestId('error-email')).toHaveTextContent('already used (synthetic)');
    expect(screen.getByTestId('error-banner')).toHaveTextContent('VALIDATION_ERROR');
  });
});

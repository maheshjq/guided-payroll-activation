import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import * as api from './client';
import { ApiError } from './client';

type Call = [string, RequestInit | undefined];

function mockFetch(status: number, body: unknown) {
  const fn = vi.fn(async (..._args: Call) =>
    new Response(body === undefined ? null : JSON.stringify(body), {
      status,
      headers: { 'Content-Type': 'application/json' },
    }),
  );
  vi.stubGlobal('fetch', fn);
  return fn;
}

const header = (init: RequestInit | undefined, name: string) => new Headers(init?.headers).get(name);

describe('API client', () => {
  beforeEach(() => vi.unstubAllGlobals());
  afterEach(() => vi.unstubAllGlobals());

  it('AC-01 posts a lead as JSON and returns the case and token', async () => {
    const fetchFn = mockFetch(201, { case_id: 'OBX-000001', prospect_token: 't', state: 'INITIATED', checklist: [] });
    const lead = {
      full_name: 'Asha Test',
      email: 'a@b.co',
      phone: '9812345678',
      date_of_birth: '1990-01-01',
      product: 'SAVINGS',
      income_band: 'BELOW_3L',
      occupation_category: 'SALARIED',
      geography: 'DOMESTIC_METRO',
    };
    const res = await api.registerLead(lead);
    expect(res.case_id).toBe('OBX-000001');
    const [url, init] = fetchFn.mock.calls[0];
    expect(url).toBe('/api/leads');
    expect(init?.method).toBe('POST');
    expect(header(init, 'Content-Type')).toBe('application/json');
    expect(JSON.parse(String(init?.body))).toEqual(lead);
  });

  it('AC-02 surfaces CHECKLIST_INCOMPLETE with the missing items from the error envelope', async () => {
    mockFetch(422, {
      error: 'CHECKLIST_INCOMPLETE',
      message: 'Checklist incomplete: PHOTOGRAPH',
      details: { missing_items: ['PHOTOGRAPH'] },
    });
    const err = await api.submitCase('OBX-000001', 'tok').catch((e: unknown) => e);
    expect(err).toBeInstanceOf(ApiError);
    const apiErr = err as ApiError;
    expect(apiErr.status).toBe(422);
    expect(apiErr.code).toBe('CHECKLIST_INCOMPLETE');
    expect(apiErr.details.missing_items).toEqual(['PHOTOGRAPH']);
  });

  it('AC-03 uploads a document as multipart with the checklist item and bearer token', async () => {
    const fetchFn = mockFetch(201, { document_id: 1, flags: ['UNRECOGNISED_DOCUMENT'] });
    const file = new File(['x'], 'holiday_photo.png');
    const doc = await api.uploadDocument('OBX-000001', 'ID_PROOF', file, 'tok');
    expect(doc.flags).toEqual(['UNRECOGNISED_DOCUMENT']);
    const [url, init] = fetchFn.mock.calls[0];
    expect(url).toBe('/api/cases/OBX-000001/documents');
    expect(header(init, 'Authorization')).toBe('Bearer tok');
    const form = init?.body as FormData;
    expect(form.get('checklist_item')).toBe('ID_PROOF');
    expect((form.get('file') as File).name).toBe('holiday_photo.png');
    expect(header(init, 'Content-Type')).toBeNull();
  });

  it('NFR-04 maps a 403 to a FORBIDDEN ApiError', async () => {
    mockFetch(403, { error: 'FORBIDDEN', message: 'Role KYC_ANALYST may not perform this action', details: {} });
    await expect(api.complianceQueue('tok')).rejects.toMatchObject({ status: 403, code: 'FORBIDDEN' });
  });

  it('handles a non-JSON error body with a generic code', async () => {
    vi.stubGlobal('fetch', vi.fn(async () => new Response('boom', { status: 500 })));
    await expect(api.health()).rejects.toMatchObject({ status: 500, code: 'HTTP_500' });
  });

  it('AC-05 encodes the analyst state filter in the query string', async () => {
    const fetchFn = mockFetch(200, []);
    await api.analystCases('tok', 'MANUAL_REVIEW');
    await api.analystCases('tok');
    expect(fetchFn.mock.calls[0][0]).toBe('/api/analyst/cases?state=MANUAL_REVIEW');
    expect(fetchFn.mock.calls[1][0]).toBe('/api/analyst/cases');
  });

  it('AC-08 sends the compliance override body', async () => {
    const fetchFn = mockFetch(200, { case_id: 'OBX-000002', state: 'APPROVED' });
    await api.overrideDecision('OBX-000002', 'APPROVE', 'CLEARED_FALSE_POSITIVE', 'Name is a false positive', 'tok');
    const [url, init] = fetchFn.mock.calls[0];
    expect(url).toBe('/api/compliance/cases/OBX-000002/override');
    expect(JSON.parse(String(init?.body))).toEqual({
      decision: 'APPROVE',
      reason_code: 'CLEARED_FALSE_POSITIVE',
      comment: 'Name is a false positive',
    });
  });

  it('AC-06.5 reports RULE_VERSION_IMMUTABLE on editing a published rule', async () => {
    mockFetch(409, { error: 'RULE_VERSION_IMMUTABLE', message: 'Published', details: {} });
    const err = (await api
      .updateRuleVersion('RISK-v1', { low_max: 30, medium_max: 55, points: {} }, 'tok')
      .catch((e: unknown) => e)) as ApiError;
    expect(err.code).toBe('RULE_VERSION_IMMUTABLE');
    expect(err.message).toBe('Published');
  });

  it('AC-10 reads the reports summary with the admin token', async () => {
    const fetchFn = mockFetch(200, { dropped_leads: 0 });
    const res = await api.reportsSummary('admintok');
    expect(res.dropped_leads).toBe(0);
    expect(header(fetchFn.mock.calls[0][1], 'Authorization')).toBe('Bearer admintok');
  });
});

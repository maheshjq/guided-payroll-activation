import { vi } from 'vitest';
import type { CaseObject } from '../api/types';

type Handler = (init: RequestInit | undefined, url: string) => { status?: number; body: unknown };

/** Stubs global fetch with handlers keyed by "METHOD /path" (query string included). */
export function fakeApi(routes: Record<string, Handler | unknown>) {
  const calls: { key: string; init: RequestInit | undefined }[] = [];
  const fn = vi.fn(async (url: string, init?: RequestInit) => {
    const key = `${init?.method ?? 'GET'} ${url.replace(/^\/api/, '')}`;
    calls.push({ key, init });
    if (!(key in routes)) return new Response(JSON.stringify({ error: 'NOT_FOUND', message: key, details: {} }), { status: 404 });
    const route = routes[key];
    const isResult = (v: unknown): v is { status: number; body: unknown } =>
      !!v && typeof v === 'object' && 'status' in v && 'body' in v;
    const result = typeof route === 'function' ? (route as Handler)(init, url) : isResult(route) ? route : { body: route };
    return new Response(JSON.stringify(result.body), { status: result.status ?? 200 });
  });
  vi.stubGlobal('fetch', fn);
  return calls;
}

export function caseFixture(over: Partial<CaseObject> = {}): CaseObject {
  return {
    case_id: 'OBX-000042',
    product: 'SAVINGS',
    state: 'INITIATED',
    created_at: '2026-01-01T10:00:00Z',
    prospect: { full_name: 'Test Person' },
    checklist: [
      { item: 'ID_PROOF', satisfied: true, latest_document_id: 1, accepted_types: ['PAN_CARD'] },
      { item: 'PHOTOGRAPH', satisfied: false, latest_document_id: null, accepted_types: ['PHOTOGRAPH'] },
    ],
    documents: [
      {
        document_id: 1,
        checklist_item: 'ID_PROOF',
        filename: 'pan_card.pdf',
        size_bytes: 10,
        document_type: 'PAN_CARD',
        recognised: true,
        confidence_bp: 9800,
        flags: [],
        status: 'UPLOADED',
        rejection_reason: null,
        uploaded_at: '2026-01-01T10:01:00Z',
      },
    ],
    screening: null,
    risk: null,
    decision: null,
    account: null,
    overrides: [],
    timeline: [{ at: '2026-01-01T10:00:00Z', event: 'CASE_CREATED', from: null, to: 'INITIATED', actor: 'prospect', detail: null }],
    ...over,
  };
}

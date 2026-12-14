// API client for the RAA demonstration API.
//
// Adapted under ref-raa-demo GOV-001 AUTH-059 from Task 16 ui/src/api/client.ts (commit 26ebe131).
//
// Owns two operations for one of the four approved views:
//   * fetchRaaView: GET /api/raa/views/{view} — the approved fixture layout;
//   * generateRaaView: POST /api/raa/views/{view}/generate — a model-proposed
//     layout that the server has already validated and checked for
//     completeness (ref-raa-demo GOV-001 AUTH-068). The request carries no prompt and no
//     user input: the body is always {}.
// In both cases the payload comes from the server's deterministic adapter.
//
// The server-side Python validator is the authoritative layout check; this
// file runs only a small OUTER-ENVELOPE guard ({layout, payload} shape,
// version, approved component names, view echo, fixture source) so a
// clearly-malformed body cannot even reach render(). It is not a
// re-implementation of domain/validator.py.
//
// The response is fetched with cache 'no-store'. Error messages never
// include payload values. No fetch fallback on failure: if the API fails,
// the caller shows an error UI.

import type { LayoutSource, Payload, UISpec, View } from '../types';
import { APPROVED_COMPONENT_NAMES, APPROVED_VIEWS } from '../types';

const _APPROVED = new Set<string>(APPROVED_COMPONENT_NAMES);

// --- fetch shim -------------------------------------------------------------

// A minimal fetch-shaped type so callers can inject a mock in tests
// without dragging in DOM lib types.
export type FetcherLike = (
  input: string,
  init?: {
    signal?: AbortSignal;
    cache?: 'no-store';
    method?: 'GET' | 'POST';
    headers?: Record<string, string>;
    body?: string;
  },
) => Promise<{
  ok: boolean;
  status: number;
  json(): Promise<unknown>;
}>;

// The path is chosen from this frozen, compile-time map. A view value is a
// key lookup, never a path fragment, so nothing from the UI or the server
// can steer the request to a different endpoint.
export const RAA_VIEW_PATHS: Readonly<Record<View, string>> = Object.freeze({
  overview: '/api/raa/views/overview',
  findings: '/api/raa/views/findings',
  governance: '/api/raa/views/governance',
  recommendations: '/api/raa/views/recommendations',
});

// Generation paths, also a frozen compile-time map.
export const RAA_GENERATE_PATHS: Readonly<Record<View, string>> = Object.freeze({
  overview: '/api/raa/views/overview/generate',
  findings: '/api/raa/views/findings/generate',
  governance: '/api/raa/views/governance/generate',
  recommendations: '/api/raa/views/recommendations/generate',
});

export interface ViewResponse {
  layout: UISpec;
  payload: Payload;
}

/** Return the request path for a view. Throws on anything not approved. */
export function buildRaaViewUrl(view: View): string {
  // Own-property check: inherited keys like 'toString' or '__proto__'
  // must not resolve to anything.
  if (!Object.prototype.hasOwnProperty.call(RAA_VIEW_PATHS, view)) {
    throw new Error('Unknown RAA view requested');
  }
  return RAA_VIEW_PATHS[view];
}

/** Return the generation path for a view. Throws on anything not approved. */
export function buildRaaGenerateUrl(view: View): string {
  if (!Object.prototype.hasOwnProperty.call(RAA_GENERATE_PATHS, view)) {
    throw new Error('Unknown RAA view requested');
  }
  return RAA_GENERATE_PATHS[view];
}

/** Best-effort, text-only summary of a controlled error body
 *  (`{error: slug, detail: string | string[]}`) for the error UI.
 *  Returns '' when the body is not that shape. The result is shown as
 *  React text content only. */
export function describeErrorBody(body: unknown): string {
  if (!body || typeof body !== 'object' || Array.isArray(body)) return '';
  const b = body as { error?: unknown; detail?: unknown };
  const slug = typeof b.error === 'string' ? b.error : '';
  let detail = '';
  if (typeof b.detail === 'string') {
    detail = b.detail;
  } else if (Array.isArray(b.detail)) {
    detail = b.detail.filter((d): d is string => typeof d === 'string').join('; ');
  }
  const summary = [slug, detail].filter(Boolean).join(': ');
  return summary.slice(0, 500);
}

// --- Response guards -------------------------------------------------------

function isPlainObject(value: unknown): value is Record<string, unknown> {
  return !!value && typeof value === 'object' && !Array.isArray(value);
}

export function assertLooksLikeViewResponse(
  value: unknown,
  view: View,
  expectedSource: LayoutSource = 'fixture',
): asserts value is ViewResponse {
  if (!isPlainObject(value)) {
    throw new Error('API response must be a JSON object');
  }
  const { layout, payload } = value as { layout?: unknown; payload?: unknown };

  if (!isPlainObject(payload)) {
    throw new Error('API response .payload must be a JSON object');
  }

  if (!isPlainObject(layout)) {
    throw new Error('API response .layout must be a JSON object');
  }
  if (layout.version !== 'raa-v0') {
    throw new Error('API response .layout.version must be "raa-v0"');
  }
  const meta = layout.meta;
  if (!isPlainObject(meta)) {
    throw new Error('API response .layout.meta must be a JSON object');
  }
  if (meta.view !== view || !(APPROVED_VIEWS as readonly unknown[]).includes(meta.view)) {
    throw new Error('API response .layout.meta.view does not match the requested view');
  }
  if (meta.layout_source !== expectedSource) {
    throw new Error(`API response .layout.meta.layout_source must be "${expectedSource}"`);
  }
  if (!Array.isArray(layout.nodes)) {
    throw new Error('API response .layout.nodes must be an array');
  }
  for (const node of layout.nodes) {
    const component = isPlainObject(node) ? node.component : undefined;
    if (typeof component !== 'string' || !_APPROVED.has(component)) {
      throw new Error('API response .layout.nodes contains a component that is not approved');
    }
  }
}

// --- Fetch ------------------------------------------------------------------

export async function fetchRaaView(
  view: View,
  fetcher: FetcherLike = fetch as unknown as FetcherLike,
  init?: { signal?: AbortSignal },
): Promise<ViewResponse> {
  const url = buildRaaViewUrl(view);
  const response = await fetcher(url, { ...init, cache: 'no-store' });
  return readViewResponse(response, url, view, 'fixture');
}

/** Ask the server for a model-proposed layout. The body is always {}: no
 *  prompt and no user input is sent. The server validates the layout and
 *  checks completeness before building the payload. */
export async function generateRaaView(
  view: View,
  fetcher: FetcherLike = fetch as unknown as FetcherLike,
  init?: { signal?: AbortSignal },
): Promise<ViewResponse> {
  const url = buildRaaGenerateUrl(view);
  const response = await fetcher(url, {
    ...init,
    cache: 'no-store',
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: '{}',
  });
  return readViewResponse(response, url, view, 'model');
}

async function readViewResponse(
  response: Awaited<ReturnType<FetcherLike>>,
  url: string,
  view: View,
  expectedSource: LayoutSource,
): Promise<ViewResponse> {
  if (!response.ok) {
    let reason = '';
    try {
      reason = describeErrorBody(await response.json());
    } catch {
      // Non-JSON error body: the status line alone is still accurate.
    }
    throw new Error(
      `RAA demo API responded with HTTP ${response.status} for ${url}` +
        (reason ? ` — ${reason}` : ''),
    );
  }
  let body: unknown;
  try {
    body = await response.json();
  } catch {
    throw new Error('RAA demo API response was not valid JSON');
  }
  assertLooksLikeViewResponse(body, view, expectedSource);
  return body;
}

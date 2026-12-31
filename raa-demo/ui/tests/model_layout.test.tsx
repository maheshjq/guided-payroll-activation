import { describe, test, expect } from 'vitest';
import { renderToStaticMarkup } from 'react-dom/server';
import { render } from '../src/render';
import { UnknownComponentError } from '../src/errors';
import {
  assertLooksLikeViewResponse,
  buildRaaGenerateUrl,
  fetchRaaView,
  generateRaaView,
  type FetcherLike,
} from '../src/api/client';
import { FIXTURE_LAYOUT_NOTICE, MODEL_LAYOUT_NOTICE, renderView } from '../src/App';
import type { Payload, UISpec } from '../src/types';

// Created under ref-raa-demo GOV-001 AUTH-068. SYNTHETIC DATA ONLY: every payload value
// below is an invented test string, never an assurance value
// (ref-raa-demo CLAUDE.md §10 (d); HRD-054 D-54-4).

const modelSpec: UISpec = {
  version: 'raa-v0',
  meta: { view: 'overview', layout_source: 'model' },
  nodes: [
    { component: 'Heading', props: { text: 'Overview', level: 1 } },
    { component: 'MetricTile', props: { label: 'Summary', value: { $bind: 'overview.summary' } } },
  ],
} as unknown as UISpec;

const payload: Payload = { 'overview.summary': 'SYNTHETIC-VALUE-1' } as unknown as Payload;

function fakeFetcher(status: number, body: unknown, calls: unknown[] = []): FetcherLike {
  return async (input, init) => {
    calls.push({ input, init });
    return { ok: status >= 200 && status < 300, status, json: async () => body };
  };
}

describe('model-generated layouts', () => {
  test('render only through the frozen registry', () => {
    const html = renderToStaticMarkup(render(modelSpec, payload));
    expect(html.includes('SYNTHETIC-VALUE-1')).toBe(true);
    const bad = { ...modelSpec, nodes: [{ component: 'Script', props: {} }] } as unknown as UISpec;
    expect(() => render(bad, payload)).toThrow(UnknownComponentError);
  });

  test('missing bound value still shows Unavailable', () => {
    const html = renderToStaticMarkup(render(modelSpec, {} as Payload));
    expect(html.includes('Unavailable')).toBe(true);
  });

  test('source indicator: model notice for model layouts, fixture notice for fixtures', () => {
    const modelHtml = renderToStaticMarkup(renderView({ kind: 'ready', spec: modelSpec, payload }));
    expect(modelHtml.includes('data-layout-source="model"')).toBe(true);
    expect(modelHtml.includes('not an independently verified assurance result')).toBe(true);
    expect(MODEL_LAYOUT_NOTICE.length > 0).toBe(true);
    const fixtureSpec = { ...modelSpec, meta: { view: 'overview', layout_source: 'fixture' } } as UISpec;
    const fixtureHtml = renderToStaticMarkup(renderView({ kind: 'ready', spec: fixtureSpec, payload }));
    expect(fixtureHtml.includes('data-layout-source="fixture"')).toBe(true);
    expect(fixtureHtml.includes(FIXTURE_LAYOUT_NOTICE)).toBe(true);
  });

  test('rejection shows the error panel with role=alert', () => {
    const html = renderToStaticMarkup(
      renderView({ kind: 'error', message: 'layout_rejected: [x] y', source: 'model' }),
    );
    expect(html.includes('role="alert"')).toBe(true);
    expect(html.includes('rejected or unavailable')).toBe(true);
  });
});

describe('client layout-source guard', () => {
  test('generate accepts only model layouts; fetch accepts only fixtures', () => {
    const body = { layout: modelSpec, payload: {} };
    expect(() => assertLooksLikeViewResponse(body, 'overview', 'model')).not.toThrow();
    expect(() => assertLooksLikeViewResponse(body, 'overview')).toThrow();
    const fixtureBody = { layout: { ...modelSpec, meta: { view: 'overview', layout_source: 'fixture' } }, payload: {} };
    expect(() => assertLooksLikeViewResponse(fixtureBody, 'overview', 'model')).toThrow();
  });

  test('generateRaaView posts {} with no-store to the frozen path', async () => {
    const calls: { input: string; init: Record<string, unknown> }[] = [];
    await generateRaaView('overview', fakeFetcher(200, { layout: modelSpec, payload: {} }, calls as unknown[]));
    expect(calls.length).toBe(1);
    expect(calls[0]!.input).toBe('/api/raa/views/overview/generate');
    expect(calls[0]!.init.method).toBe('POST');
    expect(calls[0]!.init.body).toBe('{}');
    expect(calls[0]!.init.cache).toBe('no-store');
    expect(buildRaaGenerateUrl('findings')).toBe('/api/raa/views/findings/generate');
  });

  test('generation error body is reported as slug and rule paths only', async () => {
    await expect(
      generateRaaView('overview', fakeFetcher(422, { error: 'completeness_rejected', detail: ['[mandatory_binding_missing] overview.operating_mode'] })),
    ).rejects.toThrow('completeness_rejected: [mandatory_binding_missing] overview.operating_mode');
  });

  test('a model layout served on the fixture route is refused', async () => {
    await expect(fetchRaaView('overview', fakeFetcher(200, { layout: modelSpec, payload: {} }))).rejects.toThrow(
      'layout_source must be "fixture"',
    );
  });

  test('unknown view names are refused before any request', () => {
    expect(() => buildRaaGenerateUrl('__proto__' as never)).toThrow();
  });
});

import { useEffect, useState, type ReactElement } from 'react';
import { render } from './render';
import type { LayoutSource, Payload, UISpec, View } from './types';
import { APPROVED_VIEWS } from './types';
import { buildRaaGenerateUrl, buildRaaViewUrl, fetchRaaView, generateRaaView } from './api/client';

// Adapted under ref-raa-demo GOV-001 AUTH-059 from Task 16 ui/src/App.tsx (commit 26ebe131);
// model-generation controls added under ref-raa-demo GOV-001 AUTH-068 (HRD-054 D-54-1).
//
// App is the demo shell. It fetches a layout and the in-memory payload for
// ONE approved view from the RAA demo API and hands both to the controlled
// renderer. It never composes components itself, never touches the component
// registry, and never constructs React elements from server-provided strings.
//
// Layout source: "fixture" (the approved layout, GET) or "model" (a
// model-proposed layout, POST .../generate, accepted only after server-side
// validation and completeness checks). The source is always shown. A model
// layout arranges presentation only: values always come from the server's
// deterministic report adapter. A rejected model layout shows the error
// panel; it is never silently replaced by the fixture.
//
// The payload is held in React state only. It is never written to
// localStorage, sessionStorage, the console or any other store
// (ref-raa-demo CLAUDE.md §10 (d)).

export const VIEW_OPTIONS: readonly { value: View; label: string }[] = [
  { value: 'overview', label: 'Overview' },
  { value: 'findings', label: 'Findings' },
  { value: 'governance', label: 'Governance / Traceability' },
  { value: 'recommendations', label: 'Pending decisions' },
];

/** Return `raw` only if it is one of `options`; otherwise undefined. */
export function pickOption<T extends string>(options: readonly T[], raw: string): T | undefined {
  return options.find((o) => o === raw);
}

export type FetchState =
  | { kind: 'loading'; source?: LayoutSource }
  | { kind: 'ready'; spec: UISpec; payload: Payload; source?: LayoutSource }
  | { kind: 'error'; message: string; source?: LayoutSource };

export const MODEL_LAYOUT_NOTICE =
  'Layout source: model-generated. A model proposed this arrangement; the server validated it ' +
  'and checked that mandatory content is present. The model did not produce, calculate or change ' +
  'any value: every value comes from the deterministic report adapter. This is not an ' +
  'independently verified assurance result.';

export const FIXTURE_LAYOUT_NOTICE = 'Layout source: fixture (approved layout).';

/** The visible layout-source indicator. */
export function renderSourceNotice(source: LayoutSource): ReactElement {
  if (source === 'model') {
    return (
      <p className="page__note page__note--model" role="note" data-layout-source="model">
        {MODEL_LAYOUT_NOTICE}
      </p>
    );
  }
  return (
    <p className="page__note" role="note" data-layout-source="fixture">
      {FIXTURE_LAYOUT_NOTICE}
    </p>
  );
}

// Pure view function. Given a state, return the ReactElement to show.
// Kept out of the component so tests can drive it without mounting.
export function renderView(state: FetchState): ReactElement {
  if (state.kind === 'loading') {
    return (
      <p className="page__note" role="status">
        {state.source === 'model'
          ? 'Requesting a model-generated layout from the RAA demo API…'
          : 'Loading view from the RAA demo API…'}
      </p>
    );
  }
  if (state.kind === 'error') {
    // Rendered directly (not through the registry Alert) so that a
    // renderer-level bug cannot itself hide the error UI.
    return (
      <div role="alert" className="alert alert--error">
        <h2 className="alert__title">
          {state.source === 'model'
            ? 'The model-generated layout was rejected or unavailable'
            : 'The view could not be loaded'}
        </h2>
        <p className="alert__body">{state.message}</p>
      </div>
    );
  }
  // The ONE trust-boundary line in this file.
  return (
    <>
      {renderSourceNotice(state.spec.meta.layout_source)}
      {render(state.spec, state.payload)}
    </>
  );
}

export function App() {
  const [state, setState] = useState<FetchState>({ kind: 'loading' });
  const [view, setView] = useState<View>('overview');
  const [source, setSource] = useState<LayoutSource>('fixture');
  // Bumped by "Reload" / "Generate" so the same request can be repeated.
  const [attempt, setAttempt] = useState(0);

  useEffect(() => {
    const controller = new AbortController();
    setState({ kind: 'loading', source });
    const request = source === 'model' ? generateRaaView : fetchRaaView;
    request(view, undefined, { signal: controller.signal })
      .then(({ layout, payload }) => {
        if (controller.signal.aborted) return;
        setState({ kind: 'ready', spec: layout, payload, source });
      })
      .catch((err: unknown) => {
        if (controller.signal.aborted) return;
        const message = err instanceof Error ? err.message : 'unknown error';
        setState({ kind: 'error', message, source });
      });
    return () => controller.abort();
  }, [view, source, attempt]);

  const busy = state.kind === 'loading';
  const url = source === 'model' ? buildRaaGenerateUrl(view) : buildRaaViewUrl(view);

  return (
    <main className="page">
      <header className="page__header">
        <p className="page__eyebrow">
          RAA Generative UI demonstration — engineering-time, local only (layout source: {source})
        </p>
        <form className="page__controls" onSubmit={(e) => e.preventDefault()}>
          <label>
            View{' '}
            <select
              value={view}
              disabled={busy}
              onChange={(e) => {
                const v = pickOption(APPROVED_VIEWS, e.target.value);
                if (v) setView(v);
              }}
            >
              {VIEW_OPTIONS.map((o) => (
                <option key={o.value} value={o.value}>
                  {o.label}
                </option>
              ))}
            </select>
          </label>
          <button type="button" disabled={busy} onClick={() => setAttempt((n) => n + 1)}>
            Reload
          </button>
          <button
            type="button"
            disabled={busy}
            onClick={() => {
              setSource('model');
              setAttempt((n) => n + 1);
            }}
          >
            Generate layout (model)
          </button>
          <button type="button" disabled={busy || source === 'fixture'} onClick={() => setSource('fixture')}>
            Back to fixture layout
          </button>
        </form>
        <p className="page__note">
          Layout requested from <code>{url}</code>, validated by <code>domain/validator.py</code>
          {source === 'model' ? ' and the completeness check' : ''}, and rendered through the
          controlled renderer. Values are read from the authorised Task 08.10 Stage 2 validation report at request
          time and are not stored.
        </p>
      </header>
      {renderView(state)}
    </main>
  );
}

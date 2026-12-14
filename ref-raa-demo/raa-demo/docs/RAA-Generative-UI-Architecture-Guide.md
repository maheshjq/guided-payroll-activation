# RAA Generative UI Demonstration
## Architecture and How It Works — A Beginner's Guide

| Attribute | Value |
|---|---|
| Status | DRAFT, engineering-time demonstration guide. Not VALIDATED or APPROVED (README §3). |
| Created | 2026-12-13 under GOV-001 AUTH-077 (Markdown edition of the AUTH-076 Word guide) |
| Scope | The `raa-demo/` folder only. `raa-demo/` is not part of the onboarding application, not production software, and not a replacement for the RAA assurance process (CLAUDE.md §10). |

> **Note:** This guide contains no assurance values, no report text, no credentials and no environment values. Settings are referred to by their environment-variable names only.

---

## 1. What this application is, in one page

The RAA Generative UI demonstration is a small local web application. It shows the results of the Repository Assurance Assistant (RAA) Task 8.4 validation as a dashboard with four views: **Overview**, **Findings**, **Governance / Traceability** and **Recommendations**.

The interesting part is how the dashboard's **layout** is decided. There are two ways:

- **Fixture layout:** a layout file written and approved in advance (a "fixture"). This is the safe default.
- **Model layout:** an AI model (Claude, running on Google's Vertex AI) proposes a new layout when you click **Generate layout (model)**.

In both cases the numbers, statuses and findings shown on screen come from the same deterministic code that reads the validation reports. The AI model never sees those values and never produces them. It only suggests how to arrange the page: which building blocks to use, in what order, with which approved headings.

### The core idea: the model proposes, the application decides

Think of the model as a junior designer who sketches a page layout on tracing paper. Before the sketch is used, a strict reviewer (the application) checks every line of it against a rulebook: only approved building blocks, only approved labels, only data slots that belong to this page, nothing missing that must be shown. If any rule is broken, the sketch is rejected and you see an error. It is never "fixed up" and never silently swapped for the fixture.

---

## 2. The big picture

| Part | Technology | Folder | What it does |
|---|---|---|---|
| Browser UI | React + TypeScript, served by Vite | `raa-demo/ui` | Shows the dashboard and the buttons; asks the API for a layout |
| Backend API | Python, FastAPI, run by uvicorn | `raa-demo/api` | Receives requests, runs checks, returns layout + values |
| Rules and values | Python | `raa-demo/domain`, `raa-demo/adapter`, `raa-demo/schemas`, `raa-demo/fixtures` | The rulebook (validator, schema, completeness) and the value reader (adapter) |
| Model gateway | Python + Anthropic SDK for Vertex AI | `raa-demo/ai` | Builds the prompt, calls the model, parses the answer strictly |

Everything runs on your own computer only. The browser talks to the UI server at `http://127.0.0.1:5173`; the UI server forwards API calls to `http://127.0.0.1:8000`. `127.0.0.1` means "this machine only": nothing is reachable from outside.

### Architecture diagram

Configuration nodes are dashed yellow boxes. Solid arrows are runtime flow, thick arrows are HTTP or external calls, dotted arrows are configuration, rules, error paths or verification.

```mermaid
flowchart TB
    classDef cfg fill:#fff7d6,stroke:#b38f00,stroke-dasharray:4 3,color:#3d3000
    classDef code fill:#e8f1ff,stroke:#2f6fd0,color:#0b2a5c
    classDef ext fill:#f3e8ff,stroke:#7a3fc4,color:#2e0f5c
    classDef data fill:#e9f7ec,stroke:#2e8b47,color:#0f3d1c
    classDef gov fill:#fdecec,stroke:#c0392b,color:#5c0f0f

    subgraph G["0 · Governance (binding rules, not runtime)"]
        G1["CLAUDE.md §10<br/>raa-demo bounds (a)–(f), local only,<br/>values in memory only, PCR-039/040 settings rule"]:::gov
        G2["GOV-001 AUTH-068…077<br/>what each step may do"]:::gov
        G3["GOV-002 PCR-036/038/039/040<br/>accepted CLAUDE.md changes"]:::gov
    end

    subgraph UI["1 · Browser UI — React + Vite (raa-demo/ui)"]
        U0(["User at http://127.0.0.1:5173<br/>View menu · Reload · Generate layout (model) · Back to fixture"])
        U1["src/main.tsx<br/>mounts App"]:::code
        U2["src/App.tsx<br/>state: view, source (fixture|model)<br/>shows layout-source notice + error panel"]:::code
        U3["src/api/client.ts<br/>fetchRaaView → GET /api/raa/views/{view}<br/>generateRaaView → POST …/generate body {}<br/>cache no-store · source-aware shape guard"]:::code
        U4["src/render.tsx<br/>controlled renderer: spec + payload → React"]:::code
        U5["src/registry.ts + src/components/*<br/>frozen registry of 8 components"]:::code
        U6["src/types.ts<br/>UISpec, LayoutSource = fixture | model"]:::code
        C1["ui/vite.config.ts<br/>dev server host 127.0.0.1<br/>proxy /api → http://127.0.0.1:8000"]:::cfg
        C2["ui/package.json + package-lock<br/>react, vite, vitest, typescript"]:::cfg
        C3["ui/tsconfig.json<br/>strict, noUncheckedIndexedAccess"]:::cfg
        C4["ui/vitest.config.ts<br/>node env, tests/**/*.test.ts(x)"]:::cfg
        C5["ui/index.html · src/styles.css"]:::cfg
    end

    U0 --> U1 --> U2
    U2 -->|"request layout"| U3
    U3 -->|"layout + payload"| U2
    U2 -->|"ready state"| U4 --> U5
    U6 -.types.-> U2 & U3 & U4
    C1 -.configures.-> U3
    C2 -.deps/scripts.-> U1
    C3 -.type-check.-> U2
    C4 -.unit tests.-> U4
    C5 -.page shell.-> U1

    subgraph API["2 · Backend API — FastAPI + uvicorn (raa-demo/api)"]
        A0["api/main.py<br/>create_app · CORS: localhost 5173/4173,<br/>GET + POST, no credentials"]:::code
        A1["api/routes/raa_views.py<br/>GET /api/raa/views/{view}"]:::code
        A2["api/routes/uispec_generate.py<br/>POST /api/raa/views/{view}/generate<br/>body must be empty or {} · no-store · no logging"]:::code
        C6["requirements.txt<br/>jsonschema, fastapi, uvicorn, anthropic[vertex]"]:::cfg
        C7["requirements-dev.txt<br/>pytest, httpx"]:::cfg
        C8[".venv (inside raa-demo only)<br/>uvicorn on 127.0.0.1:8000"]:::cfg
    end

    U3 ==>|"HTTP via Vite proxy"| A0
    A0 --> A1 & A2
    C6 -.installed into.-> C8
    C7 -.installed into.-> C8
    C8 -.runs.-> A0

    subgraph FX["3 · Fixture layout path (GET)"]
        F1["fixtures/layouts/{view}.json<br/>approved layouts, layout_source = fixture"]:::data
        F2["domain/validator.py<br/>validate(layout, view, expected_source)<br/>size · node count · schema · view/source match ·<br/>bindings per view & component · approved labels · no literal data"]:::code
        C9["schemas/raa-uispec.schema.json<br/>component & prop contract, approved labels,<br/>26 binding keys, layout_source fixture|model"]:::cfg
    end

    A1 --> F1 --> F2
    C9 -.rules.-> F2

    subgraph VAL["4 · Deterministic values (never from the model)"]
        V1["adapter/report_adapter.py<br/>load_payload(view) → payload + diagnostics<br/>held in memory only"]:::code
        V2[("validation/task-08-4-*.md<br/>3 Task 8.4 reports, read-only")]:::data
    end

    F2 -->|"valid"| V1
    V2 -.read at request time.-> V1
    V1 -->|"{layout, payload, diagnostics}<br/>Cache-Control: no-store"| A1

    subgraph AI["5 · Model layout path (POST) — raa-demo/ai"]
        M1["ai/config.py<br/>fail-closed load_config: RAA_MODEL_PROVIDER = fake | vertex<br/>vertex needs RAA_MODEL_ID, RAA_GCP_PROJECT, RAA_GCP_REGION"]:::code
        M2["ai/gateway.py<br/>ModelGateway protocol · create_gateway · FakeGateway"]:::code
        M3["ai/anthropic_gateway.py<br/>AnthropicVertexGateway · lazy SDK import · no retries"]:::code
        M4["ai/uispec.py<br/>per-view components & props from schema, binding keys,<br/>approved labels, fixture example (no values)<br/>→ size cap → strict JSON parse"]:::code
        M5["domain/completeness.py<br/>mandatory bindings per view (placeholder, HRD-055)"]:::code
        M6["ai/errors.py<br/>9 fixed categories → HTTP 422/502/503/504"]:::code
        M7["ai/models.py<br/>ModelRequest · ModelResponse"]:::code
        C10["Process-only env vars (API process)<br/>RAA_MODEL_PROVIDER · RAA_MODEL_ID ·<br/>RAA_GCP_PROJECT · RAA_GCP_REGION<br/>values recorded only in GOV-001 AUTH-071"]:::cfg
    end

    A2 --> M1 --> M2
    C10 -.read by.-> M1
    M2 -->|"provider = vertex"| M3
    M2 -.->|"provider = fake"| M4
    A2 --> M4
    M4 -->|"prompt"| M3
    M3 -->|"raw text"| M4
    M4 -->|"parsed layout, expected_source = model"| F2
    F2 -->|"valid"| M5
    M5 -->|"complete → only then"| V1
    V1 -->|"{layout, payload, diagnostics}"| A2
    F2 -.->|"invalid"| M6
    M5 -.->|"incomplete"| M6
    M6 -.->|"422 rejected, no fallback to fixture"| A2
    M7 -.shapes.-> M3 & M4

    subgraph EXT["6 · External model service"]
        E1["Anthropic SDK → AnthropicVertex client"]:::ext
        E2["google-auth · Application Default Credentials<br/>loaded by the SDK at call time only"]:::ext
        E3["Company network + Zscaler<br/>no bypass, no TLS changes"]:::ext
        E4["Vertex AI — Claude<br/>model and region from GOV-001 AUTH-071"]:::ext
    end

    M3 --> E1 --> E2
    E1 ==>|"messages.create"| E3 ==> E4
    E4 ==>|"JSON layout text"| E3 ==> E1 --> M3

    subgraph T["7 · Offline verification (synthetic data, no network)"]
        T1["raa-demo/tests/*.py — pytest"]:::code
        T2["ui/tests/*.test.ts(x) — vitest"]:::code
        C11["tests/conftest.py<br/>clears RAA_* env · TestClient · gateway override"]:::cfg
    end

    C11 -.fixtures.-> T1
    T1 -.verifies.-> A0 & M1 & M3 & M4 & M5 & F2
    T2 -.verifies.-> U3 & U4 & U5

    G1 -.bounds.-> UI & API & AI & EXT
    G2 -.authorises.-> AI & EXT & T
    G3 -.amends.-> G1
```

### The diagram as steps

| # | Layer | Main files | Configuration that controls it |
|---|---|---|---|
| 0 | Governance (rules for people and agents) | `CLAUDE.md` §10, GOV-001, GOV-002 | AUTH entries say what may be done |
| 1 | Browser UI | `ui/src/App.tsx`, `api/client.ts`, `render.tsx`, `registry.ts`, `components/*` | `ui/vite.config.ts`, `ui/package.json`, `ui/tsconfig.json`, `ui/vitest.config.ts` |
| 2 | Backend API | `api/main.py`, `api/routes/raa_views.py`, `api/routes/uispec_generate.py` | `requirements.txt`, `requirements-dev.txt`, `.venv` |
| 3 | Fixture layout path | `fixtures/layouts/*.json`, `domain/validator.py` | `schemas/raa-uispec.schema.json` |
| 4 | Deterministic values | `adapter/report_adapter.py` | Reads three `validation/task-08-4-*.md` reports, read-only |
| 5 | Model layout path | `ai/config.py`, `ai/gateway.py`, `ai/anthropic_gateway.py`, `ai/uispec.py`, `domain/completeness.py`, `ai/errors.py` | `RAA_*` environment variables of the API process |
| 6 | External model service | Anthropic SDK, google-auth, Vertex AI | Application Default Credentials; company network and Zscaler |
| 7 | Offline verification | `raa-demo/tests/*.py`, `ui/tests/*` | `tests/conftest.py`, `ui/vitest.config.ts` |

---

## 3. Key words explained (glossary)

| Term | Plain meaning |
|---|---|
| UISpec | A small JSON document that describes a page layout: a version, a `meta` section (which view, which source) and a flat list of nodes. |
| Node | One building block on the page, e.g. a heading or a metric tile. Each node has a `component` name and `props` (its settings). |
| Component | One of the 8 approved building blocks: Heading, Text, Alert, MetricTile, FindingsTable, EvidenceList, StatusBadge, RecommendationList. |
| Prop | A setting of a component, e.g. a heading's text and level (1, 2 or 3). |
| Approved label | A heading or caption text from a fixed list in the schema. Any other text is rejected. |
| Binding | A placeholder like `{"$bind": "overview.precision"}` that says "put the value for this key here". Values are filled in later by the adapter. |
| Binding key | The name of one value slot, e.g. `overview.recall`. There are 26 keys; each belongs to one view and may only be used by certain components. |
| Fixture | A layout file written in advance and stored in `fixtures/layouts/`. Its `layout_source` is `fixture`. |
| `layout_source` | A field in the UISpec meta that says where the layout came from: `fixture` or `model`. It must match what the caller expects. |
| Payload | The actual values for the binding keys, read from the reports by the adapter. Held in memory only. |
| Validator | `domain/validator.py`: checks a layout against the schema and the RAA rules. |
| Completeness check | `domain/completeness.py`: checks that every mandatory value slot appears exactly once. |
| Gateway | The code that talks to a model provider. FakeGateway is an offline stand-in; AnthropicVertexGateway talks to Claude on Vertex AI. |
| no-store | An HTTP header telling the browser and any cache not to save the response. |
| AUTH / HRD / PCR | Governance records: an AUTH authorises an activity, an HRD records a human decision, a PCR proposes a change to a baselined file. |

---

## 4. Folder-by-folder tour

| Path | Type | Purpose |
|---|---|---|
| `raa-demo/api/main.py` | Code | Creates the FastAPI app, sets the local-only CORS policy, registers the two routes. |
| `raa-demo/api/routes/raa_views.py` | Code | `GET /api/raa/views/{view}`: serves the fixture layout plus values. |
| `raa-demo/api/routes/uispec_generate.py` | Code | `POST /api/raa/views/{view}/generate`: asks the model for a layout, checks it, then adds values. |
| `raa-demo/domain/validator.py` | Code | The rulebook: size, node count, schema, view match, source match, bindings, labels. |
| `raa-demo/domain/completeness.py` | Code | Mandatory-content check per view (placeholder catalogue, non-authoritative until HRD-055). |
| `raa-demo/adapter/report_adapter.py` | Code | Reads the three Task 8.4 reports at request time and returns the values for a view. |
| `raa-demo/ai/config.py` | Code + config | Reads `RAA_*` environment variables; fails closed if anything is missing or wrong. |
| `raa-demo/ai/gateway.py` | Code | ModelGateway interface, FakeGateway, and `create_gateway` (picks the gateway from config). |
| `raa-demo/ai/anthropic_gateway.py` | Code | Claude on Vertex AI gateway; maps provider errors to safe categories. |
| `raa-demo/ai/uispec.py` | Code | Builds the prompt from the schema and rules, enforces size limits, parses JSON strictly, runs the checks. |
| `raa-demo/ai/errors.py` | Code | The 9 fixed error categories with fixed HTTP statuses and messages. |
| `raa-demo/ai/models.py` | Code | Data shapes: ModelRequest (what the model may see) and ModelResponse (raw text + safe metadata). |
| `raa-demo/schemas/raa-uispec.schema.json` | Configuration | JSON Schema: allowed components, props, labels, binding keys and layout sources. |
| `raa-demo/fixtures/layouts/*.json` | Configuration / data | The four approved fixture layouts (layout and keys only, no values). |
| `raa-demo/requirements.txt` | Configuration | Runtime Python packages. |
| `raa-demo/requirements-dev.txt` | Configuration | Test packages. |
| `raa-demo/.venv/` | Environment | Private Python environment for the demo only (nothing installed globally). |
| `raa-demo/ui/src/App.tsx` | Code | The page shell: view menu, buttons, layout-source notice, error panel. |
| `raa-demo/ui/src/api/client.ts` | Code | Calls the API (GET or POST), checks the response shape and source. |
| `raa-demo/ui/src/render.tsx` | Code | Controlled renderer: turns a checked UISpec plus payload into React elements. |
| `raa-demo/ui/src/registry.ts` | Code | Frozen map from component name to React component; unknown names throw. |
| `raa-demo/ui/src/components/*` | Code | The 8 React components. |
| `raa-demo/ui/src/types.ts` | Code | TypeScript types for UISpec, LayoutSource and payload. |
| `raa-demo/ui/vite.config.ts` | Configuration | Dev server on 127.0.0.1; forwards `/api` to 127.0.0.1:8000. |
| `raa-demo/ui/package.json` | Configuration | UI dependencies and scripts (dev, build, test). |
| `raa-demo/ui/tsconfig.json` | Configuration | Strict TypeScript settings. |
| `raa-demo/ui/vitest.config.ts` | Configuration | UI unit-test settings. |
| `raa-demo/tests/*.py` | Tests | Offline Python tests with synthetic data only. |
| `raa-demo/ui/tests/*` | Tests | Offline UI tests. |
| `raa-demo/docs/` | Documentation | This guide (Markdown) and its Word edition. |

---

## 5. Every configuration file and what it controls

### 5.1 `schemas/raa-uispec.schema.json` — the layout contract

This is the most important configuration file. It is a JSON Schema that every layout must satisfy, whether it comes from a fixture or from the model. It defines:

- The top-level shape: version `raa-v0`, `meta` (view and layout_source), and a list of nodes.
- `layout_source`: only `fixture` or `model` are allowed.
- For each of the 8 components, exactly which props it may have, which are required, and what kind each prop is: an approved label, a binding, or one of fixed options such as Heading level 1, 2 or 3. Any extra prop is rejected (`additionalProperties: false`).
- The list of approved labels (fixed heading and caption texts).
- The 26 binding keys and which component may use which key.

### 5.2 `fixtures/layouts/{view}.json` — the approved layouts

Four files, one per view. Each is a UISpec with `layout_source: fixture`. They contain only layout information: component names, approved labels and binding keys. They never contain values. They also serve as the example layout that is shown to the model.

### 5.3 `requirements.txt` and `requirements-dev.txt` — Python packages

| File | Packages | Why |
|---|---|---|
| `requirements.txt` | jsonschema, fastapi, uvicorn, `anthropic[vertex]==2.20.0` | Validate layouts, run the API, call Claude on Vertex AI |
| `requirements-dev.txt` | pytest, httpx (plus everything in `requirements.txt`) | Run the offline tests |

All packages are installed into `raa-demo/.venv` only, never globally.

### 5.4 Environment variables of the API process — model settings

The model gateway is configured only through environment variables set for the API server process. Nothing is stored in source code. If a variable is missing or malformed, generation is refused ("fail closed").

| Variable | Meaning | If missing or wrong |
|---|---|---|
| `RAA_MODEL_PROVIDER` | `fake` (offline stand-in) or `vertex` (Claude on Vertex AI) | Unset: generation disabled (`503 generation_unavailable`). Other value: same. |
| `RAA_MODEL_ID` | The Vertex model ID (required for vertex) | `503 generation_unavailable` |
| `RAA_GCP_PROJECT` | The Google Cloud project ID or project number (required for vertex) | `503 generation_unavailable` |
| `RAA_GCP_REGION` | The Vertex region (required for vertex) | `503 generation_unavailable` |
| `RAA_MODEL_TIMEOUT_SECONDS` | Optional, 1–120, default 30 | Out of range: 503 |
| `RAA_MODEL_MAX_OUTPUT_TOKENS` | Optional, 256–8192, default 2048 | Out of range: 503 |
| `RAA_MODEL_MAX_OUTPUT_BYTES` | Optional, 1024–65536, default 16384 | Out of range: 503 |

> **Note:** The actual model, project and region values adopted for the demonstration are recorded only in GOV-001 AUTH-071 (under CLAUDE.md §10 (e), as amended by PCR-039 and PCR-040). They are never written into `raa-demo/` files.

### 5.5 Credentials — Google Application Default Credentials (ADC)

The application never reads, stores or passes a credential itself. When a live call is made, the Anthropic SDK asks Google's auth library for Application Default Credentials that are already set up on the machine. If none are available, the call fails with `provider_authentication_failed`.

### 5.6 `ui/vite.config.ts` — the UI dev server

- `host: '127.0.0.1'`: the UI is reachable from this computer only.
- `proxy '/api' → http://127.0.0.1:8000`: when the browser asks the UI server for `/api/...`, it is forwarded to the Python API. This is why the browser only ever needs one address.

### 5.7 `ui/package.json`, `ui/tsconfig.json`, `ui/vitest.config.ts`

| File | Controls |
|---|---|
| `ui/package.json` (+ `package-lock.json`) | Exact UI dependencies (React, Vite, TypeScript, Vitest) and the scripts `dev`, `build` and `test`. |
| `ui/tsconfig.json` | Strict TypeScript checking, including `noUncheckedIndexedAccess`, so missing data is caught at compile time. |
| `ui/vitest.config.ts` | Runs UI tests in a Node environment from `tests/**/*.test.ts(x)`. |

### 5.8 `api/main.py` — the CORS policy

CORS decides which web pages may call the API from a browser. Here only the local UI addresses on ports 5173 and 4173 are allowed, only GET and POST methods, and no cookies or credentials. This is a demonstration policy, not a production one.

---

## 6. How it works, step by step

### 6.1 Opening the page (fixture layout)

1. You open `http://127.0.0.1:5173` in the browser. Vite serves `index.html` and the React code; `main.tsx` mounts `App.tsx`.
2. `App.tsx` starts with view = `overview` and source = `fixture`, and calls `fetchRaaView('overview')` in `api/client.ts`.
3. `client.ts` sends `GET /api/raa/views/overview` with cache `no-store`. Vite's proxy forwards it to the API on port 8000.
4. `api/routes/raa_views.py` checks the view name is one of the four approved views. Unknown names get 404.
5. It loads `fixtures/layouts/overview.json`.
6. It runs `domain/validator.py`: `validate(layout, 'overview')` with expected source `fixture`. If the fixture were invalid, the API would return `500 layout_invalid` — this should never happen.
7. Only after the layout is valid, it calls `load_payload('overview')` in `adapter/report_adapter.py`, which reads the three Task 8.4 reports and returns the values for the overview keys. Values live in memory only.
8. The API returns `{layout, payload, diagnostics}` with the header `Cache-Control: no-store`.
9. `client.ts` checks the response shape: version `raa-v0`, the right view, `layout_source: fixture`, approved components.
10. `App.tsx` shows the note "Layout source: fixture (approved layout)." and hands the layout and payload to `render.tsx`.
11. `render.tsx` walks the nodes. For each node it looks up the component in the frozen registry, resolves each binding by looking up the key in the payload (or shows "Unavailable" if missing), and renders the React component.

### 6.2 Clicking "Generate layout (model)"

1. `App.tsx` sets source = `model` and calls `generateRaaView(view)` in `client.ts`.
2. `client.ts` sends `POST /api/raa/views/{view}/generate` with body `{}` — there is no prompt and no user input in the request.
3. `api/routes/uispec_generate.py` checks the view name (404 if unknown) and the body (`422 request_invalid` if it is anything but empty or `{}`).
4. It reads the configuration with `load_config()` in `ai/config.py`. With `RAA_MODEL_PROVIDER` unset, the answer is `503 generation_unavailable` and nothing else happens.
5. `create_gateway()` in `ai/gateway.py` picks the gateway: FakeGateway for `fake`, AnthropicVertexGateway for `vertex`. The Anthropic SDK is only loaded at this point.
6. `build_request()` in `ai/uispec.py` builds the request from approved context only: the components usable in this view with their props (read from the schema), the view's binding keys, the approved labels and the view's fixture layout as an example. It never calls the adapter and never opens a report.
7. The gateway sends the prompt to Claude on Vertex AI (one call, no retries, timeout from config). Credentials are loaded by the SDK at this moment; traffic goes through the company network and Zscaler.
8. The model answers with text. `ai/uispec.py` first checks the size against `RAA_MODEL_MAX_OUTPUT_BYTES`, before parsing.
9. It parses strictly: exactly one JSON object; no code fences, no extra text, no duplicate keys, no NaN. Nothing is repaired.
10. It runs the validator with expected source `model`. Any broken rule → `422 layout_rejected` with a list of `[rule] path` entries.
11. It runs the completeness check. A missing or repeated mandatory slot → `422 completeness_rejected`.
12. Only after both checks pass, the route calls `load_payload(view)` and returns `{layout, payload, diagnostics}` with no-store.
13. `client.ts` checks the response, this time requiring `layout_source: model`.
14. `App.tsx` shows the model notice ("Layout source: model-generated … The model did not produce, calculate or change any value …") and renders the page exactly as in 6.1. If anything was rejected, the red error panel is shown instead.

### 6.3 "Back to fixture layout" and "Reload"

"Back to fixture layout" switches source back to `fixture` and repeats 6.1 — no model call. "Reload" repeats the current request (for a model layout, that is a new model call).

---

## 7. The safety checks, explained

| Check | Where | What it prevents |
|---|---|---|
| Size limit (8 KB layout; response byte cap) | `validator.py`; `uispec.py` | Oversized or runaway output |
| Node limit (30) | `validator.py` | Pages with too many blocks |
| JSON Schema | schema + `validator.py` | Unknown components, unknown or missing props, wrong prop types |
| View match | `validator.py` | A layout for one view being shown in another |
| Source match | `validator.py` | A model layout pretending to be a fixture, or the reverse |
| No literal data | `validator.py` | The model typing a number or status instead of using a binding |
| Approved labels only | `validator.py` | Invented headings such as "All checks passed" |
| Binding key in view and allowed for component | `validator.py` | Showing data from another view or in the wrong block |
| Completeness | `completeness.py` | Leaving out or repeating mandatory content |
| Strict JSON parsing | `uispec.py` | Prose, markdown, duplicate keys, NaN — nothing is auto-fixed |
| Payload only after acceptance | `uispec_generate.py` | Any value being read before the layout is accepted |
| Frozen registry | `ui/src/registry.ts` | Rendering anything other than the 8 approved components |
| Source-aware shape guard | `ui/src/api/client.ts` | The UI accepting the wrong kind of layout |
| no-store everywhere | API routes, client | Values being cached by the browser |

---

## 8. Errors you might see

| HTTP | error | Meaning |
|---|---|---|
| 404 | `not_found` | Unknown view name |
| 422 | `request_invalid` | The POST body was not empty or `{}` |
| 422 | `invalid_json` | The model did not return a single strict JSON object |
| 422 | `layout_rejected` | The proposed layout broke a validator rule (detail lists `[rule] path`) |
| 422 | `completeness_rejected` | Mandatory content missing or repeated |
| 502 | `invalid_model_response` | Empty, truncated, oversize or non-text model response |
| 502 | `provider_authentication_failed` | The provider rejected the backend credentials |
| 503 | `provider_unavailable` | The model service could not be reached or failed |
| 503 | `provider_rate_limited` | Too many requests to the model service |
| 503 | `generation_unavailable` | Model generation is not configured (or configured wrongly) |
| 504 | `provider_timeout` | The model did not answer in time |

Error bodies never contain credentials, provider messages, prompts or model text.

---

## 9. Testing

All tests run offline with synthetic data. No test makes a network call; the Vertex gateway tests use a stubbed client and fail if any non-local connection is attempted.

| Suite | Command (inside `raa-demo`) | Covers |
|---|---|---|
| Python tests (203) | `.venv\Scripts\python.exe -B -m pytest -q tests` | Config, gateways, errors, prompt building, parsing, validator source rule, completeness, generate route, isolation, GET regression |
| TypeScript check | `cd ui; npx --no -- tsc --noEmit -p .` | Types across the UI |
| UI tests (21) | `cd ui; npx --no -- vitest run` | Registry, security, model-layout rendering and client guard |

---

## 10. Running it locally

> **Note:** Each of these activities needs its own GOV-001 AUTH (CLAUDE.md §10 (a)). The demonstration of 2026-12-13 ran under AUTH-075.

1. **API** (PowerShell, inside `raa-demo`): set `RAA_MODEL_PROVIDER`, `RAA_MODEL_ID`, `RAA_GCP_PROJECT` and `RAA_GCP_REGION` for this process only, then run:
   ```powershell
   .venv\Scripts\python.exe -B -m uvicorn api.main:app --host 127.0.0.1 --port 8000
   ```
2. **UI** (second PowerShell, inside `raa-demo\ui`):
   ```powershell
   npx --no -- vite --host 127.0.0.1 --port 5173 --strictPort
   ```
3. Open `http://127.0.0.1:5173`, pick a view, and click **Generate layout (model)**.
4. Stop both servers with `Ctrl+C` when finished.

For a fully offline run, set `RAA_MODEL_PROVIDER=fake` instead: the FakeGateway returns the fixture re-labelled as a model layout, with no network call.

---

## 11. Governance in brief

- **CLAUDE.md §10** sets the bounds: local machine only, installs only inside `raa-demo/`, values in memory only, external model calls only under an AUTH with data-handling approval through company network controls.
- **HRD-054** set the design direction (D-54-1 to D-54-8); **AUTH-068** built the offline version; **AUTH-069** added the Vertex gateway without live calls.
- **HRD-056** recorded the data-handling approval (project reviewer acting as Architect) and accepted **PCR-039**; **PCR-040** (HRD-057) allowed a project number; **AUTH-070** and **AUTH-072** applied them to CLAUDE.md.
- **AUTH-071**, **AUTH-073** and **AUTH-074** covered the live calls and the prompt improvements; **AUTH-075** the local browser demonstration; **AUTH-076** the Word guide; **AUTH-077** this Markdown guide.
- **Open items:** HRD-055 (authoritative completeness catalogue), Gate 3, and Tasks 09–15 are not authorised.

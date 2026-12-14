# raa-demo/ - RAA Generative UI demonstration

This folder is a bounded, local, engineering-time demonstration of the RAA Generative UI pattern. It is governed by GOV-001 HRD-017 and AUTH-008 of this repository.

It is not part of the guided payroll activation product, not application code for it, not the RAA defined in RAA-D1 (HRD-010), not a replacement for the RAA Skills in `raa-plugin/` or their evaluation, and not a production component. It is the only code in this otherwise documents-only repository.

## What it shows

The page displays the Task 08.10 Stage 2 validation report (`validation/task-08-10-stage-2-validation-report.md`) as four views: Overview, Findings, Governance / Traceability and Pending decisions. Each view has two layout sources:

- Fixture: a hand-written layout from `fixtures/layouts/`.
- AI-generated: a layout proposed by Claude through the Model Gateway.

In both cases the model proposes and the application decides:

1. A layout holds component names, approved labels and binding keys only. It never holds an assurance value, and the model never sees one.
2. `domain/validator.py` checks every layout against `schemas/raa-uispec.schema.json` and runtime rules. `domain/completeness.py` then checks that every mandatory binding is present.
3. `adapter/report_adapter.py` reads the one pinned report and builds the values in memory, only after the layout is accepted.
4. The React UI renders the layout through a frozen registry of eight components, as text only.

A rejected layout produces an error with its reasons. It is never repaired or shown.

## Structure

| Path | Purpose |
| :-- | :-- |
| `adapter/report_adapter.py` | Read-only mapping of the Stage 2 report to 20 binding keys (rules M-1 to M-9) |
| `domain/` | Layout validator and completeness check |
| `schemas/raa-uispec.schema.json` | The layout contract: views, keys, labels and components |
| `fixtures/layouts/` | Deterministic layouts, one per view, with no values |
| `ai/` | Model Gateway, configuration and the prompt builder |
| `api/` | FastAPI app: `GET /api/raa/views/{view}` and `POST /api/raa/views/{view}/generate` |
| `ui/` | React and TypeScript renderer (Vite) |
| `tests/`, `ui/tests/` | pytest and vitest suites, using synthetic data |

## Provenance

The folder was mirrored from `ref-raa-demo/raa-demo/` (commit d15a5c03) and adapted to this repository. The report adapter, key catalogue, schema enums, approved labels, fixtures, completeness catalogue and key-specific tests were rewritten. The gateway, validator rules, routes, components and security tests are unchanged apart from key names.

Comments that cite "ref-raa-demo GOV-001", "ref-raa-demo CLAUDE.md", or HRD, AUTH, PCR or D- identifiers without "GOV-001 HRD-017" or "AUTH-008" refer to the reference project's records in `ref-raa-demo/`. They do not refer to this repository's GOV-001.

## Conditions (HRD-017)

- (a) Installs, virtual environments, tests, servers and builds stay inside `raa-demo/`.
- (b) Local machine only. The servers bind to 127.0.0.1.
- (c) Only the pinned Stage 2 report is read. If its SHA-256, computed over LF line endings, changes, every value shows as Unavailable.
- (d) Values exist in memory for one request only. They are not logged, cached or stored, and every response is sent with `Cache-Control: no-store`.
- (e) The model receives no assurance value. Provider, model, project and region have no defaults.
- (f) The layout validator is not a repository validator.

Live model calls are not authorised by AUTH-008. They need a separate GOV-001 AUTH that records your data-handling approval and the confirmed model, project and region values.

## Running it locally (Windows PowerShell)

Backend, from `raa-demo/`:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
.venv\Scripts\python -m pytest -q -p no:cacheprovider
.venv\Scripts\python -m uvicorn api.main:app --host 127.0.0.1 --port 8000
```

UI, from `raa-demo/ui/`, in a second terminal:

```powershell
npm install
npx vitest run
npm run dev
```

Open http://127.0.0.1:5173/. The Fixture source works with no model access.

## AI-generated source (only after a separate AUTH)

Sign in with your work account (`gcloud auth application-default login`), make sure the chosen Claude model is enabled in Vertex AI Model Garden for your project, then set these in the backend terminal before starting uvicorn:

```powershell
$env:RAA_MODEL_PROVIDER = 'vertex'
$env:RAA_MODEL_ID = '<model id confirmed in the AUTH>'
$env:RAA_GCP_PROJECT = '<project confirmed in the AUTH>'
$env:RAA_GCP_REGION = '<region confirmed in the AUTH>'
```

No credential or project value is stored in this folder. `docs/learning/task-16-ai-generated-ui-and-vertex-setup.md` describes the Vertex setup and its troubleshooting.

# Task 16 — AI-Generated Landing Page via Claude Sonnet on Google Vertex AI

*A beginner-friendly guide to what changed, why, and how to set up Claude Sonnet model access so the landing page is generated live by the model.*

---

## 1. The big picture (read this first)

Before this task, the pieces from Tasks 13, 14 and 15 existed in code, but **you could not see any of them working**:

| Before Task 16 | After Task 16 |
|---|---|
| The web page always showed a hand-written (fixture) landing page. | The page has a **Source** switch: *Fixture* or *AI-generated*. |
| The AI endpoint existed but nothing in the UI called it. | Choosing *AI-generated* calls Claude live and renders its answer. |
| The only way to reach Claude was an Anthropic API key (`ANTHROPIC_API_KEY`). | Claude can also be reached through **Google Cloud Vertex AI** using your Google login — no Anthropic key. |
| The model was not told the exact property names of each component, so it guessed. | The model is given the exact contract (the JSON Schema), so its answers pass validation. |

**One sentence summary:** you can now open the landing page, pick a customer context (segment, product, region), and watch Claude Sonnet design a page for it — while the application still checks every answer before showing it.

---

## 2. How a page gets generated (the journey of one click)

```
 You pick "AI-generated" + a context in the browser
        │
        ▼
 React UI (ui/src/App.tsx)
        │  GET /api/onboarding/ui/generate?segment=…&product_interest=…&region=…
        ▼
 FastAPI backend (api/routes/uispec_generate.py)
        │
        ▼
 UISpec service (ai/uispec.py)
        │  builds the prompt: rules + the authoritative JSON Schema + your context
        ▼
 Model Gateway (ai/anthropic_gateway.py)
        │  MODEL_PROVIDER=vertex → Claude on Google Cloud Vertex AI
        ▼
 Claude Sonnet 5  ──► returns TEXT that should be JSON
        │
        ▼
 json.loads()  →  domain/validator.py   ◄── the gate: wrong components,
        │                                     wrong props, wrong context → rejected
        ▼
 Approved UISpec (JSON)  →  browser  →  controlled renderer + frozen component registry
```

### The important idea: "the model proposes, the application decides"

Claude never writes code for the page. It only returns **data** (a JSON description such as *"a Hero with this headline and a Start button"*). The application:

1. parses it with `json.loads` (never `eval`),
2. checks it against the contract with the validator,
3. renders it only with the nine pre-approved React components.

If the model returns anything that breaks the rules, you get a **red error box with the reasons** — never a broken or unsafe page. You will see this in action in section 5, step 8.

---

## 3. What changed, file by file

### 3.1 Browser side (React UI)

| File | What changed | Why |
|---|---|---|
| `ui/src/App.tsx` | Added **Source**, **Segment**, **Product interest**, **Region** dropdowns and a **Regenerate** button. The page re-fetches when any of them change. | So you can actually see the AI path and compare it with the fixture. |
| `ui/src/api/client.ts` | Added `UiSource` (`'fixture' \| 'ai'`), a frozen map from source → endpoint path, and readable error messages from the server. | The browser can call either endpoint, but **only** those two fixed paths. |
| `ui/src/styles.css` | Small layout rule for the new controls (`.page__controls`). | Cosmetic. |

Safety details worth knowing:

- A dropdown value is accepted only if it is in a fixed list (`pickOption`). An unexpected value is ignored.
- The source is looked up as an **own property** of the frozen map, so tricky values like `toString` or `__proto__` are rejected. (A test caught this bug during development.)
- Both sources go through the **same** client guards (version, root component, context echo) and the **same** renderer.

### 3.2 Server side (Python)

| File | What changed | Why |
|---|---|---|
| `ai/config.py` | New settings: `MODEL_PROVIDER`, `ANTHROPIC_VERTEX_PROJECT_ID`, `CLOUD_ML_REGION`. Raised `max_tokens` 1024 → **16000** and timeout 30 s → **120 s**. | Choose Claude API vs Vertex AI. A full page plus the model's thinking did not fit in 1024 tokens (answers would be cut off). |
| `ai/anthropic_gateway.py` | When `MODEL_PROVIDER=vertex`, builds the SDK's `AnthropicVertex` client instead of `Anthropic`. Maps Google login errors to clear messages. | Same model, same request — only *how we connect* differs. Still the only file that imports the `anthropic` SDK. |
| `ai/uispec.py` | The system prompt now includes the **full JSON Schema** (the same object the validator uses). | The model was guessing prop names (`heading` instead of `headline`) and every answer was rejected. Now it knows the exact names. |
| `requirements.txt` | `anthropic` → `anthropic[vertex]`. | Adds Google's authentication library. |
| `docs/model-gateway.md` | New section "Hosting: Claude API or Google Cloud Vertex AI". | Reference for operators. |

### 3.3 Tests added

| Suite | Before | After | New coverage |
|---|---|---|---|
| Python (`pytest`) | 307 | **317** | Vertex config, Vertex client construction, missing project ID, unknown provider, Google credential errors, schema embedded in prompt |
| React (`vitest`) | 57 | **72** | Source → path mapping, rejection of unknown/prototype keys, error-body display, dropdown narrowing |

No existing test was weakened or removed.

---

## 4. Key words explained

| Term | Plain meaning |
|---|---|
| **UISpec** | A JSON document describing a page using only approved components. The model produces it; the browser renders it. |
| **Model Gateway** | Our one class that talks to Claude. Everything else talks to the gateway, never to the SDK directly. |
| **Validator** | `domain/validator.py`. Checks a UISpec against the contract. Nothing unvalidated reaches the browser. |
| **Vertex AI** | Google Cloud's AI platform. It hosts Claude models, so we can use Claude with a Google account. |
| **Model Garden** | The Vertex AI catalogue where each Claude model must be **enabled** per project before use. |
| **ADC (Application Default Credentials)** | The Google login file that programs on your PC use automatically. Created by `gcloud auth application-default login`. |
| **Project number / ID** | Identifies the Google Cloud project. This pilot uses **468698096585**. Not a secret. |
| **Quota project** | The project that is billed and rate-limited for your API calls. |

---

## 5. Setting up Claude Sonnet access on Vertex AI (step by step)

> **Why Vertex and not an Anthropic API key?** The Claude Platform console (platform.claude.com) could not be used from our environment. Vertex AI serves the **same Claude models** with the same API shape, using your company Google account. Quality and behaviour are the same; only the connection differs.

### Step 1 — Get a Google Cloud project with Vertex AI

You need a project number or ID (ours: `468698096585`) and these permissions on it for **your work account**:

- **Vertex AI User** (`roles/aiplatform.user`) — lets you call models.
- **Service Usage Consumer** (`roles/serviceusage.serviceUsageConsumer`) — lets you set it as your quota project.

If you don't have them, ask the project owner to run:

```powershell
gcloud projects add-iam-policy-binding 468698096585 --member="user:<your-work-email>" --role="roles/aiplatform.user"
```

### Step 2 — Enable Claude Sonnet 5 in Model Garden

1. Open https://console.cloud.google.com/vertex-ai/model-garden?project=468698096585
2. Search **Claude**, open **Claude Sonnet 5**.
3. Click **Enable** and accept Anthropic's terms.

> ⚠️ If you skip this, every call fails with **404 Not Found** — even with perfect permissions.

### Step 3 — Install the Google Cloud CLI (once)

```powershell
winget install Google.CloudSDK
```

Accept the administrator prompt if Windows shows one. Then **open a new terminal** so `gcloud` is on your PATH.

### Step 4 — Sign in with your *work* account

```powershell
gcloud auth application-default login --project 468698096585
```

A browser tab opens:

1. **Choose your work account** (e.g. `…@virtusa.com`). ⚠️ Do **not** pick a personal Gmail — it has no access to the project.
2. On the permissions page, tick **"Select all"**. ⚠️ If the *Google Cloud data* box is left unticked, the login fails with *"cloud-platform scope is required but not consented"*.
3. Click **Continue** and wait for *"You are now authenticated"*.

> 💡 **Being signed in to Chrome is not enough.** The backend uses the gcloud login file, not your browser session. Always run the command above.

Check which account the backend will use:

```powershell
python -W ignore -c "import google.auth, google.auth.transport.requests as tr, httpx; c,_=google.auth.default(scopes=['https://www.googleapis.com/auth/cloud-platform']); c.refresh(tr.Request()); print(httpx.get('https://oauth2.googleapis.com/tokeninfo', params={'access_token':c.token}).json().get('email'))"
```

It should print your work email.

### Step 5 — Tell the backend to use Vertex

These are **settings, not secrets**. Set them in the terminal that will run the backend:

```powershell
$env:MODEL_PROVIDER = 'vertex'
$env:ANTHROPIC_VERTEX_PROJECT_ID = '468698096585'
$env:CLOUD_ML_REGION = 'global'
# optional — the default is already claude-sonnet-5
$env:ANTHROPIC_MODEL = 'claude-sonnet-5'
```

> 🔑 **There is no API key to paste anywhere.** Claude on Vertex does not accept a Google API key (`AIza…`). Your login from Step 4 is the credential.

---

## 6. Running the app

You need two terminals, both opened in the repo root.

**Terminal 1 — backend (FastAPI):**

```powershell
$env:MODEL_PROVIDER = 'vertex'
$env:ANTHROPIC_VERTEX_PROJECT_ID = '468698096585'
$env:CLOUD_ML_REGION = 'global'
python -m uvicorn api.main:app --port 8000
```

**Terminal 2 — UI (React + Vite):**

```powershell
cd ui
npm run dev
```

Open the URL Vite prints (usually http://localhost:5173/).

> The UI dev server forwards `/api/*` to port **8000** (see `ui/vite.config.ts`). If another program already uses port 8000, every API call returns 404 — close that program, or see Troubleshooting.

### Using the page

1. **Source → Fixture**: the hand-written page appears instantly.
2. **Source → AI-generated via Model Gateway**: wait ~10–50 seconds; Claude's page appears.
3. Change **Segment / Product interest / Region** → a new page is generated for that context.
4. **Regenerate** → a fresh variation for the same context.
5. The line under the controls shows the exact endpoint called; the chip shows the context the server echoed back.

### What a successful live run looked like

| Context | Result | Time | Headline Claude wrote |
|---|---|---|---|
| individual / savings / US | Approved | 23.3 s | "Open Your High-Yield Savings Account Today" |
| small-business / loan / EU | Approved | 51.8 s | "Fast, Flexible Loans for Your Business" |
| corporate / credit-card / APAC | Approved | 16.7 s | "Empower Your Business with a Tailored Corporate Credit Card" |
| individual / checking / US (via the browser path) | Approved | 12.6 s | "Open Your New Checking Account in Minutes" |

---

## 7. Troubleshooting — every problem we actually hit

| What you see | What it means | Fix |
|---|---|---|
| `configuration: ANTHROPIC_API_KEY is not set` | Backend is in the default Claude API mode. | Set `MODEL_PROVIDER=vertex` (Step 5) and restart the backend. |
| `ANTHROPIC_VERTEX_PROJECT_ID is not set` | Vertex mode without a project. | Set `ANTHROPIC_VERTEX_PROJECT_ID`. |
| `Google Application Default Credentials not found` | No gcloud login on this PC. | Step 4. |
| `cloud-platform scope is required but not consented` | The Google Cloud box was unticked on the consent page. | Re-run Step 4 and tick **Select all**. |
| `403 Permission 'aiplatform.endpoints.predict' denied` | The signed-in account lacks access — often **the wrong account** (e.g. a personal Gmail). | Check the account (Step 4 check command). Re-login with the work account, or ask for `roles/aiplatform.user`. |
| `Cannot add the project … as a quota project … serviceusage.services.use` | Same cause as above. | Same fix. |
| `404 Publisher model … was not found or your project does not have access` | Claude Sonnet 5 is not enabled in Model Garden (or not in that region). | Step 2. |
| `502 invalid_uispec` with a list of reasons | Claude answered, but the answer broke the contract. **The safety gate worked.** | Click Regenerate. If it keeps happening, the prompt needs work — report the reasons. |
| Every API call returns **404** in the browser | Something else is using port 8000. | Close it, or run the backend on another port and change the proxy target in `ui/vite.config.ts` locally (don't commit that change). |
| `gcloud` is not recognised | Terminal was opened before the install. | Open a new terminal. |
| Very slow generation (up to ~50 s) | Sonnet 5 thinks by default and the prompt contains the full schema. | Expected for now; see section 9. |

---

## 8. Security notes (keep these)

- **Never paste credentials into chat, tickets, docs, or the repo.** That includes API keys, service-account JSON files, and tokens.
- The gcloud login lives in `%APPDATA%\gcloud\` — outside the repo. Keep it that way.
- If you use a service-account JSON instead of a login, store it outside the repo and point `GOOGLE_APPLICATION_CREDENTIALS` at it.
- The browser never sees any credential; a test fails if `ANTHROPIC_*` appears anywhere under `ui/`.
- Use a **work account and company project** for the pilot, not a personal Google account.

---

## 9. Configuration reference

| Variable | Default | Used when | Meaning |
|---|---|---|---|
| `MODEL_PROVIDER` | `anthropic` | always | `anthropic` (Claude API) or `vertex` (Google Vertex AI). |
| `ANTHROPIC_API_KEY` | — | `anthropic` | Claude API key. Not needed for Vertex. |
| `ANTHROPIC_VERTEX_PROJECT_ID` | — | `vertex` | Google Cloud project number or ID (required). |
| `CLOUD_ML_REGION` | `global` | `vertex` | Vertex region. |
| `ANTHROPIC_MODEL` | `claude-sonnet-5` | both | Model ID (bare ID on both providers). |
| `ANTHROPIC_MAX_TOKENS` | `16000` | both | Upper bound for thinking + answer. |
| `ANTHROPIC_TIMEOUT_SECONDS` | `120` | both | Per-request timeout. |
| `GOOGLE_APPLICATION_CREDENTIALS` | — | `vertex`, optional | Path to a service-account JSON (alternative to gcloud login). |

---

## 10. Known limitations and next steps

- **Latency (12–52 s per page).** Likely causes: default thinking on Sonnet 5 and the ~3k-token schema in the prompt. Next step: measure a lower thinking-effort setting before changing it.
- **No retries or fallback.** A rejected answer shows an error; the user clicks Regenerate. That is by design for the pilot.
- **Local port 8000 conflict.** On the development machine used for this task, another process held port 8000; the UI was run with a temporary proxy override pointing at 8010. This override is not part of the repo.

---

## 11. How this was verified

| Check | Result |
|---|---|
| `python -m pytest -q` | **317 passed** |
| `cd ui; npx vitest run` | **72 passed** |
| `npx tsc --noEmit` | clean |
| `npm run build` | succeeded |
| Live Vertex generation, 3 contexts + 1 through the browser path | all **approved by the validator** |

# Spec: one LLM client for the whole app

Intent: [intent.md](intent.md). Status: approved.

## Requirements

1. The app reads its settings from environment variables, with `.env` as the
   local source.
2. `LLM_PROVIDER` picks the provider: `groq` (default) or `openai`. Any other
   value is an error.
3. Each provider has its own key, base URL and model. Only the chosen
   provider's key and model are required.
4. Settings are checked once, when the app starts. A missing key or model stops
   the app with a message that names the missing variable.
5. Keys are stored as secrets: they never appear when settings are printed,
   logged or shown in an error.
6. The rest of the app gets the LLM client and model name from one module. It
   never reads keys or builds clients itself.
7. There is a sync client and an async client, both pointed at the chosen
   provider, with a timeout (default 30 seconds, set by `LLM_TIMEOUT_SECONDS`).
8. Importing any module needs no environment variables. Settings and clients
   are built on first use and then reused.
9. A minimal API proves the startup check: `GET /health` returns
   `{"status": "ok"}` once settings are valid.

## Design

New dependencies: `openai`, `pydantic-settings`, `fastapi[standard]`.

| File | Holds |
|---|---|
| `src/ai_support_agent/config.py` | `Settings` (pydantic-settings) and `get_settings()`, cached |
| `src/ai_support_agent/llm/client.py` | `get_client()`, `get_async_client()`, `get_model()`, cached |
| `src/ai_support_agent/api/app.py` | FastAPI app; checks settings on startup; `GET /health` |
| `tests/` | Tests for settings, clients and the health endpoint |
| `docs/PROJECT_STRUCTURE.md` | Every folder so far and why |

**Settings**

| Variable | Type | Default | Required |
|---|---|---|---|
| `LLM_PROVIDER` | `groq` or `openai` | `groq` | no |
| `GROQ_API_KEY` | secret | none | if provider is groq |
| `GROQ_BASE_URL` | URL | `https://api.groq.com/openai/v1` | no |
| `GROQ_MODEL` | text | none | if provider is groq |
| `OPENAI_API_KEY` | secret | none | if provider is openai |
| `OPENAI_BASE_URL` | URL | `https://api.openai.com/v1` | no |
| `OPENAI_MODEL` | text | none | if provider is openai |
| `LLM_TIMEOUT_SECONDS` | number | `30` | no |

A validator on `Settings` checks the chosen provider's key and model, and
raises an error naming each missing variable. Unknown variables in `.env` are
ignored, so later features (voice) can add their own.

**Flow:** the app starts → reads settings → checks them → stops with a clear
error, or serves. Any feature calls `get_client()` and `get_model()`; it never
knows which provider is behind them.

**Tests** build `Settings` directly with test values and no `.env` file, so they
need no real key and make no network calls.

## Acceptance criteria

1. With `LLM_PROVIDER` unset, the provider is `groq`.
2. With `LLM_PROVIDER=openai`, the client uses the OpenAI base URL and model.
3. With `LLM_PROVIDER=gemini`, settings fail with a clear error.
4. With the chosen provider's key missing, settings fail and the message names
   the variable, for example `GROQ_API_KEY`.
5. With only the other provider's key missing, settings load fine.
6. The key's value never appears in `str()` or `repr()` of the settings, or in
   any error message.
7. The client's timeout is 30 seconds by default and follows
   `LLM_TIMEOUT_SECONDS`.
8. Importing every module works with no environment variables set.
9. `GET /health` returns 200 and `{"status": "ok"}` with valid settings.
10. All tests pass with no `.env` and no network, and ruff is clean.

## Out of scope

Triage, chat and streaming endpoints; other providers (Bedrock in T23); retry
rules beyond the SDK's defaults; speech settings for voice (added later).

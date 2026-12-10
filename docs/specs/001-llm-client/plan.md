# Plan: one LLM client for the whole app

Spec: [spec.md](spec.md). Status: tested.

## Files

| File | Change |
|---|---|
| `pyproject.toml`, `uv.lock` | Add `openai`, `pydantic-settings`, `fastapi[standard]` |
| `src/ai_support_agent/config.py` | New: `Settings`, `get_settings()` |
| `src/ai_support_agent/llm/__init__.py` | New, empty |
| `src/ai_support_agent/llm/client.py` | New: `get_client()`, `get_async_client()`, `get_model()` |
| `src/ai_support_agent/api/__init__.py` | New, empty |
| `src/ai_support_agent/api/app.py` | New: FastAPI `app`, startup check, `GET /health` |
| `tests/conftest.py` | New: clean environment and caches for every test |
| `tests/test_config.py` | New |
| `tests/test_llm_client.py` | New |
| `tests/test_api.py` | New |
| `tests/test_imports.py` | New |
| `.env.example` | Add `LLM_TIMEOUT_SECONDS=30` |
| `docs/PROJECT_STRUCTURE.md` | New: every folder so far and why |
| `Makefile` | New: `install`, `dev`, `test`, `lint`, `format`, `check`; README and `AGENTS.md` use it |

## Design details

**`config.py`**

- `Settings(BaseSettings)` with `model_config = SettingsConfigDict(env_file=".env",
  extra="ignore", hide_input_in_errors=True)`.
  `hide_input_in_errors` keeps raw input (keys included) out of `ValidationError`
  text (spec req. 5, AC 6).
- Fields, matching the spec table:
  - `llm_provider: Literal["groq", "openai"] = "groq"`
  - `groq_api_key: SecretStr | None = None`, `groq_base_url: HttpUrl = ...`,
    `groq_model: str | None = None`
  - the same three for `openai_*`
  - `llm_timeout_seconds: float = Field(30, gt=0)`
- `@model_validator(mode="after")` checks the chosen provider's key and model and
  raises one `ValueError` listing every missing variable by its env name, e.g.
  `Missing settings for LLM_PROVIDER=groq: GROQ_API_KEY, GROQ_MODEL`. Empty
  strings count as missing (the `.env.example` keys are blank).
- Read-only properties for the chosen provider: `api_key` (plain `str`, only for
  the client), `base_url`, `model`. These keep the provider switch in one place.
- `get_settings()` wrapped in `functools.cache`.

**`llm/client.py`**

- `get_client() -> OpenAI` and `get_async_client() -> AsyncOpenAI`, each
  `cache`d, built from `get_settings()` with `api_key`, `base_url` and
  `timeout=llm_timeout_seconds`. SDK default retries are left as they are.
- `get_model() -> str` returns `get_settings().model`.
- Nothing runs at import time.

**`api/app.py`**

- A `lifespan` that calls `get_settings()`. Invalid settings raise there, so
  uvicorn stops at startup with the message naming the missing variable.
- `GET /health` returns `{"status": "ok"}`.
- Run with `uv run fastapi dev src/ai_support_agent/api/app.py`.

**Test isolation (`tests/conftest.py`)**

An autouse fixture that, for every test:

1. deletes every `LLM_*`, `GROQ_*` and `OPENAI_*` variable with `monkeypatch`,
   so the developer's shell can't leak in;
2. `chdir`s to `tmp_path`, so the repo's real `.env` is never read;
3. clears the `get_settings`, `get_client` and `get_async_client` caches before
   and after.

Tests that need settings set env vars with `monkeypatch.setenv` and fake values
like `test-groq-key`. Building a client makes no network call, so no fakes are
needed yet.

## Steps

Each step ends with `uv run pytest` passing and `uv run ruff check` +
`uv run ruff format --check` clean.

1. **Dependencies.** `uv add openai pydantic-settings "fastapi[standard]"`.
   Check that `uv run pytest` still runs (no tests yet is fine).
2. **Settings.** Write `config.py`, `tests/conftest.py`, `tests/test_config.py`.
3. **Clients.** Write `llm/client.py`, `tests/test_llm_client.py`.
4. **API.** Write `api/app.py`, `tests/test_api.py`.
5. **Imports and docs.** Write `tests/test_imports.py`, update `.env.example`,
   write `docs/PROJECT_STRUCTURE.md`.
6. **Makefile.** Add the `Makefile`; point the README and `AGENTS.md` commands
   at it. Check: `make check` passes.

## Test plan

| AC | Test | File |
|---|---|---|
| 1 | No `LLM_PROVIDER` set, Groq key and model set: `llm_provider == "groq"` | `test_config.py` |
| 2 | `LLM_PROVIDER=openai` with OpenAI key and model: client `base_url` is `https://api.openai.com/v1/` and `get_model()` returns the OpenAI model | `test_llm_client.py` |
| 3 | `LLM_PROVIDER=gemini`: `ValidationError` mentioning `llm_provider` | `test_config.py` |
| 4 | Groq chosen, `GROQ_API_KEY` missing: error names `GROQ_API_KEY`; same with it set to `""`; both key and model missing names both | `test_config.py` |
| 5 | Groq chosen, no OpenAI key or model: loads fine (and the reverse) | `test_config.py` |
| 6 | Secret key value absent from `str(settings)`, `repr(settings)`, and from the error text when settings fail for another reason (e.g. model missing) | `test_config.py` |
| 7 | Default `client.timeout == 30`; `LLM_TIMEOUT_SECONDS=5` gives `5` for both sync and async clients; `0` is rejected | `test_llm_client.py` |
| — | `get_client()` returns the same object on two calls (cached) | `test_llm_client.py` |
| 8 | Subprocess with a clean env and `cwd=tmp_path` imports `ai_support_agent.config`, `.llm.client`, `.api.app`; exit code 0 | `test_imports.py` |
| 9 | Valid env, `TestClient(app)` as context manager: `GET /health` is 200 and `{"status": "ok"}` | `test_api.py` |
| — | Missing key: entering `TestClient(app)` raises, and the error names `GROQ_API_KEY` | `test_api.py` |
| 10 | Full suite runs with no `.env` (guaranteed by the `chdir`) and no network; ruff clean | all |

## Not in this plan

Anything listed out of scope in the spec. The existing `main()` hello-world in
`ai_support_agent/__init__.py` and its script entry stay as they are.

# Project structure

Every folder so far and why it exists. Update this when a folder is added.

| Path | Why |
|---|---|
| `src/ai_support_agent/` | The app package. |
| `src/ai_support_agent/config.py` | All settings, read from environment variables and `.env`. The only place that reads them. |
| `src/ai_support_agent/llm/` | The one LLM client (sync and async) and model name, for the chosen provider. Features use this, never the SDK directly. |
| `src/ai_support_agent/api/` | The FastAPI app and its endpoints. Checks settings at startup. |
| `tests/` | Tests that need no API key and no network. `conftest.py` clears LLM variables and keeps the real `.env` out. |
| `docs/` | Project docs. |
| `Makefile` | Short commands for everyday work: `make dev`, `make test`, `make check`. `make help` lists them. |
| `docs/specs/NNN-name/` | Intent, spec and plan for each feature, bug or incident, approved before code is written. |

Planned, not created yet: `services/`, `models/`, `prompts/` (see `AGENTS.md`).

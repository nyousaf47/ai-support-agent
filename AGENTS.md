# AGENTS.md

Rules for any AI agent working in this repo. Read `docs/` before changing code.

## Project

An AI support agent for online stores: triage, chat and answers from store
documents, behind a FastAPI API. The demo store and its data are made up.

## Stack

Python 3.14, uv, FastAPI, Pydantic, pydantic-settings, OpenAI Python SDK
(Groq by default, OpenAI optional), pytest, ruff.

## Commands

- Install: `uv sync`
- Test: `uv run pytest`
- Lint and format: `uv run ruff check --fix` then `uv run ruff format`

## Workflow

Every feature, bug or incident gets a folder `docs/specs/NNN-name/`:

1. `intent.md`: what is wanted, why, constraints. A human approves it.
2. `spec.md`: requirements, design, acceptance criteria. A human approves it.
3. `plan.md`: files, steps, test plan. A human approves it.
4. Build only from an approved plan. Each step ends with passing tests and a
   clean ruff check.

Never write code for work that has no approved plan.

## Layout

- `src/ai_support_agent/`: `api/`, `services/`, `llm/`, `models/`, `prompts/`
- `tests/`: tests that need no API key or network
- `docs/PROJECT_STRUCTURE.md`: every folder and why

## Conventions

- Settings come from `config.py` (pydantic-settings), never from `os.environ`
  scattered in code.
- LLM clients are created on first use, not on import, so tests need no key.
- Tests replace LLM calls with fakes; they never call a real provider.
- Type hints on every function. Small functions, plain names.

## Security

- Keys live in `.env`, which is git-ignored. Never print, log or commit a key.
- Only made-up data in this repo: no real customers, stores or orders.

# ai-support-agent

An AI support agent for online stores. It reads customer messages, sorts them
by topic and urgency, and answers questions from the store's own documents.

Status: in development. The demo store and its data are made up.

## Planned features

- Triage: sort each message by category and urgency, as structured JSON
- Chat over an API, with streamed replies
- Answers from store documents (RAG), with sources
- Actions through tools: order status, returns, refunds; handover to a human
- Voice and phone support
- Evals, guardrails, cost tracking; deployed on AWS

## How it is built

Spec-driven development with AI agents. Every feature starts as an intent,
then a spec and a plan, each approved before any code is written. They live
in `docs/specs/`. Agent rules are in `AGENTS.md`.

## Stack

Python 3.14, uv, FastAPI, Pydantic, OpenAI Python SDK (Groq by default,
OpenAI optional), pytest, ruff.

## Run locally

```bash
make install
cp .env.example .env    # then add your API key
make test
make dev                # then open http://127.0.0.1:8000/health
```

Run `make help` to see every command. Run them from the repo root, so the app
finds `.env`.

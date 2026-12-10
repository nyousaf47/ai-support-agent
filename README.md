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
uv sync
cp .env.example .env    # then add your API key
uv run pytest
```

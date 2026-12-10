import os
from collections.abc import Iterator
from pathlib import Path

import pytest

from ai_support_agent.config import get_settings
from ai_support_agent.llm.client import get_async_client, get_client

ENV_PREFIXES = ("LLM_", "GROQ_", "OPENAI_")


def clear_caches() -> None:
    get_settings.cache_clear()
    get_client.cache_clear()
    get_async_client.cache_clear()


@pytest.fixture(autouse=True)
def clean_env(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Iterator[None]:
    """No shell variables, no real `.env`, no cached settings or clients."""
    for name in list(os.environ):
        if name.startswith(ENV_PREFIXES):
            monkeypatch.delenv(name)
    monkeypatch.chdir(tmp_path)
    clear_caches()
    yield
    clear_caches()


@pytest.fixture
def groq_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GROQ_API_KEY", "test-groq-key")
    monkeypatch.setenv("GROQ_MODEL", "test-groq-model")


@pytest.fixture
def openai_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "openai")
    monkeypatch.setenv("OPENAI_API_KEY", "test-openai-key")
    monkeypatch.setenv("OPENAI_MODEL", "test-openai-model")

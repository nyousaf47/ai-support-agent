import pytest

from ai_support_agent.llm.client import get_async_client, get_client, get_model


@pytest.mark.usefixtures("groq_env")
def test_groq_client_by_default() -> None:
    assert str(get_client().base_url) == "https://api.groq.com/openai/v1/"
    assert get_model() == "test-groq-model"


@pytest.mark.usefixtures("openai_env")
def test_openai_client_uses_openai_url_and_model() -> None:
    assert str(get_client().base_url) == "https://api.openai.com/v1/"
    assert str(get_async_client().base_url) == "https://api.openai.com/v1/"
    assert get_model() == "test-openai-model"


@pytest.mark.usefixtures("groq_env")
def test_timeout_defaults_to_30_seconds() -> None:
    assert get_client().timeout == 30
    assert get_async_client().timeout == 30


@pytest.mark.usefixtures("groq_env")
def test_timeout_follows_setting(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_TIMEOUT_SECONDS", "5")

    assert get_client().timeout == 5
    assert get_async_client().timeout == 5


@pytest.mark.usefixtures("groq_env")
def test_clients_are_reused() -> None:
    assert get_client() is get_client()
    assert get_async_client() is get_async_client()

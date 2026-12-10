import pytest
from pydantic import ValidationError

from ai_support_agent.config import Settings


@pytest.mark.usefixtures("groq_env")
def test_provider_defaults_to_groq() -> None:
    settings = Settings()

    assert settings.llm_provider == "groq"
    assert settings.model == "test-groq-model"
    assert settings.base_url.rstrip("/") == "https://api.groq.com/openai/v1"


def test_unknown_provider_fails(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "gemini")

    with pytest.raises(ValidationError) as exc:
        Settings()

    assert "llm_provider" in str(exc.value)


def test_missing_chosen_key_is_named(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GROQ_MODEL", "test-groq-model")

    with pytest.raises(ValidationError) as exc:
        Settings()

    assert "GROQ_API_KEY" in str(exc.value)


def test_blank_key_counts_as_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GROQ_API_KEY", "")
    monkeypatch.setenv("GROQ_MODEL", "test-groq-model")

    with pytest.raises(ValidationError) as exc:
        Settings()

    assert "GROQ_API_KEY" in str(exc.value)


def test_all_missing_variables_are_named() -> None:
    with pytest.raises(ValidationError) as exc:
        Settings()

    assert "GROQ_API_KEY" in str(exc.value)
    assert "GROQ_MODEL" in str(exc.value)


@pytest.mark.usefixtures("groq_env")
def test_other_provider_key_not_needed_for_groq() -> None:
    settings = Settings()

    assert settings.openai_api_key is None
    assert settings.openai_model is None


@pytest.mark.usefixtures("openai_env")
def test_other_provider_key_not_needed_for_openai() -> None:
    settings = Settings()

    assert settings.llm_provider == "openai"
    assert settings.groq_api_key is None


@pytest.mark.usefixtures("groq_env")
def test_key_hidden_in_str_and_repr() -> None:
    settings = Settings()

    assert "test-groq-key" not in str(settings)
    assert "test-groq-key" not in repr(settings)


def test_key_hidden_in_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GROQ_API_KEY", "test-groq-key")

    with pytest.raises(ValidationError) as exc:
        Settings()

    assert "GROQ_MODEL" in str(exc.value)
    assert "test-groq-key" not in str(exc.value)
    assert "test-groq-key" not in repr(exc.value)


@pytest.mark.usefixtures("groq_env")
def test_zero_timeout_is_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_TIMEOUT_SECONDS", "0")

    with pytest.raises(ValidationError):
        Settings()

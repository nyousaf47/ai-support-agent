import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from ai_support_agent.api.app import app


@pytest.mark.usefixtures("groq_env")
def test_health_ok_with_valid_settings() -> None:
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_startup_fails_without_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GROQ_MODEL", "test-groq-model")

    with pytest.raises(ValidationError) as exc:
        with TestClient(app):
            pass

    assert "GROQ_API_KEY" in str(exc.value)

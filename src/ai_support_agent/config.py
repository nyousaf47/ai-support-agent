"""App settings, read from environment variables and a local `.env` file."""

from functools import cache
from typing import Literal, Self

from pydantic import Field, HttpUrl, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
        hide_input_in_errors=True,
    )

    llm_provider: Literal["groq", "openai"] = "groq"

    groq_api_key: SecretStr | None = None
    groq_base_url: HttpUrl = HttpUrl("https://api.groq.com/openai/v1")
    groq_model: str | None = None

    openai_api_key: SecretStr | None = None
    openai_base_url: HttpUrl = HttpUrl("https://api.openai.com/v1")
    openai_model: str | None = None

    llm_timeout_seconds: float = Field(default=30, gt=0)

    @model_validator(mode="after")
    def check_chosen_provider(self) -> Self:
        prefix = self.llm_provider.upper()
        key = getattr(self, f"{self.llm_provider}_api_key")
        model = getattr(self, f"{self.llm_provider}_model")
        missing = []
        if key is None or not key.get_secret_value():
            missing.append(f"{prefix}_API_KEY")
        if not model:
            missing.append(f"{prefix}_MODEL")
        if missing:
            names = ", ".join(missing)
            raise ValueError(
                f"Missing settings for LLM_PROVIDER={self.llm_provider}: {names}"
            )
        return self

    @property
    def api_key(self) -> str:
        """The chosen provider's key, as plain text. Only for building clients."""
        key: SecretStr = getattr(self, f"{self.llm_provider}_api_key")
        return key.get_secret_value()

    @property
    def base_url(self) -> str:
        return str(getattr(self, f"{self.llm_provider}_base_url"))

    @property
    def model(self) -> str:
        return getattr(self, f"{self.llm_provider}_model")


@cache
def get_settings() -> Settings:
    return Settings()

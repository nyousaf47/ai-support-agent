"""The one place that builds LLM clients. Features call these, never the SDK."""

from functools import cache

from openai import AsyncOpenAI, OpenAI

from ai_support_agent.config import get_settings


@cache
def get_client() -> OpenAI:
    settings = get_settings()
    return OpenAI(
        api_key=settings.api_key,
        base_url=settings.base_url,
        timeout=settings.llm_timeout_seconds,
    )


@cache
def get_async_client() -> AsyncOpenAI:
    settings = get_settings()
    return AsyncOpenAI(
        api_key=settings.api_key,
        base_url=settings.base_url,
        timeout=settings.llm_timeout_seconds,
    )


def get_model() -> str:
    return get_settings().model

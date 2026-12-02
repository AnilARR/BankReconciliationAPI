
"""OpenAI client service for the banking reconciliation assistant."""

from functools import lru_cache

from openai import AsyncOpenAI

from app.config import get_settings


@lru_cache
def get_openai_client() -> AsyncOpenAI:
    """Create and cache the OpenAI client."""
    settings = get_settings()

    if not settings.openai_enabled:
        raise RuntimeError("The AI assistant is disabled.")

    if not settings.openai_api_key:
        raise RuntimeError("OpenAI API key is not configured.")

    return AsyncOpenAI(api_key=settings.openai_api_key)


async def generate_response(
    question: str,
    system_prompt: str = (
        "You are a banking reconciliation assistant. "
        "Answer clearly and accurately. "
        "Do not invent transaction or reconciliation data. "
        "If information is unavailable, say so."
    ),
) -> str:
    """Generate an answer using the configured OpenAI model."""
    settings = get_settings()

    client = get_openai_client()

    response = await client.responses.create(
        model=settings.openai_model,
        instructions=system_prompt,
        input=question,
        max_output_tokens=500,
    )

    answer = response.output_text

    if not answer:
        raise RuntimeError("OpenAI returned an empty response.")

    return answer.strip()


"""LangChain integration for the banking AI assistant."""

from functools import lru_cache

from langchain_openai import ChatOpenAI

from app.config import get_settings


@lru_cache
def get_chat_model() -> ChatOpenAI:
    """Create and cache the configured LangChain chat model."""

    settings = get_settings()

    if not settings.openai_enabled:
        raise RuntimeError("The AI assistant is disabled.")

    if not settings.openai_api_key:
        raise RuntimeError("OpenAI API key is not configured.")

    return ChatOpenAI(
        model=settings.openai_model,
        api_key=settings.openai_api_key,
        temperature=0,
        max_tokens=1000,
    )


async def generate_chat_response(
    system_prompt: str,
    user_message: str,
) -> str:
    """Generate a response using LangChain and GPT-4.1 mini."""

    model = get_chat_model()

    response = await model.ainvoke([
        ("system", system_prompt),
        ("human", user_message),
    ])

    return str(response.content)

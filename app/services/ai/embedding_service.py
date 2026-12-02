
"""Generate document embeddings using OpenAI."""

from app.config import get_settings
from app.services.ai.llm_service import get_openai_client


async def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """Generate embeddings for a list of text chunks."""

    if not texts:
        return []

    settings = get_settings()
    client = get_openai_client()

    response = await client.embeddings.create(
        model=settings.openai_embedding_model,
        input=texts,
    )

    embeddings = [
        item.embedding
        for item in sorted(response.data, key=lambda item: item.index)
    ]

    if any(len(embedding) != 1536 for embedding in embeddings):
        raise RuntimeError("Unexpected embedding dimensions.")

    return embeddings

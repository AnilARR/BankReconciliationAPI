
"""Semantic search over application knowledge using pgvector."""

from sqlalchemy import Integer, bindparam, text
from sqlalchemy.orm import Session
from pgvector.sqlalchemy import Vector

from app.services.ai.embedding_service import generate_embeddings


SEARCH_KNOWLEDGE = text("""
    SELECT
        source_file,
        chunk_index,
        content,
        embedding <=> :query_embedding AS distance
    FROM knowledge_chunks
    ORDER BY embedding <=> :query_embedding
    LIMIT :result_limit
""").bindparams(
    bindparam("query_embedding", type_=Vector(1536)),
    bindparam("result_limit", type_=Integer),
)


async def search_knowledge(
    db: Session,
    query: str,
    limit: int = 5,
) -> list[dict]:
    """Find the most relevant knowledge chunks using cosine distance."""

    query = query.strip()

    if not query:
        return []

    if limit < 1 or limit > 20:
        raise ValueError("Search limit must be between 1 and 20.")

    embeddings = await generate_embeddings([query])
    query_embedding = embeddings[0]

    result = db.execute(
        SEARCH_KNOWLEDGE,
        {
            "query_embedding": query_embedding,
            "result_limit": limit,
        },
    )

    matches = []

    for row in result.mappings():
        matches.append({
            "source_file": row["source_file"],
            "chunk_index": row["chunk_index"],
            "content": row["content"],
            "distance": float(row["distance"]),
            "similarity": round(1 - float(row["distance"]), 4),
        })

    return matches

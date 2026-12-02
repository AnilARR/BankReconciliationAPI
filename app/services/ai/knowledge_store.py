
"""Store application knowledge chunks and embeddings in PostgreSQL."""

from sqlalchemy import bindparam, text
from sqlalchemy.orm import Session

from pgvector.sqlalchemy import Vector

from app.services.ai.document_loader import prepare_knowledge_chunks
from app.services.ai.embedding_service import generate_embeddings


async def index_knowledge_documents(db: Session) -> dict:
    """Generate embeddings and store all knowledge document chunks."""

    chunks = prepare_knowledge_chunks()

    if not chunks:
        return {
            "documents_processed": 0,
            "chunks_processed": 0,
        }

    batch_size = 50
    stored_chunks = 0
    processed_documents = set()

    for start in range(0, len(chunks), batch_size):
        batch = chunks[start:start + batch_size]

        texts = [item["content"] for item in batch]
        embeddings = await generate_embeddings(texts)

        for item, embedding in zip(batch, embeddings):
            db.execute(
                text("""
                    INSERT INTO knowledge_chunks
                    (source_file, chunk_index, content, embedding, metadata)
                    VALUES (
                        :source_file,
                        :chunk_index,
                        :content,
                        :embedding,
                        CAST(:metadata AS JSONB)
                    )
                    ON CONFLICT (source_file, chunk_index)
                    DO UPDATE SET
                        content = EXCLUDED.content,
                        embedding = EXCLUDED.embedding,
                        metadata = EXCLUDED.metadata,
                        created_at = NOW()
                """).bindparams(
                     bindparam("embedding", type_=Vector(1536))
                ),
                {
                    "source_file": item["source_file"],
                    "chunk_index": item["chunk_index"],
                    "content": item["content"],
                    "embedding": embedding,
                    "metadata": "{}",
                },
            )

            processed_documents.add(item["source_file"])
            stored_chunks += 1

        db.commit()

    return {
        "documents_processed": len(processed_documents),
        "chunks_processed": stored_chunks,
    }

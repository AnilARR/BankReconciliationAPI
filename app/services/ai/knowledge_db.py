
"""Separate PostgreSQL connection for AI knowledge and embeddings."""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import get_settings


settings = get_settings()

knowledge_engine = create_engine(
    settings.ai_database_url,
    pool_pre_ping=True,
)

KnowledgeSessionLocal = sessionmaker(
    bind=knowledge_engine,
    autoflush=False,
    expire_on_commit=False,
)


def get_knowledge_db():
    """Provide a separate database session for AI knowledge retrieval."""
    db = KnowledgeSessionLocal()
    try:
        yield db
    finally:
        db.close()

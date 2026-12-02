
import hashlib
import json
import uuid
from datetime import datetime, timedelta, timezone

from sqlalchemy import text
from sqlalchemy.orm import Session


def normalize_question(question: str) -> str:
    return " ".join(question.strip().lower().split())


def get_question_hash(question: str) -> str:
    normalized = normalize_question(question)
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def create_conversation(
    db: Session,
    user_id: int,
    title: str | None = None,
) -> str:
    conversation_id = str(uuid.uuid4())

    db.execute(
        text("""
            INSERT INTO ai_conversations (id, user_id, title)
            VALUES (:id, :user_id, :title)
        """),
        {
            "id": conversation_id,
            "user_id": user_id,
            "title": title,
        },
    )
    db.commit()

    return conversation_id


def save_message(
    db: Session,
    conversation_id: str,
    role: str,
    content: str,
) -> None:
    if role not in {"user", "assistant"}:
        raise ValueError("Invalid message role")

    db.execute(
        text("""
            INSERT INTO ai_messages (conversation_id, role, content)
            VALUES (:conversation_id, :role, :content)
        """),
        {
            "conversation_id": conversation_id,
            "role": role,
            "content": content,
        },
    )

    db.execute(
        text("""
            UPDATE ai_conversations
            SET updated_at = NOW()
            WHERE id = :conversation_id
        """),
        {"conversation_id": conversation_id},
    )

    db.commit()


def get_recent_messages(
    db: Session,
    conversation_id: str,
    user_id: int,
    limit: int = 10,
) -> list[dict]:
    result = db.execute(
        text("""
            SELECT m.role, m.content, m.created_at
            FROM ai_messages AS m
            INNER JOIN ai_conversations AS c
                ON c.id = m.conversation_id
            WHERE c.id = :conversation_id
              AND c.user_id = :user_id
            ORDER BY m.created_at DESC, m.id DESC
            LIMIT :limit
        """),
        {
            "conversation_id": conversation_id,
            "user_id": user_id,
            "limit": limit,
        },
    )

    messages = [
        {
            "role": row.role,
            "content": row.content,
            "created_at": row.created_at,
        }
        for row in result
    ]

    return list(reversed(messages))


def get_cached_answer(
    db: Session,
    question: str,
) -> dict | None:
    question_hash = get_question_hash(question)

    result = db.execute(
        text("""
            SELECT answer, sources, route
            FROM ai_answer_cache
            WHERE question_hash = :question_hash
              AND expires_at > NOW()
        """),
        {"question_hash": question_hash},
    ).mappings().first()

    if result is None:
        return None

    sources = result["sources"]
    if isinstance(sources, str):
        sources = json.loads(sources)

    return {
        "answer": result["answer"],
        "sources": sources,
        "route": result["route"],
        "cached": True,
    }


def save_cached_answer(
    db: Session,
    question: str,
    answer: str,
    sources: list,
    route: str,
    ttl_hours: int = 24,
) -> None:
    question_hash = get_question_hash(question)
    expires_at = datetime.now(timezone.utc) + timedelta(hours=ttl_hours)

    db.execute(
        text("""
            INSERT INTO ai_answer_cache (
                question_hash,
                question,
                route,
                answer,
                sources,
                expires_at
            )
            VALUES (
                :question_hash,
                :question,
                :route,
                :answer,
                CAST(:sources AS JSONB),
                :expires_at
            )
            ON CONFLICT (question_hash)
            DO UPDATE SET
                question = EXCLUDED.question,
                route = EXCLUDED.route,
                answer = EXCLUDED.answer,
                sources = EXCLUDED.sources,
                created_at = NOW(),
                expires_at = EXCLUDED.expires_at
        """),
        {
            "question_hash": question_hash,
            "question": question.strip(),
            "route": route,
            "answer": answer,
            "sources": json.dumps(sources),
            "expires_at": expires_at,
        },
    )

    db.commit()


def conversation_belongs_to_user(
    db: Session,
    conversation_id: str,
    user_id: int,
) -> bool:
    """Check whether a conversation belongs to the authenticated user."""

    result = db.execute(
        text("""
            SELECT 1
            FROM ai_conversations
            WHERE id = CAST(:conversation_id AS UUID)
              AND user_id = :user_id
        """),
        {
            "conversation_id": conversation_id,
            "user_id": user_id,
        },
    ).first()

    return result is not None

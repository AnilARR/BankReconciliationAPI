
"""AI assistant API endpoints."""

import logging
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session


from app.database import get_ai_readonly_db
from app.security import CurrentUser
from app.services.ai.knowledge_db import get_knowledge_db
from app.services.ai.history_service import (
    create_conversation,
    conversation_belongs_to_user,
    get_recent_messages,
    save_message,
)
from app.services.ai.langgraph_agent import ask_banking_assistant

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/ai", tags=["AI Assistant"])

AIReadOnlyDbSession = Annotated[Session, Depends(get_ai_readonly_db)]
KnowledgeSession = Annotated[Session, Depends(get_knowledge_db)]


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    conversation_id: UUID | None = None


class ChatResponse(BaseModel):
    conversation_id: UUID
    answer: str
    sources: list[str]
    route: str
    cached: bool


@router.post("/chat", response_model=ChatResponse)
async def chat(
    payload: ChatRequest,
    user: CurrentUser,
    db: AIReadOnlyDbSession,
    knowledge_db: KnowledgeSession,
) -> ChatResponse:
    """Authenticated banking AI assistant."""

    question = payload.question.strip()

    if not question:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Question cannot be empty.",
        )

    # 1. Create a new conversation or validate ownership.
    if payload.conversation_id is None:
        conversation_id = create_conversation(
            knowledge_db,
            user_id=user.id,
            title=question[:100],
        )
    else:
        conversation_id = str(payload.conversation_id)

        if not conversation_belongs_to_user(
            knowledge_db,
            conversation_id,
            user.id,
        ):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found.",
            )

    # 2. Retrieve recent messages before saving the new question.
    history = get_recent_messages(
        knowledge_db,
        conversation_id,
        user.id,
        limit=10,
    )

    # 3. Save the user's question.
    save_message(
        knowledge_db,
        conversation_id,
        "user",
        question,
    )

    try:
        # 4. Run LangGraph, including the knowledge cache check.
        result = await ask_banking_assistant(
            question=question,
            db=db,
            knowledge_db=knowledge_db,
            conversation_history=history,
        )

        # 5. Save the assistant's answer.
        save_message(
            knowledge_db,
            conversation_id,
            "assistant",
            result["answer"],
        )

    except Exception:
        logger.exception(
            "AI assistant failed for user_id=%s",
            user.id,
        )
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="The AI assistant is temporarily unavailable.",
        ) from None

    return ChatResponse(
        conversation_id=UUID(conversation_id),
        answer=result["answer"],
        sources=result.get("sources", []),
        route=result["route"],
        cached=result.get("cached", False),
    )

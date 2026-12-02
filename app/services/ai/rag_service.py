
"""RAG service combining knowledge retrieval and OpenAI responses."""

from sqlalchemy.orm import Session

from app.services.ai.llm_service import generate_response
from app.services.ai.retrieval_service import search_knowledge


RAG_SYSTEM_PROMPT = """
You are the AI assistant for ReconDesk, a banking transaction
reconciliation application.

Answer questions using the supplied application documentation.

Rules:
1. Use the retrieved documentation as your primary knowledge source.
2. Do not invent application features, workflows, or business rules.
3. If the documentation does not contain the answer, clearly say so.
4. Explain technical concepts in simple language.
5. For troubleshooting, provide clear and practical guidance.
6. Never invent transaction or reconciliation data.
7. Do not expose passwords, API keys, tokens, or sensitive information.
8. Include the source document names used for your answer.
9. Use conversation history only to understand the user's context.
10. Retrieved documentation remains the source of truth.
"""


async def answer_question(
    db: Session,
    question: str,
    conversation_history: list[dict] | None = None,
) -> dict:
    """Retrieve relevant knowledge and generate a grounded answer."""

    question = question.strip()

    if not question:
        raise ValueError("Question cannot be empty.")

    results = await search_knowledge(
        db=db,
        query=question,
        limit=5,
    )

    if not results:
        return {
            "answer": "I could not find relevant application documentation.",
            "sources": [],
        }

    context_parts = []

    for index, result in enumerate(results, start=1):
        context_parts.append(
            f"""
Source {index}: {result['source_file']}

{result['content']}
"""
        )

    context = "\n".join(context_parts)

    history_context = ""

    if conversation_history:
        recent_history = conversation_history[-6:]

        history_parts = []

        for message in recent_history:
            role = message.get("role", "unknown")
            content = message.get("content", "")

            if role in {"user", "assistant"} and content:
                history_parts.append(
                    f"{role.upper()}: {content}"
                )

        history_context = "\n".join(history_parts)

    system_prompt = f"""
{RAG_SYSTEM_PROMPT}

Recent conversation history:

{history_context if history_context else "No previous conversation."}

Retrieved application documentation:

{context}
"""

    answer = await generate_response(
        question=question,
        system_prompt=system_prompt,
    )

    sources = list(dict.fromkeys(
        result["source_file"] for result in results
    ))

    return {
        "answer": answer,
        "sources": sources,
    }

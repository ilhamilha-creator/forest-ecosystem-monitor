"""
Chatbot Endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.chatbot.chatbot_service import chatbot_service
from app.core.database import get_db
from app.models.user import User
from app.schemas.chatbot import ChatHistory, ChatMessage, ChatRequest, ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Chat with the AI assistant (persisted, grounded on live data)"""
    try:
        result = await chatbot_service.chat(
            db=db,
            message=request.message,
            conversation_id=request.conversation_id,
            language=request.language,
            user_id=current_user.id,
        )
    except PermissionError:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Conversation does not belong to this user",
        )
    await db.commit()
    return ChatResponse(**result)


@router.get("/history/{conversation_id}", response_model=ChatHistory)
async def get_chat_history(
    conversation_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get chat history for a conversation (owner only)"""
    try:
        messages = await chatbot_service.get_history(db, conversation_id, current_user.id)
    except PermissionError:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Conversation does not belong to this user",
        )
    return ChatHistory(
        conversation_id=conversation_id,
        messages=[ChatMessage(**{k: m[k] for k in ("role", "content")}) for m in messages],
        created_at="",
    )

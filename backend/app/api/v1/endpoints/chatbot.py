"""
Chatbot Endpoints
"""

from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.chatbot.chatbot_service import chatbot_service
from app.models.user import User
from app.schemas.chatbot import ChatHistory, ChatRequest, ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    current_user: User = Depends(get_current_user),
):
    """Chat with the AI assistant"""
    conversation_id = request.conversation_id or f"user-{current_user.id}-{request.language}"
    result = await chatbot_service.chat(
        message=request.message,
        conversation_id=conversation_id,
        language=request.language,
    )
    return ChatResponse(**result)


@router.get("/history/{conversation_id}", response_model=ChatHistory)
async def get_chat_history(
    conversation_id: str,
    current_user: User = Depends(get_current_user),
):
    """Get chat history for a conversation"""
    messages = chatbot_service.get_history(conversation_id)
    return ChatHistory(
        conversation_id=conversation_id,
        messages=messages,
        created_at="",
    )

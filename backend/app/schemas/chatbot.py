"""
Chatbot Schemas
"""

from pydantic import BaseModel, Field
from typing import Optional, List


class ChatMessage(BaseModel):
    """Chat message schema"""
    role: str = Field(..., pattern="^(user|assistant|system)$")
    content: str


class ChatRequest(BaseModel):
    """Chat request schema"""
    message: str = Field(..., min_length=1)
    conversation_id: Optional[str] = None
    language: str = Field(default="fr", pattern="^(fr|en|es)$")


class ChatResponse(BaseModel):
    """Chat response schema"""
    message: str
    conversation_id: str
    sources: Optional[List[str]] = None
    confidence: Optional[float] = None


class ChatHistory(BaseModel):
    """Chat history schema"""
    conversation_id: str
    messages: List[ChatMessage]
    created_at: str

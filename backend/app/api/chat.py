from fastapi import APIRouter, Depends, HTTPException, Header
from pydantic import BaseModel
from typing import Optional, List, Any, Dict
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.llm import stream_chat_response
import json

router = APIRouter(prefix="/api/chat", tags=["chat"])


class ChatMessage(BaseModel):
    id: str
    role: str
    content: str
    parts: Optional[List[Any]] = None


class ChatRequest(BaseModel):
    id: str
    message: Optional[ChatMessage] = None
    messages: Optional[List[ChatMessage]] = None
    selectedChatModel: str = "claude-sonnet-4-20250514"
    selectedVisibilityType: str = "private"


class ChatResponse(BaseModel):
    id: str
    message: str
    done: bool


@router.post("")
async def chat_endpoint(
    request: ChatRequest,
    x_user_id: Optional[str] = Header(None),
    x_user_email: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    """
    Proxy endpoint for chat requests.
    Forwards to LLM service and returns streaming response.
    """
    if not x_user_id:
        raise HTTPException(status_code=401, detail="User ID required")

    try:
        # Convert messages to the format expected by LLM service
        messages = []
        if request.message:
            messages.append({
                "role": request.message.role,
                "content": request.message.content
            })
        if request.messages:
            for msg in request.messages:
                messages.append({
                    "role": msg.role,
                    "content": msg.content
                })

        # Stream the response
        response_stream = stream_chat_response(
            messages=messages,
            model=request.selectedChatModel,
            user_id=x_user_id
        )

        return {"streaming_response": response_stream}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{conversation_id}")
async def delete_conversation(
    conversation_id: str,
    x_user_id: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    """Delete a conversation."""
    if not x_user_id:
        raise HTTPException(status_code=401, detail="User ID required")

    from app.models.conversation import Conversation
    from sqlalchemy import delete

    result = db.execute(
        delete(Conversation).where(
            Conversation.id == conversation_id,
            Conversation.user_id == x_user_id
        )
    )

    db.commit()

    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Conversation not found")

    return {"status": "deleted"}

"""
Chat API Endpoints
Handles conversational interactions with the shopping assistant
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List

from app.services.chat_service import ChatService
from app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()

# Initialize service
chat_service = ChatService()


class ChatRequest(BaseModel):
    """Chat message request"""
    session_id: Optional[str] = Field(None, description="Session ID (auto-generated if not provided)")
    message: str = Field(..., min_length=1, description="User message")


class ChatResponse(BaseModel):
    """Chat response with components"""
    session_id: str
    response: str
    action: str
    components: Dict[str, Any]
    cart_summary: Dict[str, Any]


class SessionResponse(BaseModel):
    """Session information response"""
    session_id: str
    messages: List[Dict[str, Any]]
    current_state: str


@router.post("/message", response_model=ChatResponse)
async def send_message(request: ChatRequest):
    """
    Send a message to the shopping assistant
    
    The assistant will:
    - Understand your shopping intent
    - Show products when you want to browse
    - Help you add items to cart
    - Guide you through checkout
    
    Returns response with text and UI components to render
    """
    try:
        session_id = request.session_id
        
        # Get or create session
        if not session_id:
            session = chat_service.get_or_create_session()
            session_id = session.session_id
        
        # Process message
        result = await chat_service.process_message(session_id, request.message)
        
        return ChatResponse(**result)
        
    except Exception as e:
        logger.error(f"Chat error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/session/{session_id}", response_model=SessionResponse)
async def get_session(session_id: str):
    """
    Get chat session history
    """
    session = chat_service.get_session(session_id)
    
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    return SessionResponse(
        session_id=session.session_id,
        messages=chat_service.get_conversation_history(session_id),
        current_state=session.current_state
    )


@router.post("/session/new")
async def create_session():
    """
    Create a new chat session
    
    Returns session ID and initial greeting
    """
    session = chat_service.get_or_create_session()
    
    return {
        "session_id": session.session_id,
        "messages": chat_service.get_conversation_history(session.session_id)
    }


@router.delete("/session/{session_id}")
async def reset_session(session_id: str):
    """
    Reset a chat session (clears history and cart)
    """
    session = chat_service.get_session(session_id)
    
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    chat_service._reset_session(session_id)
    
    return {
        "message": "Session reset successfully",
        "session_id": session_id
    }

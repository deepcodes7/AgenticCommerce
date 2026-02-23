"""Chat data models"""

from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
import uuid


class ChatRole(str, Enum):
    """Chat message roles"""
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class ChatAction(str, Enum):
    """Actions the assistant can take"""
    SHOW_PRODUCTS = "show_products"
    ADD_TO_CART = "add_to_cart"
    REMOVE_FROM_CART = "remove_from_cart"
    SHOW_CART = "show_cart"
    SHOW_CHECKOUT_OPTIONS = "show_checkout_options"
    COLLECT_SHIPPING_INFO = "collect_shipping_info"
    SHOW_ORDER_REVIEW = "show_order_review"
    PLACE_ORDER = "place_order"
    SHOW_ORDER_CONFIRMATION = "show_order_confirmation"
    CONTINUE_CHAT = "continue_chat"
    RESET = "reset"


class ChatMessage(BaseModel):
    """Individual chat message"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    role: ChatRole = Field(..., description="Message sender role")
    content: str = Field(..., description="Message content")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    action: Optional[ChatAction] = Field(None, description="Associated action")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional data")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "msg-123",
                "role": "assistant",
                "content": "Welcome to Cookie Corner! What can I help you find today?",
                "action": None,
                "metadata": {}
            }
        }


class ChatSession(BaseModel):
    """Chat session with conversation history"""
    session_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    messages: List[ChatMessage] = Field(default_factory=list)
    current_state: str = Field(default="greeting", description="Current conversation state")
    cart_id: Optional[str] = Field(None, description="Associated cart ID")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    def add_message(self, message: ChatMessage) -> None:
        """Add a message to the conversation"""
        self.messages.append(message)
        self.updated_at = datetime.utcnow()
    
    def get_conversation_history(self, limit: int = 10) -> List[Dict[str, str]]:
        """Get recent conversation history for LLM context"""
        recent = self.messages[-limit:] if len(self.messages) > limit else self.messages
        return [
            {"role": msg.role.value, "content": msg.content}
            for msg in recent
        ]
    
    def clear_history(self) -> None:
        """Clear conversation history"""
        self.messages = []
        self.current_state = "greeting"
        self.updated_at = datetime.utcnow()

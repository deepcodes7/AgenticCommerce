"""
Base Agent - Abstract base class for all agents
Following the OD Agentic Platform architecture
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from datetime import datetime
from enum import Enum

from app.core.logging import get_logger

logger = get_logger(__name__)


class AgentStatus(str, Enum):
    """Agent status enumeration"""
    AVAILABLE = "available"
    BUSY = "busy"
    ERROR = "error"


class BaseAgent(ABC):
    """
    Abstract base class for all agents with built-in:
    - Conversation history management
    - Status tracking (available/busy/error)
    - Input validation framework
    - Capability declaration
    """
    
    def __init__(
        self,
        name: str,
        capabilities: List[str],
        model: str = "gpt-4o-mini"
    ):
        self.name = name
        self.capabilities = capabilities
        self.model = model
        self.status = AgentStatus.AVAILABLE
        self.conversation_history: List[Dict[str, str]] = []
        self.created_at = datetime.utcnow()
        self.last_activity = datetime.utcnow()
        self.tasks_completed = 0
        self.total_tokens_used = 0
        
    @abstractmethod
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process input and return response
        Must be implemented by subclasses
        """
        pass
    
    @abstractmethod
    def validate_input(self, input_data: Dict[str, Any]) -> bool:
        """
        Validate input data
        Must be implemented by subclasses
        """
        pass
    
    def update_status(self, status: AgentStatus) -> None:
        """Update agent status"""
        self.status = status
        self.last_activity = datetime.utcnow()
        logger.info(f"Agent {self.name} status changed to {status.value}")
    
    def add_to_history(self, role: str, content: str) -> None:
        """Add message to conversation history"""
        self.conversation_history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.utcnow().isoformat()
        })
    
    def get_recent_history(self, limit: int = 10) -> List[Dict[str, str]]:
        """Get recent conversation history"""
        return self.conversation_history[-limit:]
    
    def clear_history(self) -> None:
        """Clear conversation history"""
        self.conversation_history = []
        logger.info(f"Agent {self.name} history cleared")
    
    def get_agent_info(self) -> Dict[str, Any]:
        """Get agent information"""
        return {
            "name": self.name,
            "capabilities": self.capabilities,
            "model": self.model,
            "status": self.status.value,
            "tasks_completed": self.tasks_completed,
            "total_tokens_used": self.total_tokens_used,
            "created_at": self.created_at.isoformat(),
            "last_activity": self.last_activity.isoformat()
        }
    
    def increment_tasks(self) -> None:
        """Increment completed tasks counter"""
        self.tasks_completed += 1
        
    def add_tokens(self, tokens: int) -> None:
        """Add to token usage counter"""
        self.total_tokens_used += tokens

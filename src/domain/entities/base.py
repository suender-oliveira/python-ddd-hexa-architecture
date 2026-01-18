from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any, Dict, Optional
import uuid


class BaseEntity(ABC):
    """Base class for all domain entities."""
    
    def __init__(self, id: Optional[str] = None):
        self.id = id or str(uuid.uuid4())
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """Convert entity to dictionary."""
        pass
    
    @abstractmethod
    def validate(self) -> None:
        """Validate entity state."""
        pass
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, BaseEntity):
            return False
        return self.id == other.id
    
    def __hash__(self) -> int:
        return hash(self.id)
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(id={self.id})"
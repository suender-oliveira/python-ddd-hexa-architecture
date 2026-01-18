from dataclasses import dataclass
from typing import Any, Dict, Optional
from datetime import datetime


@dataclass
class BaseDTO:
    """Base class for all DTOs."""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert DTO to dictionary."""
        result = {}
        for key, value in self.__dict__.items():
            if value is not None:
                if isinstance(value, datetime):
                    result[key] = value.isoformat()
                else:
                    result[key] = value
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'BaseDTO':
        """Create DTO from dictionary."""
        return cls(**data)
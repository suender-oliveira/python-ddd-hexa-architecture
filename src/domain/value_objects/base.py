from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseValueObject(ABC):
    """Base class for all value objects."""
    
    @abstractmethod
    def validate(self) -> None:
        """Validate value object."""
        pass
    
    @abstractmethod
    def __str__(self) -> str:
        """String representation of value object."""
        pass
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, self.__class__):
            return False
        return self.__dict__ == other.__dict__
    
    def __hash__(self) -> int:
        return hash(tuple(sorted(self.__dict__.items())))
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert value object to dictionary."""
        return self.__dict__.copy()
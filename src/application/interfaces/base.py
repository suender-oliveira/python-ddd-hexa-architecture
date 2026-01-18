from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional


class BaseUseCase(ABC):
    """Base interface for all use cases."""
    
    @abstractmethod
    def execute(self, *args: Any, **kwargs: Any) -> Any:
        """Execute the use case."""
        pass
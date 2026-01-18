from abc import abstractmethod
from typing import List, Optional
from .base import BaseRepository
from ..entities.user import User
from ..value_objects.email import Email


class UserRepository(BaseRepository[User]):
    """User repository interface."""
    
    @abstractmethod
    def find_by_username(self, username: str) -> Optional[User]:
        """Find user by username."""
        pass
    
    @abstractmethod
    def find_by_email(self, email: Email) -> Optional[User]:
        """Find user by email."""
        pass
    
    @abstractmethod
    def find_by_role(self, role: str) -> List[User]:
        """Find users by role."""
        pass
    
    @abstractmethod
    def find_active_users(self) -> List[User]:
        """Find all active users."""
        pass
    
    @abstractmethod
    def count_users(self) -> int:
        """Count total users."""
        pass
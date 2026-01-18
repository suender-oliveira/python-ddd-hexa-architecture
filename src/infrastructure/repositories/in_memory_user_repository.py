from typing import List, Optional, Dict
from datetime import datetime
from ...domain.entities.user import User
from ...domain.repositories.user_repository import UserRepository
from ...domain.value_objects.email import Email
from ...domain.value_objects.user_role import UserRole


class InMemoryUserRepository(UserRepository):
    """In-memory implementation of user repository."""
    
    def __init__(self):
        self._users: Dict[str, User] = {}
        self._username_index: Dict[str, str] = {}
        self._email_index: Dict[str, str] = {}
    
    def find_by_id(self, id: str) -> Optional[User]:
        """Find user by ID."""
        return self._users.get(id)
    
    def find_by_username(self, username: str) -> Optional[User]:
        """Find user by username."""
        user_id = self._username_index.get(username.lower())
        return self._users.get(user_id) if user_id else None
    
    def find_by_email(self, email: Email) -> Optional[User]:
        """Find user by email."""
        user_id = self._email_index.get(str(email).lower())
        return self._users.get(user_id) if user_id else None
    
    def find_by_role(self, role: str) -> List[User]:
        """Find users by role."""
        return [user for user in self._users.values() if user.role.value == role]
    
    def find_active_users(self) -> List[User]:
        """Find all active users."""
        return [user for user in self._users.values() if user.is_active]
    
    def find_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Find all users with pagination."""
        users = list(self._users.values())
        return users[skip:skip + limit]
    
    def save(self, user: User) -> User:
        """Save user."""
        # Update timestamps
        user.updated_at = datetime.utcnow()
        
        # If new user, set created_at
        if user.id not in self._users:
            user.created_at = datetime.utcnow()
        
        # Remove old indexes if updating
        if user.id in self._users:
            old_user = self._users[user.id]
            if old_user.username != user.username:
                del self._username_index[old_user.username.lower()]
            if old_user.email != user.email:
                del self._email_index[str(old_user.email).lower()]
        
        # Save user
        self._users[user.id] = user
        
        # Update indexes
        self._username_index[user.username.lower()] = user.id
        self._email_index[str(user.email).lower()] = user.id
        
        return user
    
    def delete(self, id: str) -> bool:
        """Delete user by ID."""
        user = self._users.get(id)
        if user:
            # Remove from indexes
            del self._username_index[user.username.lower()]
            del self._email_index[str(user.email).lower()]
            
            # Remove user
            del self._users[id]
            return True
        return False
    
    def exists(self, id: str) -> bool:
        """Check if user exists."""
        return id in self._users
    
    def count_users(self) -> int:
        """Count total users."""
        return len(self._users)
    
    def count(self) -> int:
        """Count total users."""
        return len(self._users)
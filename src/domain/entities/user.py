from typing import Dict, Any, Optional
from datetime import datetime
from .base import BaseEntity
from ..value_objects.email import Email
from ..value_objects.user_role import UserRole


class User(BaseEntity):
    """User entity representing a user in the system."""
    
    def __init__(
        self,
        username: str,
        email: Email,
        role: UserRole,
        first_name: str = "",
        last_name: str = "",
        is_active: bool = True,
        id: Optional[str] = None
    ):
        super().__init__(id)
        self.username = username
        self.email = email
        self.role = role
        self.first_name = first_name
        self.last_name = last_name
        self.is_active = is_active
        self.last_login: Optional[datetime] = None
    
    def update_profile(self, first_name: str, last_name: str) -> None:
        """Update user profile information."""
        self.first_name = first_name
        self.last_name = last_name
        self.updated_at = datetime.utcnow()
    
    def change_email(self, new_email: Email) -> None:
        """Change user email."""
        self.email = new_email
        self.updated_at = datetime.utcnow()
    
    def activate(self) -> None:
        """Activate user account."""
        self.is_active = True
        self.updated_at = datetime.utcnow()
    
    def deactivate(self) -> None:
        """Deactivate user account."""
        self.is_active = False
        self.updated_at = datetime.utcnow()
    
    def record_login(self) -> None:
        """Record user login timestamp."""
        self.last_login = datetime.utcnow()
    
    def has_role(self, role: UserRole) -> bool:
        """Check if user has a specific role."""
        return self.role == role
    
    def get_full_name(self) -> str:
        """Get user's full name."""
        if self.first_name and self.last_name:
            return f"{self.first_name} {self.last_name}"
        return self.username
    
    def validate(self) -> None:
        """Validate user entity state."""
        if not self.username or len(self.username) < 3:
            raise ValueError("Username must be at least 3 characters long")
        
        if not self.email:
            raise ValueError("Email is required")
        
        if not self.role:
            raise ValueError("Role is required")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert user to dictionary."""
        return {
            'id': self.id,
            'username': self.username,
            'email': str(self.email),
            'role': self.role.value,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'is_active': self.is_active,
            'last_login': self.last_login.isoformat() if self.last_login else None,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
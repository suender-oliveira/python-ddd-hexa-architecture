from enum import Enum
from typing import Any, Dict
from .base import BaseValueObject


class UserRole(BaseValueObject):
    """User role value object."""
    
    class Role(Enum):
        ADMIN = "admin"
        USER = "user"
        MODERATOR = "moderator"
        GUEST = "guest"
    
    def __init__(self, value: str):
        self.value = self.Role(value)
    
    def validate(self) -> None:
        """Validate user role."""
        if not isinstance(self.value, self.Role):
            raise ValueError(f"Invalid user role: {self.value}")
    
    def __str__(self) -> str:
        return self.value.value
    
    def to_dict(self) -> Dict[str, Any]:
        return {'value': self.value.value}
    
    @property
    def is_admin(self) -> bool:
        """Check if role is admin."""
        return self.value == self.Role.ADMIN
    
    @property
    def is_user(self) -> bool:
        """Check if role is user."""
        return self.value == self.Role.USER
    
    @property
    def is_moderator(self) -> bool:
        """Check if role is moderator."""
        return self.value == self.Role.MODERATOR
    
    @property
    def is_guest(self) -> bool:
        """Check if role is guest."""
        return self.value == self.Role.GUEST
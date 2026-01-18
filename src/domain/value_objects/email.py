import re
from typing import Any, Dict
from .base import BaseValueObject


class Email(BaseValueObject):
    """Email value object."""
    
    EMAIL_REGEX = re.compile(
        r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    )
    
    def __init__(self, value: str):
        self.value = value.lower().strip()
        self.validate()
    
    def validate(self) -> None:
        """Validate email format."""
        if not self.value:
            raise ValueError("Email cannot be empty")
        
        if not self.EMAIL_REGEX.match(self.value):
            raise ValueError(f"Invalid email format: {self.value}")
        
        if len(self.value) > 254:  # RFC 5321 limit
            raise ValueError("Email address too long")
    
    def __str__(self) -> str:
        return self.value
    
    def to_dict(self) -> Dict[str, Any]:
        return {'value': self.value}
    
    @classmethod
    def from_string(cls, email_str: str) -> 'Email':
        """Create Email from string."""
        return cls(email_str)
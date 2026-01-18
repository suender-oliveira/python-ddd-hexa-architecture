from dataclasses import dataclass
from typing import Optional
from datetime import datetime
from .base import BaseDTO


@dataclass
class UserCreateDTO(BaseDTO):
    """DTO for creating a user."""
    username: str
    email: str
    role: str
    first_name: str = ""
    last_name: str = ""


@dataclass
class UserUpdateDTO(BaseDTO):
    """DTO for updating a user."""
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None


@dataclass
class UserResponseDTO(BaseDTO):
    """DTO for user responses."""
    id: str
    username: str
    email: str
    role: str
    first_name: str
    last_name: str
    is_active: bool
    last_login: Optional[datetime]
    created_at: datetime
    updated_at: datetime


@dataclass
class UserListDTO(BaseDTO):
    """DTO for user list responses."""
    users: list
    total: int
    page: int
    page_size: int
from typing import List, Optional
from datetime import datetime
from ...application.dto.user_dto import UserCreateDTO, UserUpdateDTO, UserResponseDTO, UserListDTO
from ...domain.repositories.user_repository import UserRepository
from ...domain.entities.user import User
from ...domain.services.user_service import UserService
from ...domain.value_objects.email import Email
from ...domain.value_objects.user_role import UserRole


class CreateUserUseCase:
    """Use case for creating a new user."""
    
    def __init__(self, user_repository: UserRepository, user_service: UserService):
        self.user_repository = user_repository
        self.user_service = user_service
    
    def execute(self, user_dto: UserCreateDTO) -> UserResponseDTO:
        """Execute the use case."""
        # Check if username already exists
        existing_user = self.user_repository.find_by_username(user_dto.username)
        if existing_user:
            raise ValueError(f"Username '{user_dto.username}' already exists")
        
        # Check if email already exists
        existing_email = self.user_repository.find_by_email(user_dto.email)
        if existing_email:
            raise ValueError(f"Email '{user_dto.email}' already exists")
        
        # Create user using domain service
        user = self.user_service.create_user(
            username=user_dto.username,
            email=user_dto.email,
            role=user_dto.role,
            first_name=user_dto.first_name,
            last_name=user_dto.last_name
        )
        
        # Save user
        saved_user = self.user_repository.save(user)
        
        # Return response DTO
        return UserResponseDTO(
            id=saved_user.id,
            username=saved_user.username,
            email=str(saved_user.email),
            role=saved_user.role.value,
            first_name=saved_user.first_name,
            last_name=saved_user.last_name,
            is_active=saved_user.is_active,
            last_login=saved_user.last_login,
            created_at=saved_user.created_at,
            updated_at=saved_user.updated_at
        )


class GetUserUseCase:
    """Use case for getting a user by ID."""
    
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository
    
    def execute(self, user_id: str) -> UserResponseDTO:
        """Execute the use case."""
        user = self.user_repository.find_by_id(user_id)
        if not user:
            raise ValueError(f"User with ID '{user_id}' not found")
        
        return UserResponseDTO(
            id=user.id,
            username=user.username,
            email=str(user.email),
            role=user.role.value,
            first_name=user.first_name,
            last_name=user.last_name,
            is_active=user.is_active,
            last_login=user.last_login,
            created_at=user.created_at,
            updated_at=user.updated_at
        )


class UpdateUserUseCase:
    """Use case for updating a user."""
    
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository
    
    def execute(self, user_id: str, user_dto: UserUpdateDTO) -> UserResponseDTO:
        """Execute the use case."""
        user = self.user_repository.find_by_id(user_id)
        if not user:
            raise ValueError(f"User with ID '{user_id}' not found")
        
        # Update fields if provided
        if user_dto.first_name is not None:
            user.first_name = user_dto.first_name
        
        if user_dto.last_name is not None:
            user.last_name = user_dto.last_name
        
        if user_dto.email is not None:
            # Check if new email already exists
            existing_email = self.user_repository.find_by_email(user_dto.email)
            if existing_email and existing_email.id != user_id:
                raise ValueError(f"Email '{user_dto.email}' already exists")
            user.change_email(Email(user_dto.email))
        
        if user_dto.role is not None:
            user.role = UserRole(user_dto.role)
        
        # Save updated user
        updated_user = self.user_repository.save(user)
        
        return UserResponseDTO(
            id=updated_user.id,
            username=updated_user.username,
            email=str(updated_user.email),
            role=updated_user.role.value,
            first_name=updated_user.first_name,
            last_name=updated_user.last_name,
            is_active=updated_user.is_active,
            last_login=updated_user.last_login,
            created_at=updated_user.created_at,
            updated_at=updated_user.updated_at
        )


class DeleteUserUseCase:
    """Use case for deleting a user."""
    
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository
    
    def execute(self, user_id: str) -> bool:
        """Execute the use case."""
        user = self.user_repository.find_by_id(user_id)
        if not user:
            raise ValueError(f"User with ID '{user_id}' not found")
        
        return self.user_repository.delete(user_id)


class ListUsersUseCase:
    """Use case for listing users."""
    
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository
    
    def execute(self, skip: int = 0, limit: int = 100) -> UserListDTO:
        """Execute the use case."""
        users = self.user_repository.find_all(skip=skip, limit=limit)
        total = self.user_repository.count()
        
        user_dtos = []
        for user in users:
            user_dtos.append(UserResponseDTO(
                id=user.id,
                username=user.username,
                email=str(user.email),
                role=user.role.value,
                first_name=user.first_name,
                last_name=user.last_name,
                is_active=user.is_active,
                last_login=user.last_login,
                created_at=user.created_at,
                updated_at=user.updated_at
            ))
        
        return UserListDTO(
            users=user_dtos,
            total=total,
            page=skip // limit + 1,
            page_size=limit
        )

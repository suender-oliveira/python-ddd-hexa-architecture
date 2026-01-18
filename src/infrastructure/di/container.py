from typing import Optional
from ...application.use_cases.user_use_cases import (
    CreateUserUseCase,
    GetUserUseCase,
    UpdateUserUseCase,
    DeleteUserUseCase,
    ListUsersUseCase
)
from ...domain.repositories.user_repository import UserRepository
from ...domain.services.user_service import UserService
from ...infrastructure.repositories.in_memory_user_repository import InMemoryUserRepository
from ...infrastructure.services.email_service import MockEmailService, EmailServiceInterface


class Container:
    """Dependency injection container."""
    
    def __init__(self):
        # Repositories
        self._user_repository: Optional[UserRepository] = None
        
        # Services
        self._user_service: Optional[UserService] = None
        self._email_service: Optional[EmailServiceInterface] = None
        
        # Use Cases
        self._create_user_use_case: Optional[CreateUserUseCase] = None
        self._get_user_use_case: Optional[GetUserUseCase] = None
        self._update_user_use_case: Optional[UpdateUserUseCase] = None
        self._delete_user_use_case: Optional[DeleteUserUseCase] = None
        self._list_users_use_case: Optional[ListUsersUseCase] = None
    
    # Repository providers
    @property
    def user_repository(self) -> UserRepository:
        """Get user repository."""
        if self._user_repository is None:
            self._user_repository = InMemoryUserRepository()
        return self._user_repository
    
    # Service providers
    @property
    def user_service(self) -> UserService:
        """Get user service."""
        if self._user_service is None:
            self._user_service = UserService()
        return self._user_service
    
    @property
    def email_service(self) -> EmailServiceInterface:
        """Get email service."""
        if self._email_service is None:
            self._email_service = MockEmailService()
        return self._email_service
    
    # Use case providers
    @property
    def create_user_use_case(self) -> CreateUserUseCase:
        """Get create user use case."""
        if self._create_user_use_case is None:
            self._create_user_use_case = CreateUserUseCase(
                user_repository=self.user_repository,
                user_service=self.user_service
            )
        return self._create_user_use_case
    
    @property
    def get_user_use_case(self) -> GetUserUseCase:
        """Get get user use case."""
        if self._get_user_use_case is None:
            self._get_user_use_case = GetUserUseCase(
                user_repository=self.user_repository
            )
        return self._get_user_use_case
    
    @property
    def update_user_use_case(self) -> UpdateUserUseCase:
        """Get update user use case."""
        if self._update_user_use_case is None:
            self._update_user_use_case = UpdateUserUseCase(
                user_repository=self.user_repository
            )
        return self._update_user_use_case
    
    @property
    def delete_user_use_case(self) -> DeleteUserUseCase:
        """Get delete user use case."""
        if self._delete_user_use_case is None:
            self._delete_user_use_case = DeleteUserUseCase(
                user_repository=self.user_repository
            )
        return self._delete_user_use_case
    
    @property
    def list_users_use_case(self) -> ListUsersUseCase:
        """Get list users use case."""
        if self._list_users_use_case is None:
            self._list_users_use_case = ListUsersUseCase(
                user_repository=self.user_repository
            )
        return self._list_users_use_case


# Global container instance
container = Container()

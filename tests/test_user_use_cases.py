import pytest
from src.application.dto.user_dto import UserCreateDTO, UserUpdateDTO
from src.application.use_cases.user_use_cases import CreateUserUseCase, GetUserUseCase, UpdateUserUseCase
from src.infrastructure.repositories.in_memory_user_repository import InMemoryUserRepository
from src.domain.services.user_service import UserService


class TestUserUseCases:
    """Test cases for user use cases."""
    
    @pytest.fixture
    def user_repository(self):
        """Fixture for user repository."""
        return InMemoryUserRepository()
    
    @pytest.fixture
    def user_service(self):
        """Fixture for user service."""
        return UserService()
    
    def test_create_user_success(self, user_repository, user_service):
        """Test successful user creation."""
        use_case = CreateUserUseCase(user_repository, user_service)
        
        user_dto = UserCreateDTO(
            username="testuser",
            email="test@example.com",
            role="user",
            first_name="Test",
            last_name="User"
        )
        
        result = use_case.execute(user_dto)
        
        assert result.username == "testuser"
        assert result.email == "test@example.com"
        assert result.role == "user"
        assert result.first_name == "Test"
        assert result.last_name == "User"
    
    def test_create_user_duplicate_username(self, user_repository, user_service):
        """Test creating user with duplicate username."""
        use_case = CreateUserUseCase(user_repository, user_service)
        
        # Create first user
        user_dto1 = UserCreateDTO(
            username="testuser",
            email="test1@example.com",
            role="user"
        )
        use_case.execute(user_dto1)
        
        # Try to create second user with same username
        user_dto2 = UserCreateDTO(
            username="testuser",
            email="test2@example.com",
            role="user"
        )
        
        with pytest.raises(ValueError, match="Username 'testuser' already exists"):
            use_case.execute(user_dto2)
    
    def test_get_user_success(self, user_repository, user_service):
        """Test getting user by ID."""
        # Create a user first
        create_use_case = CreateUserUseCase(user_repository, user_service)
        user_dto = UserCreateDTO(
            username="testuser",
            email="test@example.com",
            role="user"
        )
        created_user = create_use_case.execute(user_dto)
        
        # Get the user
        get_use_case = GetUserUseCase(user_repository)
        result = get_use_case.execute(created_user.id)
        
        assert result.id == created_user.id
        assert result.username == "testuser"
        assert result.email == "test@example.com"
    
    def test_get_user_not_found(self, user_repository):
        """Test getting non-existent user."""
        get_use_case = GetUserUseCase(user_repository)
        
        with pytest.raises(ValueError, match="User with ID 'nonexistent' not found"):
            get_use_case.execute("nonexistent")
    
    def test_update_user_success(self, user_repository, user_service):
        """Test updating user."""
        # Create a user first
        create_use_case = CreateUserUseCase(user_repository, user_service)
        user_dto = UserCreateDTO(
            username="testuser",
            email="test@example.com",
            role="user",
            first_name="Old",
            last_name="Name"
        )
        created_user = create_use_case.execute(user_dto)
        
        # Update the user
        update_use_case = UpdateUserUseCase(user_repository)
        update_dto = UserUpdateDTO(
            first_name="New",
            last_name="Name"
        )
        result = update_use_case.execute(created_user.id, update_dto)
        
        assert result.first_name == "New"
        assert result.last_name == "Name"
        assert result.username == "testuser"  # Unchanged
    
    def test_update_user_email_duplicate(self, user_repository, user_service):
        """Test updating user email to existing email."""
        # Create two users
        create_use_case = CreateUserUseCase(user_repository, user_service)
        
        user1_dto = UserCreateDTO(
            username="user1",
            email="user1@example.com",
            role="user"
        )
        user1 = create_use_case.execute(user1_dto)
        
        user2_dto = UserCreateDTO(
            username="user2",
            email="user2@example.com",
            role="user"
        )
        user2 = create_use_case.execute(user2_dto)
        
        # Try to update user2's email to user1's email
        update_use_case = UpdateUserUseCase(user_repository)
        update_dto = UserUpdateDTO(email="user1@example.com")
        
        with pytest.raises(ValueError, match="Email 'user1@example.com' already exists"):
            update_use_case.execute(user2.id, update_dto)
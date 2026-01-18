import pytest
from src.domain.entities.user import User
from src.domain.value_objects.email import Email
from src.domain.value_objects.user_role import UserRole


class TestUserEntity:
    """Test cases for User entity."""
    
    def test_create_user(self):
        """Test creating a user entity."""
        email = Email("test@example.com")
        role = UserRole("user")
        
        user = User(
            username="testuser",
            email=email,
            role=role,
            first_name="Test",
            last_name="User"
        )
        
        assert user.username == "testuser"
        assert str(user.email) == "test@example.com"
        assert user.role.value == "user"
        assert user.first_name == "Test"
        assert user.last_name == "User"
        assert user.is_active is True
        assert user.id is not None
    
    def test_user_validation_success(self):
        """Test user validation with valid data."""
        email = Email("test@example.com")
        role = UserRole("user")
        
        user = User(
            username="testuser",
            email=email,
            role=role
        )
        
        # Should not raise any exception
        user.validate()
    
    def test_user_validation_short_username(self):
        """Test user validation with short username."""
        email = Email("test@example.com")
        role = UserRole("user")
        
        user = User(
            username="ab",  # Too short
            email=email,
            role=role
        )
        
        with pytest.raises(ValueError, match="Username must be at least 3 characters long"):
            user.validate()
    
    def test_user_activation(self):
        """Test user activation and deactivation."""
        email = Email("test@example.com")
        role = UserRole("user")
        
        user = User(
            username="testuser",
            email=email,
            role=role
        )
        
        # Initially active
        assert user.is_active is True
        
        # Deactivate
        user.deactivate()
        assert user.is_active is False
        
        # Activate again
        user.activate()
        assert user.is_active is True
    
    def test_user_profile_update(self):
        """Test updating user profile."""
        email = Email("test@example.com")
        role = UserRole("user")
        
        user = User(
            username="testuser",
            email=email,
            role=role,
            first_name="Old",
            last_name="Name"
        )
        
        user.update_profile("New", "Name")
        
        assert user.first_name == "New"
        assert user.last_name == "Name"
    
    def test_user_email_change(self):
        """Test changing user email."""
        email = Email("old@example.com")
        role = UserRole("user")
        
        user = User(
            username="testuser",
            email=email,
            role=role
        )
        
        new_email = Email("new@example.com")
        user.change_email(new_email)
        
        assert str(user.email) == "new@example.com"
    
    def test_user_role_check(self):
        """Test user role checking methods."""
        email = Email("test@example.com")
        admin_role = UserRole("admin")
        user_role = UserRole("user")
        
        admin_user = User(
            username="admin",
            email=email,
            role=admin_role
        )
        
        regular_user = User(
            username="user",
            email=email,
            role=user_role
        )
        
        assert admin_user.has_role(admin_role) is True
        assert admin_user.has_role(user_role) is False
        assert admin_user.role.is_admin is True
        assert regular_user.role.is_user is True
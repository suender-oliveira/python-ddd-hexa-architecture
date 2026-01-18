from typing import Optional
from .base import BaseDomainService
from ..entities.user import User
from ..value_objects.email import Email
from ..value_objects.user_role import UserRole


class UserService(BaseDomainService):
    """Domain service for user-related business logic."""
    
    def create_user(
        self,
        username: str,
        email: str,
        role: str,
        first_name: str = "",
        last_name: str = ""
    ) -> User:
        """Create a new user with validation."""
        # Validate and create value objects
        email_vo = Email(email)
        role_vo = UserRole(role)
        
        # Create user entity
        user = User(
            username=username,
            email=email_vo,
            role=role_vo,
            first_name=first_name,
            last_name=last_name
        )
        
        # Validate user
        user.validate()
        
        return user
    
    def change_user_role(self, user: User, new_role: str) -> User:
        """Change user role with business rules."""
        # Business rule: Only admin users can change roles to admin
        if new_role == UserRole.Role.ADMIN.value:
            # This would need to be called with admin context
            pass
        
        # Create new role value object
        new_role_vo = UserRole(new_role)
        user.role = new_role_vo
        user.updated_at = datetime.utcnow()
        
        return user
    
    def validate_user_credentials(self, user: User, password: str) -> bool:
        """Validate user credentials (placeholder for actual password validation)."""
        # This is a placeholder - in a real implementation, you would:
        # 1. Hash the provided password
        # 2. Compare with stored hash
        # 3. Return result
        return True  # Placeholder
    
    def is_user_authorized(self, user: User, required_role: UserRole) -> bool:
        """Check if user is authorized for a specific action."""
        if not user.is_active:
            return False
        
        # Define role hierarchy
        role_hierarchy = {
            UserRole.Role.GUEST: 1,
            UserRole.Role.USER: 2,
            UserRole.Role.MODERATOR: 3,
            UserRole.Role.ADMIN: 4
        }
        
        user_level = role_hierarchy.get(user.role.value, 0)
        required_level = role_hierarchy.get(required_role.value, 0)
        
        return user_level >= required_level
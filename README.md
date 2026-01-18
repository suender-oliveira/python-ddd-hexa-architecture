# Python DDD + Hexagonal Architecture Template

A comprehensive Python template implementing Domain-Driven Design (DDD) with Hexagonal Architecture principles.

## Architecture Overview

This template follows the principles of Domain-Driven Design and Hexagonal Architecture (also known as Ports and Adapters architecture):

### Layer Structure

```
src/
├── domain/           # Core business logic (no external dependencies)
│   ├── entities/     # Domain entities with business rules
│   ├── value_objects/# Immutable value objects
│   ├── repositories/ # Repository interfaces (ports)
│   └── services/     # Domain services for complex business logic
├── application/      # Application services and use cases
│   ├── dto/          # Data Transfer Objects
│   ├── interfaces/   # Application-level interfaces (if needed)
│   └── use_cases/    # Application use cases
├── infrastructure/   # External integrations (adapters)
│   ├── repositories/ # Repository implementations
│   ├── services/     # External service implementations
│   ├── config/       # Configuration management
│   └── di/           # Dependency injection
└── presentation/     # User interfaces (adapters)
    ├── api/          # REST API endpoints
    └── cli/          # Command-line interfaces
```

### Key Features

- **Domain Layer**: Pure business logic with no external dependencies
- **Application Layer**: Orchestrates use cases and manages transactions
- **Infrastructure Layer**: Implements external integrations (databases, services)
- **Presentation Layer**: Handles user interfaces and input/output
- **Dependency Injection**: Clean dependency management
- **Repository Pattern**: Abstract data access
- **Value Objects**: Immutable domain concepts
- **Use Cases**: Application-specific business rules

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

4. **Access the API:**
   - API Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health

## API Endpoints

### Users
- `POST /users/` - Create a new user
- `GET /users/{user_id}` - Get user by ID
- `PUT /users/{user_id}` - Update user
- `DELETE /users/{user_id}` - Delete user
- `GET /users/` - List users (with pagination)

## Example Usage

### Creating a User
```python
from src.application.dto.user_dto import UserCreateDTO
from src.application.use_cases.user_use_cases import CreateUserUseCase
from src.infrastructure.di.container import container

# Create use case
use_case = container.create_user_use_case

# Create user DTO
user_dto = UserCreateDTO(
    username="johndoe",
    email="john@example.com",
    role="user",
    first_name="John",
    last_name="Doe"
)

# Execute use case
result = use_case.execute(user_dto)
print(f"Created user: {result.username}")
```

### Domain Entity Example
```python
from src.domain.entities.user import User
from src.domain.value_objects.email import Email
from src.domain.value_objects.user_role import UserRole

# Create value objects
email = Email("user@example.com")
role = UserRole("user")

# Create entity
user = User(
    username="johndoe",
    email=email,
    role=role,
    first_name="John",
    last_name="Doe"
)

# Use entity methods
user.activate()
user.update_profile("John", "Doe")
```

## Testing

Run tests with pytest:
```bash
pytest tests/ -v --cov=src
```

## Extending the Template

### Adding a New Entity

1. Create entity in `src/domain/entities/`
2. Create value objects in `src/domain/value_objects/`
3. Create repository interface in `src/domain/repositories/`
4. Create DTOs in `src/application/dto/`
5. Create use cases in `src/application/use_cases/`
6. Create repository implementation in `src/infrastructure/repositories/`
7. Create API endpoints in `src/presentation/api/`

### Adding a New External Service

1. Create service interface in `src/infrastructure/services/`
2. Implement the service
3. Register in dependency injection container
4. Use in your application layer

## Best Practices

1. **Domain Layer Independence**: Keep domain layer free of external dependencies
2. **Dependency Direction**: Dependencies should point inward (presentation → application → domain)
3. **Repository Pattern**: Use repositories to abstract data access
4. **Value Objects**: Use for immutable concepts (emails, addresses, etc.)
5. **Use Cases**: Keep business logic in use cases, not in controllers
6. **Testing**: Test domain logic independently of infrastructure

## Configuration

The application uses environment variables for configuration:

- `DEBUG`: Enable debug mode (default: false)
- `SECRET_KEY`: Application secret key
- `DB_HOST`: Database host
- `DB_PORT`: Database port
- `DB_NAME`: Database name
- `DB_USER`: Database user
- `DB_PASSWORD`: Database password

## License

This template is provided as-is for educational and development purposes.

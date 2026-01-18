# DDD + Hexagonal Architecture Template — Usage Guide

This guide explains how to use, extend, and maintain your Python project built with Domain-Driven Design (DDD) and Hexagonal Architecture (Ports & Adapters). It covers quick start steps, the architectural layout, available APIs, configuration, testing, and a practical path to add new features.

## Table of Contents
- Quick Start
- Architecture Overview
- Project Structure
- Running the API
- Available API Endpoints
- Configuration
- Testing
- Adding New Features (Step-by-Step)
- Best Practices
- Troubleshooting
- Next Steps

## Quick Start
- Ensure Python 3.10+ is installed.
- Create and activate a virtual environment:
  - Windows: `python -m venv venv && venv\Scripts\activate`
  - macOS/Linux: `python -m venv venv && source venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`
- Start the API: `python main.py`
- Open interactive docs: `http://localhost:8000/docs`

## Architecture Overview
This template implements DDD with Hexagonal Architecture:
- Domain layer holds the core business logic and pure models.
- Application layer orchestrates use cases with DTOs and interfaces.
- Infrastructure layer provides implementations (repositories, services, configuration, DI).
- Presentation layer exposes APIs or CLIs, independent of domain/business rules.

Flow: Presentation → Application (Use Cases) → Domain (Entities/Services) → Ports → Adapters (Infrastructure).

## Project Structure
```
src/
├── domain/                    # Core business logic
│   ├── entities/             # Domain entities (e.g., User)
│   ├── repositories/         # Repository interfaces (ports)
│   ├── services/             # Domain services and rules
│   └── value_objects/        # Immutable value objects (e.g., Email)
├── application/              # Use cases and DTOs
│   ├── dto/                  # Data Transfer Objects
│   ├── interfaces/           # Use case and repository interfaces
│   └── use_cases/            # Application orchestrations
├── infrastructure/           # Adapters & external concerns
│   ├── config/               # Settings
│   ├── di/                   # Dependency injection container
│   ├── repositories/         # Repository implementations (e.g., in-memory)
│   └── services/             # External services (e.g., email)
└── presentation/             # API or CLI
    ├── api/                  # FastAPI app and routers
    └── cli/                  # CLI entry points (optional)
```
Supporting files:
- `main.py` — API entrypoint using Uvicorn.
- `requirements.txt` — dependencies.
- `.env.example` — environment configuration example.
- `README.md` — overview.
- `pyproject.toml` — tooling configuration.
- `tests/` — unit and integration tests.

## Running the API
- Start the server: `python main.py`
- Base URL: `http://localhost:8000`
- Interactive docs (Swagger): `http://localhost:8000/docs`
- Redoc: `http://localhost:8000/redoc`
- Health check: `GET /health`

## Available API Endpoints
User management endpoints (from `src/presentation/api/user_api.py`):
- `POST /users` — Create a new user
- `GET /users/{user_id}` — Retrieve a user by ID
- `PUT /users/{user_id}` — Update user details (email, role, activation)
- `DELETE /users/{user_id}` — Delete user
- `GET /users?skip=<int>&limit=<int>` — List users, paginated

Example request to create a user:
```
curl -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alice",
    "email": "alice@example.com",
    "role": "user",
    "is_active": true
  }'
```

Expected response:
```
{
  "id": "<uuid>",
  "username": "alice",
  "email": "alice@example.com",
  "role": "user",
  "is_active": true,
  "created_at": "2025-01-01T12:00:00Z",
  "updated_at": "2025-01-01T12:00:00Z"
}
```

## Configuration
- Copy `.env.example` to `.env` and adjust values as needed.
- Common variables:
  - `APP_DEBUG=true` — toggles debug behavior in settings.
  - `SECRET_KEY=...` — application secret key.
  - `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` — if you add a real DB.
- Settings are loaded via `src/infrastructure/config/settings.py`.

Dependency Injection (DI):
- The container in `src/infrastructure/di/container.py` wires:
  - Repositories (e.g., `InMemoryUserRepository`)
  - Domain services (e.g., `UserService`)
  - Use cases (create/get/update/delete/list)
  - External services (e.g., `MockEmailService`)
- Presentation routes resolve use cases via the container.

## Testing
Run tests:
- `pytest` — run all tests.
- `pytest -q` — quiet mode.
- `pytest -k user` — filter to user-related tests.

Provided tests:
- `tests/test_user_entity.py` — unit tests for `User` entity behaviors.
- `tests/test_user_use_cases.py` — application-level tests for user use cases.

Typical workflow:
- Add or modify code.
- Run targeted tests for the changed areas.
- Expand coverage as you add features.

## Adding New Features (Step-by-Step)
This is the general flow to add a new feature (e.g., a new aggregate like Product). You’ll repeat similar steps for any bounded context.

1) Define domain entity and value objects
- Create `src/domain/entities/<entity>.py`.
- Add invariants (validation), behaviors (methods), and conversions (`to_dict`).
- Create any needed value objects under `src/domain/value_objects/`.

2) Define repository interface (port)
- Add `src/domain/repositories/<entity>_repository.py` with methods your use cases will need.
- Inherit from `BaseRepository` for consistency.

3) Create DTOs for requests/responses
- Add `src/application/dto/<entity>_dto.py` for create/update/response/list DTOs.
- Use Pydantic validation for incoming data.

4) Implement use cases
- Add `src/application/use_cases/<entity>_use_cases.py`.
- Inject repository interfaces.
- Enforce application-level policies (existence checks, conflicts, pagination).

5) Implement repository adapters
- Add an in-memory adapter under `src/infrastructure/repositories/` to start.
- Later replace/extend with a DB-backed adapter (e.g., SQLAlchemy) without changing domain/app layers.

6) Wire everything in the DI container
- Update `src/infrastructure/di/container.py` to provide instances of your new repository and use cases.

7) Expose routes in the presentation layer
- Add a new router in `src/presentation/api/<entity>_api.py`.
- Include it from `src/presentation/api/main.py` using `app.include_router(...)`.

8) Add tests
- Unit tests for entities and value objects.
- Integration tests for use cases.
- Consider endpoint tests if desired.

## Best Practices
- Keep domain models rich: put business rules close to the data.
- Favor value objects to represent concepts without identity (Email, Money).
- Application use cases should orchestrate, not contain domain rules.
- Depend on abstractions (interfaces) in application/domain; bind concrete implementations in infrastructure.
- Avoid leaking infrastructure types into domain/application (e.g., ORM models).
- Keep functions and classes small and purpose-driven following SOLID.
- Paginate queries and validate inputs at the boundaries (API/DTO).

## Troubleshooting
- Users not persisting? Confirm your repository implementation is wired in the DI container.
- Duplicate username/email errors? The in-memory repository enforces unique username/email; update logic checks conflicts.
- Import cycles? Use forward references (`TYPE_CHECKING`) and avoid cross-layer imports that bypass interfaces.
- Validation errors? Check Pydantic DTOs in `src/application/dto/` and domain invariants in entities.
- API not starting? Verify `requirements.txt` is installed and `python main.py` runs without errors.

## Next Steps
- Replace in-memory repositories with a real database adapter (SQLAlchemy).
- Add authentication (JWT) and authorization policies to endpoints.
- Introduce caching (Redis) for read-heavy use cases.
- Add domain events and a message bus for decoupled workflows.
- Add structured logging and request tracing.
- Containerize with Docker for deployment.

---

This template is designed to stay flexible: add new features by expanding domain models and use cases, then plug in adapters without disrupting your core business logic.
from typing import List
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from ...application.dto.user_dto import UserCreateDTO, UserUpdateDTO, UserResponseDTO, UserListDTO
from ...application.use_cases.user_use_cases import (
    CreateUserUseCase,
    GetUserUseCase,
    UpdateUserUseCase,
    DeleteUserUseCase,
    ListUsersUseCase
)
from ...infrastructure.di.container import container


# Pydantic models for API requests/responses
class CreateUserRequest(BaseModel):
    username: str
    email: str
    role: str
    first_name: str = ""
    last_name: str = ""


class UpdateUserRequest(BaseModel):
    first_name: str = None
    last_name: str = None
    email: str = None
    role: str = None


# Create router
router = APIRouter(prefix="/users", tags=["users"])


# Dependency injection
@router.post("/", response_model=UserResponseDTO)
async def create_user(request: CreateUserRequest):
    """Create a new user."""
    try:
        use_case = container.create_user_use_case
        user_dto = UserCreateDTO(
            username=request.username,
            email=request.email,
            role=request.role,
            first_name=request.first_name,
            last_name=request.last_name
        )
        result = use_case.execute(user_dto)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/{user_id}", response_model=UserResponseDTO)
async def get_user(user_id: str):
    """Get user by ID."""
    try:
        use_case = container.get_user_use_case
        result = use_case.execute(user_id)
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.put("/{user_id}", response_model=UserResponseDTO)
async def update_user(user_id: str, request: UpdateUserRequest):
    """Update user."""
    try:
        use_case = container.update_user_use_case
        user_dto = UserUpdateDTO(
            first_name=request.first_name,
            last_name=request.last_name,
            email=request.email,
            role=request.role
        )
        result = use_case.execute(user_id, user_dto)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.delete("/{user_id}")
async def delete_user(user_id: str):
    """Delete user."""
    try:
        use_case = container.delete_user_use_case
        success = use_case.execute(user_id)
        return {"success": success}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/", response_model=UserListDTO)
async def list_users(skip: int = 0, limit: int = 100):
    """List users."""
    try:
        use_case = container.list_users_use_case
        result = use_case.execute(skip=skip, limit=limit)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")
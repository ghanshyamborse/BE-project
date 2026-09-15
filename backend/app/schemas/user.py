"""
User schemas.
==============
Request/response models for user management.
"""

from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    """Shared user fields."""
    username: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    full_name: str = Field(..., min_length=2, max_length=255)


class UserCreate(UserBase):
    """Create user request."""
    password: str = Field(..., min_length=8)
    role: str = Field(default="citizen")


class UserUpdate(BaseModel):
    """Update user request (all fields optional)."""
    email: EmailStr | None = None
    full_name: str | None = None
    is_active: bool | None = None


class UserResponse(UserBase):
    """User response (excludes password)."""
    id: int
    role: str
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class UserListResponse(BaseModel):
    """Paginated user list."""
    users: list[UserResponse]
    total: int

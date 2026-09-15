"""
Location schemas.
==================
Request/response models for monitoring locations.
"""

from datetime import datetime

from pydantic import BaseModel, Field


class LocationBase(BaseModel):
    """Shared location fields."""
    name: str = Field(..., max_length=255)
    type: str = Field(..., max_length=50)
    address: str | None = None
    city: str = Field(default="Nashik", max_length=100)
    latitude: float | None = None
    longitude: float | None = None
    description: str | None = None
    is_permanent: bool = True


class LocationCreate(LocationBase):
    """Create location request."""
    pass


class LocationUpdate(BaseModel):
    """Update location request."""
    name: str | None = None
    type: str | None = None
    address: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    description: str | None = None
    is_active: bool | None = None


class LocationResponse(LocationBase):
    """Location response with computed fields."""
    id: int
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class LocationListResponse(BaseModel):
    """Paginated location list."""
    locations: list[LocationResponse]
    total: int

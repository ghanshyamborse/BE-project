"""
CCTV Source schemas.
=====================
Request/response models for video sources.
"""

from datetime import datetime

from pydantic import BaseModel, Field


class CCTVSourceBase(BaseModel):
    """Shared CCTV source fields."""
    name: str = Field(..., max_length=255)
    source_type: str = Field(default="recorded", max_length=50)
    video_path: str | None = None
    location_id: int | None = None
    domain: str = Field(..., description="'traffic' or 'crowd'")
    description: str | None = None


class CCTVSourceCreate(CCTVSourceBase):
    """Create CCTV source request."""
    pass


class CCTVSourceUpdate(BaseModel):
    """Update CCTV source request."""
    name: str | None = None
    video_path: str | None = None
    location_id: int | None = None
    is_active: bool | None = None
    description: str | None = None


class CCTVSourceResponse(CCTVSourceBase):
    """CCTV source response."""
    id: int
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}

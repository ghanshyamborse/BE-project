"""
Event schemas.
===============
Request/response models for event management.
"""

from datetime import datetime

from pydantic import BaseModel, Field


class EventCreate(BaseModel):
    """Create event request."""
    name: str = Field(..., max_length=255)
    event_type: str = Field(..., max_length=50)
    location_id: int | None = None
    start_time: datetime
    end_time: datetime
    expected_crowd: int | None = None
    description: str | None = None


class EventUpdate(BaseModel):
    """Update event request."""
    name: str | None = None
    event_type: str | None = None
    location_id: int | None = None
    start_time: datetime | None = None
    end_time: datetime | None = None
    expected_crowd: int | None = None
    status: str | None = None
    description: str | None = None


class EventResponse(BaseModel):
    """Event response."""
    id: int
    name: str
    event_type: str
    location_id: int | None
    start_time: datetime
    end_time: datetime
    expected_crowd: int | None
    status: str
    created_by: int | None
    description: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class EventMonitoringCreate(BaseModel):
    """Assign CCTV source to event."""
    event_id: int
    cctv_source_id: int


class EventMonitoringResponse(BaseModel):
    """Event monitoring status response."""
    id: int
    event_id: int
    cctv_source_id: int
    is_active: bool
    activated_at: datetime | None
    deactivated_at: datetime | None
    latest_metrics: dict | None

    model_config = {"from_attributes": True}

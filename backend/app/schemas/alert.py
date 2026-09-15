"""
Alert schemas.
===============
"""

from datetime import datetime

from pydantic import BaseModel, Field


class AlertCreate(BaseModel):
    """Create alert."""
    alert_type: str = Field(..., max_length=50)
    severity: str = Field(..., max_length=20)
    domain: str = Field(..., max_length=20)
    location_id: int | None = None
    event_id: int | None = None
    title: str = Field(..., max_length=255)
    message: str | None = None
    user_id: int | None = None


class AlertResponse(BaseModel):
    """Alert response."""
    id: int
    alert_type: str
    severity: str
    domain: str
    location_id: int | None
    event_id: int | None
    title: str
    message: str | None
    is_read: bool
    user_id: int | None
    created_at: datetime

    model_config = {"from_attributes": True}

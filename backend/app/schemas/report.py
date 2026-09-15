"""
Report schemas.
================
"""

from datetime import datetime

from pydantic import BaseModel, Field


class ReportCreate(BaseModel):
    """Create report request."""
    report_type: str = Field(..., max_length=50)
    domain: str = Field(..., max_length=20)
    title: str = Field(..., max_length=255)
    period: str | None = None
    period_start: datetime | None = None
    period_end: datetime | None = None


class ReportResponse(BaseModel):
    """Report response."""
    id: int
    report_type: str
    domain: str
    title: str
    report_data: dict | None
    period: str | None
    period_start: datetime | None
    period_end: datetime | None
    generated_by: int | None
    created_at: datetime

    model_config = {"from_attributes": True}

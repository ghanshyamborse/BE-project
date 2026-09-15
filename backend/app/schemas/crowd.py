"""
Crowd schemas.
===============
Request/response models for crowd records.
"""

from datetime import datetime

from pydantic import BaseModel


class CrowdRecordCreate(BaseModel):
    """Create crowd record."""
    cctv_source_id: int | None = None
    location_id: int | None = None
    recorded_at: datetime
    person_count: int = 0
    crowd_density: float = 0.0
    crowd_flow: float = 0.0
    growth_rate: float = 0.0
    movement_patterns: dict | None = None
    crowd_level: str | None = None
    metadata: dict | None = None


class CrowdRecordResponse(BaseModel):
    """Crowd record response."""
    id: int
    cctv_source_id: int | None
    location_id: int | None
    recorded_at: datetime
    person_count: int
    crowd_density: float | None
    crowd_flow: float | None
    growth_rate: float | None
    movement_patterns: dict | None
    crowd_level: str | None
    created_at: datetime

    model_config = {"from_attributes": True}


class CrowdAnalysisResponse(BaseModel):
    """Response from crowd video analysis (IPSME pipeline)."""
    record_id: int
    source: str = "detected"  # CV-detected values
    person_count: int
    crowd_density: float
    crowd_flow: float
    growth_rate: float
    movement_patterns: dict
    crowd_level: str
    frame_count: int
    processing_time_seconds: float

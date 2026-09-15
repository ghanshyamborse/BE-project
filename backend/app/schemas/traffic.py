"""
Traffic schemas.
=================
Request/response models for traffic records.
"""

from datetime import datetime

from pydantic import BaseModel


class TrafficRecordCreate(BaseModel):
    """Create traffic record."""
    cctv_source_id: int | None = None
    location_id: int | None = None
    recorded_at: datetime
    vehicle_count: int = 0
    vehicle_classes: dict | None = None
    vehicle_density: float = 0.0
    traffic_flow: float = 0.0
    congestion_level: str | None = None
    metadata: dict | None = None


class TrafficRecordResponse(BaseModel):
    """Traffic record response."""
    id: int
    cctv_source_id: int | None
    location_id: int | None
    recorded_at: datetime
    vehicle_count: int
    vehicle_classes: dict | None
    vehicle_density: float | None
    traffic_flow: float | None
    congestion_level: str | None
    created_at: datetime

    model_config = {"from_attributes": True}


class TrafficAnalysisResponse(BaseModel):
    """Response from traffic video analysis (ITME pipeline)."""
    record_id: int
    source: str = "detected"  # Clearly marks as CV-detected values
    vehicle_count: int
    vehicle_classes: dict
    vehicle_density: float
    traffic_flow: float
    congestion_level: str  # Calculated from detection features
    frame_count: int
    processing_time_seconds: float

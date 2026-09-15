"""
Prediction schemas.
====================
Clearly marks outputs as ML-predicted values.
"""

from datetime import datetime

from pydantic import BaseModel


class TrafficPredictionResponse(BaseModel):
    """Traffic ML prediction response."""
    id: int
    location_id: int | None
    predicted_for: datetime
    predicted_level: str  # low, moderate, high
    confidence: float | None
    source: str = "ml_predicted"  # Clearly marks as ML prediction
    model_version: str | None
    features_used: dict | None
    created_at: datetime

    model_config = {"from_attributes": True}


class CrowdPredictionResponse(BaseModel):
    """Crowd ML prediction response."""
    id: int
    location_id: int | None
    event_id: int | None
    predicted_for: datetime
    predicted_level: str  # normal, moderate, high
    risk_level: str | None  # low, moderate, high
    confidence: float | None
    source: str = "ml_predicted"  # Clearly marks as ML prediction
    model_version: str | None
    features_used: dict | None
    created_at: datetime

    model_config = {"from_attributes": True}


class PredictionRequest(BaseModel):
    """Request for generating a prediction."""
    location_id: int
    event_id: int | None = None

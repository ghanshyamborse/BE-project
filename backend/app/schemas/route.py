"""
Route schemas.
===============
"""

from datetime import datetime

from pydantic import BaseModel


class RouteRequest(BaseModel):
    """Route recommendation request."""
    origin_lat: float
    origin_lon: float
    destination_lat: float
    destination_lon: float


class RouteResponse(BaseModel):
    """Route recommendation response."""
    id: int
    distance_km: float | None
    estimated_time_min: float | None
    congestion_status: str | None
    route_geometry: dict | None
    waypoints: list | None
    calculated_at: datetime

    model_config = {"from_attributes": True}

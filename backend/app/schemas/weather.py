"""
Weather schemas.
=================
"""

from datetime import datetime

from pydantic import BaseModel


class WeatherRecordResponse(BaseModel):
    """Weather record response."""
    id: int
    location_id: int | None
    recorded_at: datetime
    temperature: float | None
    humidity: float | None
    precipitation: float | None
    wind_speed: float | None
    condition: str | None
    created_at: datetime

    model_config = {"from_attributes": True}

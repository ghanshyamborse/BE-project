"""
Weather Record model.
=====================
Stores weather data fetched from Open-Meteo API.
Used by ITME to incorporate weather conditions into traffic predictions.
"""

from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.dialects.postgresql import JSON
from sqlalchemy.orm import relationship

from app.database import Base


class WeatherRecord(Base):
    """
    Weather data record for a location and time.

    condition examples: clear, cloudy, rain, heavy_rain, fog, storm
    raw_data stores the complete Open-Meteo API response.
    """

    __tablename__ = "weather_records"

    id = Column(Integer, primary_key=True, index=True)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)
    recorded_at = Column(DateTime(timezone=True), nullable=False)
    temperature = Column(Float, nullable=True)       # Celsius
    humidity = Column(Float, nullable=True)           # Percentage
    precipitation = Column(Float, nullable=True)      # mm
    wind_speed = Column(Float, nullable=True)          # km/h
    condition = Column(String(50), nullable=True)
    raw_data = Column(JSON, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Relationships
    location = relationship("Location", back_populates="weather_records")

    def __repr__(self) -> str:
        return (
            f"<WeatherRecord(id={self.id}, condition='{self.condition}', "
            f"temp={self.temperature})>"
        )

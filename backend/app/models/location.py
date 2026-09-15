"""
Location model.
===============
Represents monitoring locations in Nashik City with PostGIS geometry.
Supports both permanent locations and temporary event venues.
"""

from datetime import datetime, timezone

from geoalchemy2 import Geometry
from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship

from app.database import Base


class Location(Base):
    """
    A geographical location in Nashik City.

    Types include:
    - traffic_junction, highway, major_road, flyover (traffic)
    - religious, railway_station, bus_stand, tourist, stadium,
      public_ground (public space)

    The `coordinates` column stores a PostGIS POINT geometry (SRID 4326 = WGS 84).
    """

    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    type = Column(String(50), nullable=False, index=True)
    address = Column(String(500), nullable=True)
    city = Column(String(100), default="Nashik", nullable=False)
    coordinates = Column(
        Geometry(geometry_type="POINT", srid=4326),
        nullable=True,
    )
    description = Column(Text, nullable=True)
    is_permanent = Column(Boolean, default=True, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Relationships
    cctv_sources = relationship("CCTVSource", back_populates="location")
    traffic_records = relationship("TrafficRecord", back_populates="location")
    crowd_records = relationship("CrowdRecord", back_populates="location")
    weather_records = relationship("WeatherRecord", back_populates="location")
    traffic_predictions = relationship("TrafficPrediction", back_populates="location")
    crowd_predictions = relationship("CrowdPrediction", back_populates="location")
    events = relationship("Event", back_populates="location")
    alerts = relationship("Alert", back_populates="location")

    def __repr__(self) -> str:
        return f"<Location(id={self.id}, name='{self.name}', type='{self.type}')>"

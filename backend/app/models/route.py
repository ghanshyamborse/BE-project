"""
Route model.
=============
Stores calculated route recommendations using Dijkstra's algorithm
on the OpenStreetMap road network via OSMnx.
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


class Route(Base):
    """
    A calculated route recommendation.

    route_geometry: GeoJSON LineString of the route path
    waypoints: list of intermediate coordinate pairs
    congestion_status: the traffic condition that triggered this route calculation
    """

    __tablename__ = "routes"

    id = Column(Integer, primary_key=True, index=True)
    origin_location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)
    destination_location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)
    route_geometry = Column(JSON, nullable=True)
    distance_km = Column(Float, nullable=True)
    estimated_time_min = Column(Float, nullable=True)
    congestion_status = Column(String(20), nullable=True)
    waypoints = Column(JSON, nullable=True)
    calculated_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    def __repr__(self) -> str:
        return (
            f"<Route(id={self.id}, distance={self.distance_km}km, "
            f"time={self.estimated_time_min}min)>"
        )

"""
Traffic Record model.
=====================
Stores per-analysis traffic detection results from ITME.
Each record represents one analysis session of a video segment.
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


class TrafficRecord(Base):
    """
    Traffic analysis record from ITME.

    vehicle_classes example: {"car": 12, "truck": 3, "bus": 2, "motorcycle": 8}
    metadata may include: frame_count, processing_time, video_segment, etc.
    """

    __tablename__ = "traffic_records"

    id = Column(Integer, primary_key=True, index=True)
    cctv_source_id = Column(Integer, ForeignKey("cctv_sources.id"), nullable=True)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)
    recorded_at = Column(DateTime(timezone=True), nullable=False)
    vehicle_count = Column(Integer, default=0, nullable=False)
    vehicle_classes = Column(JSON, nullable=True)
    vehicle_density = Column(Float, default=0.0, nullable=True)
    traffic_flow = Column(Float, default=0.0, nullable=True)
    congestion_level = Column(String(20), nullable=True)  # low, moderate, high
    metadata_ = Column("metadata", JSON, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Relationships
    cctv_source = relationship("CCTVSource", back_populates="traffic_records")
    location = relationship("Location", back_populates="traffic_records")

    def __repr__(self) -> str:
        return (
            f"<TrafficRecord(id={self.id}, vehicles={self.vehicle_count}, "
            f"congestion='{self.congestion_level}')>"
        )

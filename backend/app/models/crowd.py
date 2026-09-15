"""
Crowd Record model.
====================
Stores per-analysis crowd detection results from IPSME.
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


class CrowdRecord(Base):
    """
    Crowd analysis record from IPSME.

    movement_patterns example: {"dominant_direction": "north", "avg_speed": 1.2}
    crowd_level: normal, moderate, high
    """

    __tablename__ = "crowd_records"

    id = Column(Integer, primary_key=True, index=True)
    cctv_source_id = Column(Integer, ForeignKey("cctv_sources.id"), nullable=True)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)
    recorded_at = Column(DateTime(timezone=True), nullable=False)
    person_count = Column(Integer, default=0, nullable=False)
    crowd_density = Column(Float, default=0.0, nullable=True)
    crowd_flow = Column(Float, default=0.0, nullable=True)
    growth_rate = Column(Float, default=0.0, nullable=True)
    movement_patterns = Column(JSON, nullable=True)
    crowd_level = Column(String(20), nullable=True)  # normal, moderate, high
    metadata_ = Column("metadata", JSON, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Relationships
    cctv_source = relationship("CCTVSource", back_populates="crowd_records")
    location = relationship("Location", back_populates="crowd_records")

    def __repr__(self) -> str:
        return (
            f"<CrowdRecord(id={self.id}, persons={self.person_count}, "
            f"level='{self.crowd_level}')>"
        )

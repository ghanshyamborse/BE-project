"""
CCTV Source model.
==================
Represents recorded video sources (traffic or crowd).
Designed to work with recorded videos; architecture supports
future live-CCTV integration as future scope.
"""

from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship

from app.database import Base


class CCTVSource(Base):
    """
    A recorded CCTV video source.

    domain:
    - 'traffic' — processed by ITME
    - 'crowd' — processed by IPSME

    source_type:
    - 'recorded' — pre-recorded video file (current implementation)
    - 'live' — live CCTV stream (future scope)
    """

    __tablename__ = "cctv_sources"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    source_type = Column(String(50), default="recorded", nullable=False)
    video_path = Column(String(500), nullable=True)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)
    domain = Column(String(20), nullable=False, index=True)  # 'traffic' or 'crowd'
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Relationships
    location = relationship("Location", back_populates="cctv_sources")
    traffic_records = relationship("TrafficRecord", back_populates="cctv_source")
    crowd_records = relationship("CrowdRecord", back_populates="cctv_source")
    event_monitoring = relationship("EventMonitoring", back_populates="cctv_source")

    def __repr__(self) -> str:
        return f"<CCTVSource(id={self.id}, name='{self.name}', domain='{self.domain}')>"

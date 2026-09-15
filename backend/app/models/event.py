"""
Event and Event Monitoring models.
===================================
Supports temporary events (festivals, rallies, etc.) created through
the Government Dashboard. Events reuse the existing IPSME pipeline
via the EventMonitoring junction table.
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
from sqlalchemy.dialects.postgresql import JSON
from sqlalchemy.orm import relationship

from app.database import Base


class Event(Base):
    """
    A temporary event configured by an administrator.

    Workflow:
    1. Admin creates event → status='planned'
    2. Admin assigns CCTV sources → EventMonitoring records created
    3. Admin activates monitoring → status='active'
    4. IPSME pipeline processes assigned sources
    5. Event concludes → status='completed'

    event_type: religious_festival, music_festival, cultural_programme,
                sports_event, political_rally, exhibition, public_function, fair
    status: planned, active, completed, cancelled
    """

    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    event_type = Column(String(50), nullable=False, index=True)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)
    start_time = Column(DateTime(timezone=True), nullable=False)
    end_time = Column(DateTime(timezone=True), nullable=False)
    expected_crowd = Column(Integer, nullable=True)
    status = Column(String(20), default="planned", nullable=False, index=True)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    description = Column(Text, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    updated_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Relationships
    location = relationship("Location", back_populates="events")
    creator = relationship("User", back_populates="created_events")
    event_monitoring = relationship("EventMonitoring", back_populates="event")
    crowd_predictions = relationship("CrowdPrediction", back_populates="event")

    def __repr__(self) -> str:
        return f"<Event(id={self.id}, name='{self.name}', status='{self.status}')>"


class EventMonitoring(Base):
    """
    Junction table linking events to CCTV sources.
    Allows an event to be monitored by multiple CCTV sources
    and a CCTV source to be reused across different events.
    """

    __tablename__ = "event_monitoring"

    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    cctv_source_id = Column(Integer, ForeignKey("cctv_sources.id"), nullable=False)
    is_active = Column(Boolean, default=False, nullable=False)
    activated_at = Column(DateTime(timezone=True), nullable=True)
    deactivated_at = Column(DateTime(timezone=True), nullable=True)
    latest_metrics = Column(JSON, nullable=True)

    # Relationships
    event = relationship("Event", back_populates="event_monitoring")
    cctv_source = relationship("CCTVSource", back_populates="event_monitoring")

    def __repr__(self) -> str:
        return (
            f"<EventMonitoring(event_id={self.event_id}, "
            f"cctv_id={self.cctv_source_id}, active={self.is_active})>"
        )

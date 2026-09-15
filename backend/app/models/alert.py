"""
Alert model.
=============
Stores system-generated alerts for traffic and crowd conditions.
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


class Alert(Base):
    """
    System alert/notification.

    alert_type: congestion, crowd_warning, risk_warning, event_alert, system
    severity: info, warning, critical
    domain: traffic, crowd, system
    """

    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    alert_type = Column(String(50), nullable=False, index=True)
    severity = Column(String(20), nullable=False, index=True)
    domain = Column(String(20), nullable=False, index=True)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=True)
    title = Column(String(255), nullable=False)
    message = Column(Text, nullable=True)
    is_read = Column(Boolean, default=False, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Relationships
    location = relationship("Location", back_populates="alerts")
    user = relationship("User", back_populates="alerts")

    def __repr__(self) -> str:
        return (
            f"<Alert(id={self.id}, type='{self.alert_type}', "
            f"severity='{self.severity}')>"
        )

"""
Report model.
==============
Stores generated reports for traffic and crowd analytics.
"""

from datetime import datetime, timezone

from sqlalchemy import (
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


class Report(Base):
    """
    Generated analytical report.

    report_type: daily_summary, weekly_summary, incident_report,
                 event_report, custom
    domain: traffic, crowd, combined
    period: daily, weekly, monthly, custom
    """

    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    report_type = Column(String(50), nullable=False, index=True)
    domain = Column(String(20), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    report_data = Column(JSON, nullable=True)
    period = Column(String(20), nullable=True)
    period_start = Column(DateTime(timezone=True), nullable=True)
    period_end = Column(DateTime(timezone=True), nullable=True)
    generated_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Relationships
    generated_by_user = relationship("User", back_populates="generated_reports")

    def __repr__(self) -> str:
        return f"<Report(id={self.id}, type='{self.report_type}', title='{self.title}')>"

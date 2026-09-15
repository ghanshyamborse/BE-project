"""
Prediction models.
==================
Stores ML prediction outputs for traffic congestion and crowd conditions.
Kept separate from raw CV detection records to clearly distinguish
detected/calculated values from ML predicted values.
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


class TrafficPrediction(Base):
    """
    ML prediction for traffic congestion.

    predicted_level: low, moderate, high
    features_used: JSON snapshot of feature vector used for prediction
    model_version: identifies which model version produced this prediction
    """

    __tablename__ = "traffic_predictions"

    id = Column(Integer, primary_key=True, index=True)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)
    predicted_for = Column(DateTime(timezone=True), nullable=False)
    predicted_level = Column(String(20), nullable=False)  # low, moderate, high
    confidence = Column(Float, nullable=True)
    features_used = Column(JSON, nullable=True)
    model_version = Column(String(50), nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Relationships
    location = relationship("Location", back_populates="traffic_predictions")

    def __repr__(self) -> str:
        return (
            f"<TrafficPrediction(id={self.id}, level='{self.predicted_level}', "
            f"confidence={self.confidence})>"
        )


class CrowdPrediction(Base):
    """
    ML prediction for crowd conditions and risk estimation.

    predicted_level: normal, moderate, high
    risk_level: low, moderate, high
    """

    __tablename__ = "crowd_predictions"

    id = Column(Integer, primary_key=True, index=True)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=True)
    predicted_for = Column(DateTime(timezone=True), nullable=False)
    predicted_level = Column(String(20), nullable=False)  # normal, moderate, high
    risk_level = Column(String(20), nullable=True)        # low, moderate, high
    confidence = Column(Float, nullable=True)
    features_used = Column(JSON, nullable=True)
    model_version = Column(String(50), nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Relationships
    location = relationship("Location", back_populates="crowd_predictions")
    event = relationship("Event", back_populates="crowd_predictions")

    def __repr__(self) -> str:
        return (
            f"<CrowdPrediction(id={self.id}, level='{self.predicted_level}', "
            f"risk='{self.risk_level}')>"
        )

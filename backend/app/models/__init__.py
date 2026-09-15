"""
SQLAlchemy ORM Models — Package Init
=====================================
Imports all models so Alembic and the application can discover them.
"""

from app.models.user import User, Role
from app.models.location import Location
from app.models.cctv_source import CCTVSource
from app.models.traffic import TrafficRecord
from app.models.crowd import CrowdRecord
from app.models.weather import WeatherRecord
from app.models.prediction import TrafficPrediction, CrowdPrediction
from app.models.event import Event, EventMonitoring
from app.models.alert import Alert
from app.models.route import Route
from app.models.report import Report

__all__ = [
    "User",
    "Role",
    "Location",
    "CCTVSource",
    "TrafficRecord",
    "CrowdRecord",
    "WeatherRecord",
    "TrafficPrediction",
    "CrowdPrediction",
    "Event",
    "EventMonitoring",
    "Alert",
    "Route",
    "Report",
]

"""
Dashboard schemas.
===================
Aggregated statistics for Government and Citizen dashboards.
"""

from pydantic import BaseModel


class DashboardStats(BaseModel):
    """Overview statistics for the Government Dashboard."""
    total_locations: int = 0
    active_cctv_sources: int = 0
    total_traffic_records: int = 0
    total_crowd_records: int = 0
    active_events: int = 0
    unread_alerts: int = 0
    latest_traffic_level: str | None = None
    latest_crowd_level: str | None = None
    locations_by_type: dict = {}
    recent_alerts: list = []


class CitizenDashboardStats(BaseModel):
    """Overview statistics for the Citizen Dashboard."""
    traffic_status_summary: dict = {}
    crowd_status_summary: dict = {}
    active_public_events: list = []
    congested_locations: list = []
    safe_locations: list = []

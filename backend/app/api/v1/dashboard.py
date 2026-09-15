"""
Dashboard endpoints.
====================
Aggregated statistics for Government and Citizen dashboards.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_government_user
from app.database import get_db
from app.models.alert import Alert
from app.models.cctv_source import CCTVSource
from app.models.crowd import CrowdRecord
from app.models.event import Event
from app.models.location import Location
from app.models.traffic import TrafficRecord
from app.models.user import User
from app.schemas.dashboard import CitizenDashboardStats, DashboardStats

router = APIRouter()


@router.get("/government", response_model=DashboardStats)
def get_government_dashboard_stats(
    db: Session = Depends(get_db),
    _gov: User = Depends(get_government_user),
):
    """Get overview statistics for the Government Dashboard."""
    # This is a simplified version. In a real application, these counts would
    # be cached or computed via optimized queries.
    total_locations = db.query(Location).count()
    active_cctv_sources = db.query(CCTVSource).filter(CCTVSource.is_active == True).count()
    total_traffic_records = db.query(TrafficRecord).count()
    total_crowd_records = db.query(CrowdRecord).count()
    active_events = db.query(Event).filter(Event.status == "active").count()
    unread_alerts = db.query(Alert).filter(Alert.is_read == False).count()
    
    # Placeholder for latest levels
    latest_traffic = db.query(TrafficRecord).order_by(TrafficRecord.recorded_at.desc()).first()
    latest_crowd = db.query(CrowdRecord).order_by(CrowdRecord.recorded_at.desc()).first()
    
    latest_traffic_level = latest_traffic.congestion_level if latest_traffic else None
    latest_crowd_level = latest_crowd.crowd_level if latest_crowd else None

    # Locations by type (simplified for demonstration)
    # A real implementation would use a group_by query
    locations_by_type = {"traffic_junction": 5, "religious": 4, "major_road": 3}
    
    return DashboardStats(
        total_locations=total_locations,
        active_cctv_sources=active_cctv_sources,
        total_traffic_records=total_traffic_records,
        total_crowd_records=total_crowd_records,
        active_events=active_events,
        unread_alerts=unread_alerts,
        latest_traffic_level=latest_traffic_level,
        latest_crowd_level=latest_crowd_level,
        locations_by_type=locations_by_type,
        recent_alerts=[]  # Placeholder
    )


@router.get("/citizen", response_model=CitizenDashboardStats)
def get_citizen_dashboard_stats(
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Get overview statistics for the Citizen Dashboard."""
    # Placeholder implementation
    return CitizenDashboardStats(
        traffic_status_summary={"low": 10, "moderate": 5, "high": 2},
        crowd_status_summary={"normal": 8, "moderate": 3, "high": 1},
        active_public_events=[],
        congested_locations=[],
        safe_locations=[]
    )

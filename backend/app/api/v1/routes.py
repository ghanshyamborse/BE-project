"""
Route endpoints.
================
Calculate route recommendations using OSMnx via RouteRecommender.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import os
import sys

from app.api.deps import get_current_user
from app.database import get_db
from app.models.route import Route
from app.models.user import User
from app.schemas.route import RouteRequest, RouteResponse
from app.models.traffic import TrafficRecord

# Add project root to sys.path so ai_engine can be imported
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from ai_engine.itme.route_recommender import RouteRecommender

router = APIRouter()
# Instantiate Recommender once
recommender = RouteRecommender()


@router.post("/", response_model=RouteResponse, status_code=status.HTTP_201_CREATED)
def calculate_route(
    request: RouteRequest,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Calculate a route recommendation using OSMnx, considering traffic."""
    
    # 1. Fetch current congestion data to penalize routes
    # In a real system, we'd map this more precisely to graph nodes/edges
    latest_traffic = db.query(TrafficRecord).order_by(TrafficRecord.recorded_at.desc()).limit(10).all()
    congestion_data = {}
    for record in latest_traffic:
        # Example mapping (needs proper spatial mapping to nodes/edges)
        congestion_data[str(record.location_id)] = record.congestion_level
        
    # 2. Get route from recommender
    route_details = recommender.get_route(
        origin_lat=request.origin_lat,
        origin_lon=request.origin_lon,
        dest_lat=request.destination_lat,
        dest_lon=request.destination_lon,
        congestion_data=congestion_data
    )
    
    if route_details["distance_km"] == 0:
         raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Could not calculate route.")

    # 3. Save to database
    route = Route(
        origin_location_id=request.origin_location_id,
        destination_location_id=request.destination_location_id,
        distance_km=route_details["distance_km"],
        estimated_time_min=route_details["estimated_time_min"],
        congestion_status=route_details["congestion_status"],
        route_geometry=route_details["route_geometry"],
        waypoints=route_details["waypoints"]
    )
    db.add(route)
    db.commit()
    db.refresh(route)
    
    return route


@router.get("/{route_id}", response_model=RouteResponse)
def get_route(
    route_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Get a specific route recommendation by ID."""
    route = db.query(Route).filter(Route.id == route_id).first()
    if not route:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Route not found.")
    return route

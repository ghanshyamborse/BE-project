"""
Location endpoints.
====================
CRUD for monitoring locations with spatial queries.
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_government_user
from app.database import get_db
from app.models.location import Location
from app.models.user import User
from app.schemas.location import (
    LocationCreate,
    LocationListResponse,
    LocationResponse,
    LocationUpdate,
)
from app.utils.helpers import wkt_point

router = APIRouter()


@router.get("/", response_model=LocationListResponse)
def list_locations(
    skip: int = 0,
    limit: int = 100,
    type: str | None = Query(None, description="Filter by location type"),
    active_only: bool = True,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """List monitoring locations with optional filtering."""
    query = db.query(Location)

    if active_only:
        query = query.filter(Location.is_active == True)
    if type:
        query = query.filter(Location.type == type)

    total = query.count()
    locations = query.offset(skip).limit(limit).all()

    return LocationListResponse(
        locations=[
            LocationResponse(
                id=loc.id,
                name=loc.name,
                type=loc.type,
                address=loc.address,
                city=loc.city,
                latitude=None,  # Will be populated from geometry in service layer
                longitude=None,
                description=loc.description,
                is_permanent=loc.is_permanent,
                is_active=loc.is_active,
                created_at=loc.created_at,
            )
            for loc in locations
        ],
        total=total,
    )


@router.get("/{location_id}", response_model=LocationResponse)
def get_location(
    location_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Get a specific location by ID."""
    location = db.query(Location).filter(Location.id == location_id).first()
    if not location:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Location not found.")

    return LocationResponse(
        id=location.id,
        name=location.name,
        type=location.type,
        address=location.address,
        city=location.city,
        latitude=None,
        longitude=None,
        description=location.description,
        is_permanent=location.is_permanent,
        is_active=location.is_active,
        created_at=location.created_at,
    )


@router.post("/", response_model=LocationResponse, status_code=status.HTTP_201_CREATED)
def create_location(
    data: LocationCreate,
    db: Session = Depends(get_db),
    _gov: User = Depends(get_government_user),
):
    """Create a new monitoring location (government/admin only)."""
    location = Location(
        name=data.name,
        type=data.type,
        address=data.address,
        city=data.city,
        description=data.description,
        is_permanent=data.is_permanent,
    )

    # Set PostGIS geometry if coordinates provided
    if data.latitude is not None and data.longitude is not None:
        location.coordinates = wkt_point(data.latitude, data.longitude)

    db.add(location)
    db.commit()
    db.refresh(location)

    return LocationResponse(
        id=location.id,
        name=location.name,
        type=location.type,
        address=location.address,
        city=location.city,
        latitude=data.latitude,
        longitude=data.longitude,
        description=location.description,
        is_permanent=location.is_permanent,
        is_active=location.is_active,
        created_at=location.created_at,
    )


@router.patch("/{location_id}", response_model=LocationResponse)
def update_location(
    location_id: int,
    data: LocationUpdate,
    db: Session = Depends(get_db),
    _gov: User = Depends(get_government_user),
):
    """Update a location (government/admin only)."""
    location = db.query(Location).filter(Location.id == location_id).first()
    if not location:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Location not found.")

    update_data = data.model_dump(exclude_unset=True)

    # Handle coordinate update
    lat = update_data.pop("latitude", None)
    lon = update_data.pop("longitude", None)
    if lat is not None and lon is not None:
        location.coordinates = wkt_point(lat, lon)

    for field, value in update_data.items():
        setattr(location, field, value)

    db.commit()
    db.refresh(location)

    return LocationResponse(
        id=location.id,
        name=location.name,
        type=location.type,
        address=location.address,
        city=location.city,
        latitude=lat,
        longitude=lon,
        description=location.description,
        is_permanent=location.is_permanent,
        is_active=location.is_active,
        created_at=location.created_at,
    )

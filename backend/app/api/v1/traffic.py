"""
Traffic record endpoints.
=========================
CRUD for ITME analysis results.
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_government_user
from app.database import get_db
from app.models.traffic import TrafficRecord
from app.models.user import User
from app.schemas.traffic import TrafficRecordCreate, TrafficRecordResponse
from app.utils.validators import VALID_TRAFFIC_LEVELS

router = APIRouter()


@router.get("/", response_model=list[TrafficRecordResponse])
def list_traffic_records(
    skip: int = 0,
    limit: int = 100,
    location_id: int | None = Query(None, description="Filter by location"),
    cctv_source_id: int | None = Query(None, description="Filter by CCTV source"),
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """List traffic records with optional filters."""
    query = db.query(TrafficRecord)
    if location_id:
        query = query.filter(TrafficRecord.location_id == location_id)
    if cctv_source_id:
        query = query.filter(TrafficRecord.cctv_source_id == cctv_source_id)
    
    return query.order_by(TrafficRecord.recorded_at.desc()).offset(skip).limit(limit).all()


@router.post("/", response_model=TrafficRecordResponse, status_code=status.HTTP_201_CREATED)
def create_traffic_record(
    data: TrafficRecordCreate,
    db: Session = Depends(get_db),
    _gov: User = Depends(get_government_user),
):
    """Create a new traffic record (called internally by ITME pipeline)."""
    if data.congestion_level and data.congestion_level not in VALID_TRAFFIC_LEVELS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid congestion level. Must be one of: {', '.join(VALID_TRAFFIC_LEVELS)}",
        )

    record = TrafficRecord(
        cctv_source_id=data.cctv_source_id,
        location_id=data.location_id,
        recorded_at=data.recorded_at,
        vehicle_count=data.vehicle_count,
        vehicle_classes=data.vehicle_classes,
        vehicle_density=data.vehicle_density,
        traffic_flow=data.traffic_flow,
        congestion_level=data.congestion_level,
        metadata_=data.metadata,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.get("/{record_id}", response_model=TrafficRecordResponse)
def get_traffic_record(
    record_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Get a specific traffic record by ID."""
    record = db.query(TrafficRecord).filter(TrafficRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Traffic record not found.")
    return record

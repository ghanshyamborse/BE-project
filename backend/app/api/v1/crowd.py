"""
Crowd record endpoints.
=======================
CRUD for IPSME analysis results.
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_government_user
from app.database import get_db
from app.models.crowd import CrowdRecord
from app.models.user import User
from app.schemas.crowd import CrowdRecordCreate, CrowdRecordResponse
from app.utils.validators import VALID_CROWD_LEVELS

router = APIRouter()


@router.get("/", response_model=list[CrowdRecordResponse])
def list_crowd_records(
    skip: int = 0,
    limit: int = 100,
    location_id: int | None = Query(None, description="Filter by location"),
    cctv_source_id: int | None = Query(None, description="Filter by CCTV source"),
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """List crowd records with optional filters."""
    query = db.query(CrowdRecord)
    if location_id:
        query = query.filter(CrowdRecord.location_id == location_id)
    if cctv_source_id:
        query = query.filter(CrowdRecord.cctv_source_id == cctv_source_id)
    
    return query.order_by(CrowdRecord.recorded_at.desc()).offset(skip).limit(limit).all()


@router.post("/", response_model=CrowdRecordResponse, status_code=status.HTTP_201_CREATED)
def create_crowd_record(
    data: CrowdRecordCreate,
    db: Session = Depends(get_db),
    _gov: User = Depends(get_government_user),
):
    """Create a new crowd record (called internally by IPSME pipeline)."""
    if data.crowd_level and data.crowd_level not in VALID_CROWD_LEVELS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid crowd level. Must be one of: {', '.join(VALID_CROWD_LEVELS)}",
        )

    record = CrowdRecord(
        cctv_source_id=data.cctv_source_id,
        location_id=data.location_id,
        recorded_at=data.recorded_at,
        person_count=data.person_count,
        crowd_density=data.crowd_density,
        crowd_flow=data.crowd_flow,
        growth_rate=data.growth_rate,
        movement_patterns=data.movement_patterns,
        crowd_level=data.crowd_level,
        metadata_=data.metadata,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.get("/{record_id}", response_model=CrowdRecordResponse)
def get_crowd_record(
    record_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Get a specific crowd record by ID."""
    record = db.query(CrowdRecord).filter(CrowdRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Crowd record not found.")
    return record

"""
CCTV Source endpoints.
=======================
Manage recorded video sources for traffic and crowd analysis.
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_government_user
from app.database import get_db
from app.models.cctv_source import CCTVSource
from app.models.user import User
from app.schemas.cctv_source import CCTVSourceCreate, CCTVSourceResponse, CCTVSourceUpdate
from app.utils.validators import VALID_DOMAINS, validate_video_path

router = APIRouter()


@router.get("/", response_model=list[CCTVSourceResponse])
def list_cctv_sources(
    domain: str | None = Query(None, description="Filter by domain: traffic or crowd"),
    active_only: bool = True,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """List CCTV sources with optional domain filtering."""
    query = db.query(CCTVSource)
    if active_only:
        query = query.filter(CCTVSource.is_active == True)
    if domain:
        query = query.filter(CCTVSource.domain == domain)
    return query.all()


@router.post("/", response_model=CCTVSourceResponse, status_code=status.HTTP_201_CREATED)
def create_cctv_source(
    data: CCTVSourceCreate,
    db: Session = Depends(get_db),
    _gov: User = Depends(get_government_user),
):
    """Register a new CCTV/video source (government/admin only)."""
    if data.domain not in VALID_DOMAINS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid domain. Must be one of: {', '.join(VALID_DOMAINS)}",
        )

    if data.video_path and not validate_video_path(data.video_path):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unsupported video format. Supported: .mp4, .avi, .mkv, .mov, .wmv, .flv",
        )

    source = CCTVSource(**data.model_dump())
    db.add(source)
    db.commit()
    db.refresh(source)
    return source


@router.get("/{source_id}", response_model=CCTVSourceResponse)
def get_cctv_source(
    source_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Get a specific CCTV source."""
    source = db.query(CCTVSource).filter(CCTVSource.id == source_id).first()
    if not source:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="CCTV source not found.")
    return source


@router.patch("/{source_id}", response_model=CCTVSourceResponse)
def update_cctv_source(
    source_id: int,
    data: CCTVSourceUpdate,
    db: Session = Depends(get_db),
    _gov: User = Depends(get_government_user),
):
    """Update a CCTV source (government/admin only)."""
    source = db.query(CCTVSource).filter(CCTVSource.id == source_id).first()
    if not source:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="CCTV source not found.")

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(source, field, value)

    db.commit()
    db.refresh(source)
    return source

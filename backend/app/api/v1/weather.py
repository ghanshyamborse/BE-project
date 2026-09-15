"""
Weather endpoints.
==================
View weather records (usually fetched by a background job or ITME pipeline).
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.database import get_db
from app.models.weather import WeatherRecord
from app.models.user import User
from app.schemas.weather import WeatherRecordResponse

router = APIRouter()


@router.get("/", response_model=list[WeatherRecordResponse])
def list_weather_records(
    skip: int = 0,
    limit: int = 100,
    location_id: int | None = Query(None, description="Filter by location"),
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """List weather records."""
    query = db.query(WeatherRecord)
    if location_id:
        query = query.filter(WeatherRecord.location_id == location_id)
    
    return query.order_by(WeatherRecord.recorded_at.desc()).offset(skip).limit(limit).all()


@router.get("/{record_id}", response_model=WeatherRecordResponse)
def get_weather_record(
    record_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Get a specific weather record by ID."""
    record = db.query(WeatherRecord).filter(WeatherRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Weather record not found.")
    return record

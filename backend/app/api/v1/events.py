"""
Event management endpoints.
===========================
CRUD for temporary events.
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_government_user
from app.database import get_db
from app.models.event import Event, EventMonitoring
from app.models.user import User
from app.schemas.event import (
    EventCreate,
    EventMonitoringCreate,
    EventMonitoringResponse,
    EventResponse,
    EventUpdate,
)
from app.utils.validators import VALID_EVENT_STATUSES, VALID_EVENT_TYPES

router = APIRouter()


@router.get("/", response_model=list[EventResponse])
def list_events(
    skip: int = 0,
    limit: int = 100,
    status_: str | None = Query(None, alias="status", description="Filter by status"),
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """List events."""
    query = db.query(Event)
    if status_:
        if status_ not in VALID_EVENT_STATUSES:
             raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid status. Must be one of: {', '.join(VALID_EVENT_STATUSES)}",
            )
        query = query.filter(Event.status == status_)
    
    return query.order_by(Event.start_time.asc()).offset(skip).limit(limit).all()


@router.post("/", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
def create_event(
    data: EventCreate,
    db: Session = Depends(get_db),
    gov: User = Depends(get_government_user),
):
    """Create a new temporary event."""
    if data.event_type not in VALID_EVENT_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid event type. Must be one of: {', '.join(VALID_EVENT_TYPES)}",
        )

    event = Event(
        name=data.name,
        event_type=data.event_type,
        location_id=data.location_id,
        start_time=data.start_time,
        end_time=data.end_time,
        expected_crowd=data.expected_crowd,
        description=data.description,
        created_by=gov.id,
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


@router.get("/{event_id}", response_model=EventResponse)
def get_event(
    event_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Get a specific event by ID."""
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found.")
    return event


@router.patch("/{event_id}", response_model=EventResponse)
def update_event(
    event_id: int,
    data: EventUpdate,
    db: Session = Depends(get_db),
    _gov: User = Depends(get_government_user),
):
    """Update an event."""
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found.")

    if data.event_type and data.event_type not in VALID_EVENT_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid event type. Must be one of: {', '.join(VALID_EVENT_TYPES)}",
        )
    if data.status and data.status not in VALID_EVENT_STATUSES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid status. Must be one of: {', '.join(VALID_EVENT_STATUSES)}",
        )

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(event, field, value)

    db.commit()
    db.refresh(event)
    return event


@router.post("/{event_id}/monitoring", response_model=EventMonitoringResponse, status_code=status.HTTP_201_CREATED)
def assign_cctv_to_event(
    event_id: int,
    data: EventMonitoringCreate,
    db: Session = Depends(get_db),
    _gov: User = Depends(get_government_user),
):
    """Assign a CCTV source to an event."""
    if event_id != data.event_id:
         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Path ID and body ID mismatch.")

    monitoring = EventMonitoring(
        event_id=data.event_id,
        cctv_source_id=data.cctv_source_id,
    )
    db.add(monitoring)
    db.commit()
    db.refresh(monitoring)
    return monitoring


@router.get("/{event_id}/monitoring", response_model=list[EventMonitoringResponse])
def list_event_monitoring(
    event_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """List CCTV sources assigned to an event."""
    return db.query(EventMonitoring).filter(EventMonitoring.event_id == event_id).all()

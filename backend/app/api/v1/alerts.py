"""
Alert endpoints.
================
View and manage system alerts.
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_government_user
from app.database import get_db
from app.models.alert import Alert
from app.models.user import User
from app.schemas.alert import AlertCreate, AlertResponse
from app.utils.validators import VALID_DOMAINS, VALID_SEVERITIES

router = APIRouter()


@router.get("/", response_model=list[AlertResponse])
def list_alerts(
    skip: int = 0,
    limit: int = 100,
    domain: str | None = Query(None, description="Filter by domain"),
    severity: str | None = Query(None, description="Filter by severity"),
    unread_only: bool = False,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """List alerts with optional filters."""
    query = db.query(Alert)
    
    if domain:
        query = query.filter(Alert.domain == domain)
    if severity:
        query = query.filter(Alert.severity == severity)
    if unread_only:
        query = query.filter(Alert.is_read == False)
        
    return query.order_by(Alert.created_at.desc()).offset(skip).limit(limit).all()


@router.post("/", response_model=AlertResponse, status_code=status.HTTP_201_CREATED)
def create_alert(
    data: AlertCreate,
    db: Session = Depends(get_db),
    _gov: User = Depends(get_government_user),
):
    """Create a new alert."""
    if data.domain not in VALID_DOMAINS and data.domain != "system":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid domain. Must be one of: {', '.join(VALID_DOMAINS)}, system",
        )
    if data.severity not in VALID_SEVERITIES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid severity. Must be one of: {', '.join(VALID_SEVERITIES)}",
        )

    alert = Alert(
        alert_type=data.alert_type,
        severity=data.severity,
        domain=data.domain,
        location_id=data.location_id,
        event_id=data.event_id,
        title=data.title,
        message=data.message,
        user_id=data.user_id,
    )
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return alert


@router.patch("/{alert_id}/read", response_model=AlertResponse)
def mark_alert_read(
    alert_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Mark an alert as read."""
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Alert not found.")
    
    alert.is_read = True
    db.commit()
    db.refresh(alert)
    return alert

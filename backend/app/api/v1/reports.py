"""
Report endpoints.
=================
Generate and view analytics reports.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_government_user
from app.database import get_db
from app.models.report import Report
from app.models.user import User
from app.schemas.report import ReportCreate, ReportResponse

router = APIRouter()


@router.get("/", response_model=list[ReportResponse])
def list_reports(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """List reports."""
    return db.query(Report).order_by(Report.created_at.desc()).offset(skip).limit(limit).all()


@router.post("/", response_model=ReportResponse, status_code=status.HTTP_201_CREATED)
def create_report(
    data: ReportCreate,
    db: Session = Depends(get_db),
    gov: User = Depends(get_government_user),
):
    """Create a new report (placeholder for analytics service)."""
    # Placeholder: In a real implementation, this would call an analytics service
    # to aggregate data and generate the report content.
    report = Report(
        report_type=data.report_type,
        domain=data.domain,
        title=data.title,
        period=data.period,
        period_start=data.period_start,
        period_end=data.period_end,
        generated_by=gov.id,
        report_data={"summary": "This is a placeholder report."}
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    return report


@router.get("/{report_id}", response_model=ReportResponse)
def get_report(
    report_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Get a specific report by ID."""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report not found.")
    return report

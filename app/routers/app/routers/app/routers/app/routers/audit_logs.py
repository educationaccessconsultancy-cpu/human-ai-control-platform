
"""
Audit log management API routes for HUMAN-AI CONTROL.

Developed by AAMUSH TECHNOLOGIES.
Developer: Dr. James K. Mushi, PhD.
"""

from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.audit_log import AuditLog
from app.schemas.audit_log import (
    AuditLogCreate,
    AuditLogUpdate,
    AuditLogResponse,
)

router = APIRouter(
    prefix="/audit-logs",
    tags=["Audit Logs"],
)


@router.post(
    "/",
    response_model=AuditLogResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_audit_log(
    audit_data: AuditLogCreate,
    db: Session = Depends(get_db),
):
    audit_log = AuditLog(
        **audit_data.model_dump()
    )

    try:
        db.add(audit_log)
        db.commit()
        db.refresh(audit_log)
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to create audit log record.",
        )

    return audit_log


@router.get(
    "/",
    response_model=List[AuditLogResponse],
)
def list_audit_logs(
    db: Session = Depends(get_db),
):
    return (
        db.query(AuditLog)
        .order_by(AuditLog.created_at.desc())
        .all()
    )


@router.get(
    "/{audit_id}",
    response_model=AuditLogResponse,
)
def get_audit_log(
    audit_id: UUID,
    db: Session = Depends(get_db),
):
    audit_log = (
        db.query(AuditLog)
        .filter(AuditLog.id == str(audit_id))
        .first()
    )

    if audit_log is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Audit log record not found.",
        )

    return audit_log


@router.patch(
    "/{audit_id}/review",
    response_model=AuditLogResponse,
)
def review_audit_log(
    audit_id: UUID,
    review_data: AuditLogUpdate,
    db: Session = Depends(get_db),
):
    audit_log = (
        db.query(AuditLog)
        .filter(AuditLog.id == str(audit_id))
        .first()
    )

    if audit_log is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Audit log record not found.",
        )

    updates = review_data.model_dump(
        exclude_unset=True
    )

    for field, value in updates.items():
        setattr(audit_log, field, value)

    try:
        db.commit()
        db.refresh(audit_log)
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to update audit log review.",
        )

    return audit_log

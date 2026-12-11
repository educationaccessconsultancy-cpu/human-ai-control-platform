
"""
AI Agent communication management API routes.

HUMAN-AI CONTROL
Developed by AAMUSH TECHNOLOGIES.
Developer: Dr. James K. Mushi, PhD.
"""

from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.communication import Communication
from app.schemas.communication import (
    CommunicationCreate,
    CommunicationUpdate,
    CommunicationResponse,
)


router = APIRouter(
    prefix="/communications",
    tags=["AI Communications"],
)


@router.post(
    "/",
    response_model=CommunicationResponse,
    status_code=status.HTTP_201_CREATED,
)
def record_communication(
    communication_data: CommunicationCreate,
    db: Session = Depends(get_db),
):
    communication = Communication(
        **communication_data.model_dump()
    )

    db.add(communication)
    db.commit()
    db.refresh(communication)

    return communication


@router.get(
    "/",
    response_model=List[CommunicationResponse],
)
def list_communications(
    db: Session = Depends(get_db),
):
    return db.query(Communication).order_by(
        Communication.created_at.desc()
    ).all()


@router.get(
    "/{communication_id}",
    response_model=CommunicationResponse,
)
def get_communication(
    communication_id: UUID,
    db: Session = Depends(get_db),
):
    communication = db.query(Communication).filter(
        Communication.id == str(communication_id)
    ).first()

    if not communication:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Communication record not found.",
        )

    return communication


@router.patch(
    "/{communication_id}/review",
    response_model=CommunicationResponse,
)
def review_communication(
    communication_id: UUID,
    review_data: CommunicationUpdate,
    db: Session = Depends(get_db),
):
    communication = db.query(Communication).filter(
        Communication.id == str(communication_id)
    ).first()

    if not communication:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Communication record not found.",
        )

    updates = review_data.model_dump(exclude_unset=True)

    for field, value in updates.items():
        setattr(communication, field, value)

    db.commit()
    db.refresh(communication)

    return communication

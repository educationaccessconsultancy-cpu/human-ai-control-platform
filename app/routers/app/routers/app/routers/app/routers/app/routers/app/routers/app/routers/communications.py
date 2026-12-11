
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.database import get_db
from app.models.communication import AICommunication
from app.schemas.communication import (
    CommunicationCreate,
    CommunicationUpdate,
    CommunicationResponse,
)


router = APIRouter(
    prefix="/communications",
    tags=["AI Communication Management"],
)


def serialize_communication(record):
    """Convert a communication database record to its response format."""

    return {
        "id": record.id,
        "sender_agent_id": record.sender_agent_id,
        "recipient_agent_id": record.recipient_agent_id,
        "direction": record.direction,
        "classification": record.classification,
        "redacted_content": record.content_preview,
        "review_status": record.review_status,
        "reviewer_id": record.reviewer_id,
        "review_notes": getattr(record, "review_notes", None),
        "created_at": record.recorded_at,
    }


@router.post(
    "/",
    response_model=CommunicationResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_communication(
    communication_data: CommunicationCreate,
    db: Session = Depends(get_db),
):
    """Record a new AI communication."""

    try:
        communication = AICommunication(
            sender_agent_id=communication_data.sender_agent_id,
            recipient_agent_id=communication_data.recipient_agent_id,
            direction=communication_data.direction,
            classification=communication_data.classification,
            content_preview=communication_data.redacted_content,
        )

        db.add(communication)
        db.commit()
        db.refresh(communication)

        return serialize_communication(communication)

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while recording communication.",
        )


@router.get(
    "/",
    response_model=list[CommunicationResponse],
)
def list_communications(
    db: Session = Depends(get_db),
):
    """Retrieve all recorded AI communications."""

    try:
        records = (
            db.query(AICommunication)
            .order_by(AICommunication.recorded_at.desc())
            .all()
        )

        return [
            serialize_communication(record)
            for record in records
        ]

    except SQLAlchemyError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while retrieving communications.",
        )


@router.get(
    "/{communication_id}",
    response_model=CommunicationResponse,
)
def get_communication(
    communication_id: str,
    db: Session = Depends(get_db),
):
    """Retrieve a communication record by ID."""

    try:
        record = (
            db.query(AICommunication)
            .filter(AICommunication.id == communication_id)
            .first()
        )

        if record is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Communication record not found.",
            )

        return serialize_communication(record)

    except SQLAlchemyError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while retrieving communication.",
        )


@router.patch(
    "/{communication_id}",
    response_model=CommunicationResponse,
)
def update_communication(
    communication_id: str,
    communication_data: CommunicationUpdate,
    db: Session = Depends(get_db),
):
    """Update an existing AI communication record."""

    record = (
        db.query(AICommunication)
        .filter(AICommunication.id == communication_id)
        .first()
    )

    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Communication record not found.",
        )

    try:
        if hasattr(communication_data, "model_dump"):
            update_data = communication_data.model_dump(
                exclude_unset=True
            )
        else:
            update_data = communication_data.dict(
                exclude_unset=True
            )

        field_mapping = {
            "redacted_content": "content_preview",
        }

        for field, value in update_data.items():
            target_field = field_mapping.get(field, field)

            if hasattr(record, target_field):
                setattr(record, target_field, value)

        db.commit()
        db.refresh(record)

        return serialize_communication(record)

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while updating communication.",
        )

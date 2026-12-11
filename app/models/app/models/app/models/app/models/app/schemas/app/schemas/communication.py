
from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field, ConfigDict


class CommunicationBase(BaseModel):
    sender_agent_id: str = Field(..., min_length=1, max_length=100)
    recipient_agent_id: str = Field(..., min_length=1, max_length=100)
    direction: str = Field(..., max_length=50)
    classification: str = Field(default="unclassified", max_length=100)
    redacted_content: Optional[str] = None


class CommunicationCreate(CommunicationBase):
    pass


class CommunicationUpdate(BaseModel):
    classification: Optional[str] = None
    review_status: Optional[str] = None
    redacted_content: Optional[str] = None
    reviewer_id: Optional[str] = None
    review_notes: Optional[str] = None


class CommunicationResponse(CommunicationBase):
    id: UUID
    review_status: str
    reviewer_id: Optional[str] = None
    review_notes: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

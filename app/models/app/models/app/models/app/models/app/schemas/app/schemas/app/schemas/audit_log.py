
from datetime import datetime
from typing import Optional, Any
from uuid import UUID

from pydantic import BaseModel, Field, ConfigDict


class AuditLogBase(BaseModel):
    event_type: str = Field(..., min_length=1, max_length=100)
    severity: str = Field(default="info", max_length=50)
    actor_id: Optional[str] = None
    actor_type: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
    description: str = Field(..., min_length=1)
    action: str = Field(..., min_length=1, max_length=150)
    status: str = Field(default="recorded", max_length=50)
    metadata_json: Optional[dict[str, Any]] = None


class AuditLogCreate(AuditLogBase):
    pass


class AuditLogUpdate(BaseModel):
    status: Optional[str] = None
    reviewed_by: Optional[str] = None
    review_notes: Optional[str] = None
    reviewed_at: Optional[datetime] = None


class AuditLogResponse(AuditLogBase):
    id: UUID
    ip_address: Optional[str] = None
    previous_hash: Optional[str] = None
    record_hash: Optional[str] = None
    created_at: datetime
    reviewed_at: Optional[datetime] = None
    reviewed_by: Optional[str] = None
    review_notes: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

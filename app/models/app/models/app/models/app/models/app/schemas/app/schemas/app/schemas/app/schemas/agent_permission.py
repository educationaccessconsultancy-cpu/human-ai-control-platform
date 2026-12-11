
from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field, ConfigDict


class AgentPermissionBase(BaseModel):
    agent_id: str = Field(..., min_length=1, max_length=100)
    permission_type: str = Field(..., min_length=1, max_length=50)
    resource: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    requires_human_approval: bool = False
    approval_notes: Optional[str] = None


class AgentPermissionCreate(AgentPermissionBase):
    granted_by: str = Field(..., min_length=1, max_length=100)
    expires_at: Optional[datetime] = None


class AgentPermissionUpdate(BaseModel):
    permission_type: Optional[str] = None
    resource: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    expires_at: Optional[datetime] = None
    requires_human_approval: Optional[bool] = None
    approval_notes: Optional[str] = None


class AgentPermissionResponse(AgentPermissionBase):
    id: UUID
    status: str
    granted_by: str
    granted_at: datetime
    expires_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None
    revoked_by: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

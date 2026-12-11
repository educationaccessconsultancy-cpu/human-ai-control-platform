
from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field, ConfigDict


class AgentBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    agent_type: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = None
    provider: Optional[str] = Field(default=None, max_length=150)
    model_name: Optional[str] = Field(default=None, max_length=150)


class AgentCreate(AgentBase):
    external_agent_id: str = Field(..., min_length=1, max_length=150)


class AgentUpdate(BaseModel):
    name: Optional[str] = Field(default=None, max_length=150)
    agent_type: Optional[str] = None
    description: Optional[str] = None
    provider: Optional[str] = None
    model_name: Optional[str] = None
    is_active: Optional[bool] = None


class AgentResponse(AgentBase):
    id: UUID
    external_agent_id: str
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

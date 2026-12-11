
"""
AI Agent data model for HUMAN-AI CONTROL.

Developed by AAMUSH TECHNOLOGIES.
Developer: Dr. James K. Mushi, PhD.
"""

from datetime import datetime, timezone
from enum import Enum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field, ConfigDict


class AgentStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"
    ISOLATED = "isolated"


class AgentType(str, Enum):
    AI_ASSISTANT = "ai_assistant"
    AUTONOMOUS_AGENT = "autonomous_agent"
    MULTI_AGENT_SYSTEM = "multi_agent_system"
    CUSTOM = "custom"


class AIAgent(BaseModel):
    """Representation of a registered AI system."""

    model_config = ConfigDict(use_enum_values=True)

    id: UUID = Field(default_factory=uuid4)

    name: str = Field(min_length=2, max_length=120)

    provider: str = Field(min_length=2, max_length=120)

    agent_type: AgentType = AgentType.CUSTOM

    description: str | None = Field(
        default=None,
        max_length=1000
    )

    status: AgentStatus = AgentStatus.INACTIVE

    registered_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    last_activity: datetime | None = None

    authorised: bool = False

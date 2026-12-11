
"""
AI Agent data model for HUMAN-AI CONTROL.

Developed by AAMUSH TECHNOLOGIES.
Developer: Dr. James K. Mushi, PhD.
"""

from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4

from sqlalchemy import (
    Column,
    String,
    Boolean,
    DateTime,
    Text,
    Enum as SQLAlchemyEnum,
)

from app.database import Base


class AgentStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"
    ISOLATED = "isolated"


class Agent(Base):
    __tablename__ = "agents"

    id = Column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
        index=True,
    )

    external_agent_id = Column(
        String(150),
        unique=True,
        nullable=False,
        index=True,
    )

    name = Column(String(150), nullable=False)

    agent_type = Column(String(100), nullable=False)

    description = Column(Text, nullable=True)

    provider = Column(String(150), nullable=True)

    model_name = Column(String(150), nullable=True)

    status = Column(
        SQLAlchemyEnum(AgentStatus),
        default=AgentStatus.ACTIVE,
        nullable=False,
    )

    is_active = Column(
        Boolean,
        default=True,
        nullable=False,
    )

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    updated_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=True,
    )



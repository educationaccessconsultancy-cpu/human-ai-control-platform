
from datetime import datetime, timezone
from enum import Enum
from typing import Optional
from uuid import uuid4

from sqlalchemy import (
    Column,
    String,
    DateTime,
    Text,
    Enum as SQLAlchemyEnum,
    Index,
)
from sqlalchemy.dialects.sqlite import JSON
from sqlalchemy.orm import relationship

from app.database import Base


class AuditEventType(str, Enum):
    AGENT_ACTION = "agent_action"
    HUMAN_INTERVENTION = "human_intervention"
    COMMUNICATION_REVIEW = "communication_review"
    ACCESS_GRANTED = "access_granted"
    ACCESS_DENIED = "access_denied"
    SECURITY_EVENT = "security_event"
    CONFIGURATION_CHANGE = "configuration_change"
    SYSTEM_EVENT = "system_event"


class AuditSeverity(str, Enum):
    INFO = "info"
    WARNING = "warning"
    HIGH = "high"
    CRITICAL = "critical"


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
        index=True,
    )

    event_type = Column(
        SQLAlchemyEnum(AuditEventType),
        nullable=False,
        index=True,
    )

    severity = Column(
        SQLAlchemyEnum(AuditSeverity),
        default=AuditSeverity.INFO,
        nullable=False,
    )

    actor_id = Column(String(100), nullable=True, index=True)

    actor_type = Column(String(50), nullable=True)

    target_id = Column(String(100), nullable=True, index=True)

    target_type = Column(String(100), nullable=True)

    description = Column(Text, nullable=False)

    action = Column(String(150), nullable=False)

    status = Column(String(50), default="recorded", nullable=False)

    metadata_json = Column(JSON, nullable=True)

    ip_address = Column(String(45), nullable=True)

    user_agent = Column(Text, nullable=True)

    previous_hash = Column(String(128), nullable=True)

    record_hash = Column(String(128), nullable=True, unique=True)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
        index=True,
    )

    reviewed_at = Column(DateTime(timezone=True), nullable=True)

    reviewed_by = Column(String(100), nullable=True)

    review_notes = Column(Text, nullable=True)

    __table_args__ = (
        Index(
            "ix_audit_actor_event",
            "actor_id",
            "event_type",
        ),
        Index(
            "ix_audit_target_event",
            "target_id",
            "event_type",
        ),
    )

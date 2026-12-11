
from datetime import datetime, timezone
from uuid import uuid4
from enum import Enum

from sqlalchemy import (
    Column,
    String,
    Boolean,
    DateTime,
    Text,
    Enum as SQLAlchemyEnum,
    ForeignKey,
    Index,
)

from app.database import Base


class PermissionType(str, Enum):
    READ = "read"
    WRITE = "write"
    EXECUTE = "execute"
    COMMUNICATE = "communicate"
    DELETE = "delete"
    ADMIN = "admin"


class PermissionStatus(str, Enum):
    ACTIVE = "active"
    REVOKED = "revoked"
    SUSPENDED = "suspended"
    EXPIRED = "expired"


class AgentPermission(Base):
    __tablename__ = "agent_permissions"

    id = Column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    agent_id = Column(
        String(100),
        nullable=False,
        index=True,
    )

    permission_type = Column(
        SQLAlchemyEnum(PermissionType),
        nullable=False,
    )

    resource = Column(
        String(255),
        nullable=False,
    )

    description = Column(Text, nullable=True)

    status = Column(
        SQLAlchemyEnum(PermissionStatus),
        default=PermissionStatus.ACTIVE,
        nullable=False,
    )

    granted_by = Column(String(100), nullable=False)

    granted_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    expires_at = Column(DateTime(timezone=True), nullable=True)

    revoked_at = Column(DateTime(timezone=True), nullable=True)

    revoked_by = Column(String(100), nullable=True)

    requires_human_approval = Column(
        Boolean,
        default=False,
        nullable=False,
    )

    approval_notes = Column(Text, nullable=True)

    __table_args__ = (
        Index(
            "ix_agent_permission_status",
            "agent_id",
            "status",
        ),
    )

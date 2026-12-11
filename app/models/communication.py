
"""
AI communication record model for HUMAN-AI CONTROL.

Developed by AAMUSH TECHNOLOGIES.
Developer: Dr. James K. Mushi, PhD.
"""

from datetime import datetime, timezone
from enum import Enum
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field


class CommunicationDirection(str, Enum):
    INBOUND = "inbound"
    OUTBOUND = "outbound"
    INTERNAL = "internal"


class CommunicationClassification(str, Enum):
    ROUTINE = "routine"
    SENSITIVE = "sensitive"
    RESTRICTED = "restricted"
    UNCLASSIFIED = "unclassified"


class ReviewStatus(str, Enum):
    PENDING = "pending"
    REVIEWED = "reviewed"
    FLAGGED = "flagged"
    ESCALATED = "escalated"


class AICommunication(BaseModel):
    """Structured record of an AI-agent communication event."""

    model_config = ConfigDict(use_enum_values=True)

    id: UUID = Field(default_factory=uuid4)

    sender_agent_id: UUID

    recipient_agent_id: UUID | None = None

    direction: CommunicationDirection = (
        CommunicationDirection.INTERNAL
    )

    channel: str = Field(
        default="api",
        min_length=2,
        max_length=80
    )

    content_preview: str | None = Field(
        default=None,
        max_length=2000
    )

    content_hash: str | None = Field(
        default=None,
        max_length=128
    )

    classification: CommunicationClassification = (
        CommunicationClassification.UNCLASSIFIED
    )

    review_status: ReviewStatus = ReviewStatus.PENDING

    detected_anomalies: list[str] = Field(
        default_factory=list,
        max_length=50
    )

    recorded_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    reviewed_at: datetime | None = None

    reviewer_id: UUID | None = None

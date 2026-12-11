
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.database import get_db
from app.models.agent import Agent
from app.schemas.agent import (
    AgentCreate,
    AgentUpdate,
    AgentResponse,
)


router = APIRouter(
    prefix="/agents",
    tags=["AI Agent Management"],
)


def schema_to_dict(schema, exclude_unset=False):
    """Support both Pydantic v1 and v2."""
    if hasattr(schema, "model_dump"):
        return schema.model_dump(exclude_unset=exclude_unset)

    return schema.dict(exclude_unset=exclude_unset)


@router.post(
    "/",
    response_model=AgentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_agent(
    agent_data: AgentCreate,
    db: Session = Depends(get_db),
):
    """Create and register a new AI agent."""

    try:
        agent = Agent(
            **schema_to_dict(agent_data)
        )

        db.add(agent)
        db.commit()
        db.refresh(agent)

        return agent

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while creating AI agent.",
        )


@router.get(
    "/",
    response_model=list[AgentResponse],
)
def list_agents(
    db: Session = Depends(get_db),
):
    """List all registered AI agents."""

    try:
        return (
            db.query(Agent)
            .order_by(Agent.created_at.desc())
            .all()
        )

    except SQLAlchemyError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while retrieving AI agents.",
        )


@router.get(
    "/{agent_id}",
    response_model=AgentResponse,
)
def get_agent(
    agent_id: str,
    db: Session = Depends(get_db),
):
    """Retrieve an AI agent by its ID."""

    agent = (
        db.query(Agent)
        .filter(Agent.id == agent_id)
        .first()
    )

    if agent is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="AI agent not found.",
        )

    return agent


@router.patch(
    "/{agent_id}",
    response_model=AgentResponse,
)
def update_agent(
    agent_id: str,
    agent_data: AgentUpdate,
    db: Session = Depends(get_db),
):
    """Update an existing AI agent."""

    agent = (
        db.query(Agent)
        .filter(Agent.id == agent_id)
        .first()
    )

    if agent is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="AI agent not found.",
        )

    try:
        update_data = schema_to_dict(
            agent_data,
            exclude_unset=True,
        )

        for field, value in update_data.items():
            setattr(agent, field, value)

        db.commit()
        db.refresh(agent)

        return agent

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while updating AI agent.",
        )

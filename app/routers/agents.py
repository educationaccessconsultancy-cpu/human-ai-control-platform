
"""
AI Agent management API routes for HUMAN-AI CONTROL.

Developed by AAMUSH TECHNOLOGIES.
Developer: Dr. James K. Mushi, PhD.
"""

from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.agent import Agent, AgentStatus
from app.schemas.agent import (
    AgentCreate,
    AgentUpdate,
    AgentResponse,
)


router = APIRouter(
    prefix="/agents",
    tags=["AI Agents"],
)


@router.post(
    "/",
    response_model=AgentResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_agent(
    agent_data: AgentCreate,
    db: Session = Depends(get_db),
):
    existing_agent = db.query(Agent).filter(
        Agent.external_agent_id == agent_data.external_agent_id
    ).first()

    if existing_agent:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An agent with this external ID already exists.",
        )

    new_agent = Agent(
        **agent_data.model_dump()
    )

    db.add(new_agent)
    db.commit()
    db.refresh(new_agent)

    return new_agent


@router.get(
    "/",
    response_model=List[AgentResponse],
)
def list_agents(
    db: Session = Depends(get_db),
):
    return db.query(Agent).order_by(
        Agent.created_at.desc()
    ).all()


@router.get(
    "/{agent_id}",
    response_model=AgentResponse,
)
def get_agent(
    agent_id: UUID,
    db: Session = Depends(get_db),
):
    agent = db.query(Agent).filter(
        Agent.id == str(agent_id)
    ).first()

    if not agent:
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
    agent_id: UUID,
    agent_data: AgentUpdate,
    db: Session = Depends(get_db),
):
    agent = db.query(Agent).filter(
        Agent.id == str(agent_id)
    ).first()

    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="AI agent not found.",
        )

    updates = agent_data.model_dump(exclude_unset=True)

    if updates.get("is_active") is True:
        updates["status"] = AgentStatus.ACTIVE

    elif updates.get("is_active") is False:
        updates["status"] = AgentStatus.INACTIVE

    for field, value in updates.items():
        setattr(agent, field, value)

    db.commit()
    db.refresh(agent)

    return agent


@router.post(
    "/{agent_id}/suspend",
    response_model=AgentResponse,
)
def suspend_agent(
    agent_id: UUID,
    db: Session = Depends(get_db),
):
    agent = db.query(Agent).filter(
        Agent.id == str(agent_id)
    ).first()

    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="AI agent not found.",
        )

    agent.status = AgentStatus.SUSPENDED
    agent.is_active = False

    db.commit()
    db.refresh(agent)

    return agent


@router.post(
    "/{agent_id}/isolate",
    response_model=AgentResponse,
)
def isolate_agent(
    agent_id: UUID,
    db: Session = Depends(get_db),
):
    agent = db.query(Agent).filter(
        Agent.id == str(agent_id)
    ).first()

    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="AI agent not found.",
        )

    agent.status = AgentStatus.ISOLATED
    agent.is_active = False

    db.commit()
    db.refresh(agent)

    return agent

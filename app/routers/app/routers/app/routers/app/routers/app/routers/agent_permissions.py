
"""
Agent permission management API routes for HUMAN-AI CONTROL.

Developed by AAMUSH TECHNOLOGIES.
Developer: Dr. James K. Mushi, PhD.
"""

from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.agent_permission import AgentPermission
from app.schemas.agent_permission import (
    AgentPermissionCreate,
    AgentPermissionUpdate,
    AgentPermissionResponse,
)

router = APIRouter(
    prefix="/agent-permissions",
    tags=["Agent Permissions"],
)


@router.post(
    "/",
    response_model=AgentPermissionResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_agent_permission(
    permission_data: AgentPermissionCreate,
    db: Session = Depends(get_db),
):
    permission = AgentPermission(
        **permission_data.model_dump()
    )

    try:
        db.add(permission)
        db.commit()
        db.refresh(permission)
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to create agent permission.",
        )

    return permission


@router.get(
    "/",
    response_model=List[AgentPermissionResponse],
)
def list_agent_permissions(
    db: Session = Depends(get_db),
):
    return (
        db.query(AgentPermission)
        .order_by(AgentPermission.created_at.desc())
        .all()
    )


@router.get(
    "/{permission_id}",
    response_model=AgentPermissionResponse,
)
def get_agent_permission(
    permission_id: UUID,
    db: Session = Depends(get_db),
):
    permission = (
        db.query(AgentPermission)
        .filter(AgentPermission.id == str(permission_id))
        .first()
    )

    if permission is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agent permission not found.",
        )

    return permission


@router.patch(
    "/{permission_id}",
    response_model=AgentPermissionResponse,
)
def update_agent_permission(
    permission_id: UUID,
    permission_data: AgentPermissionUpdate,
    db: Session = Depends(get_db),
):
    permission = (
        db.query(AgentPermission)
        .filter(AgentPermission.id == str(permission_id))
        .first()
    )

    if permission is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agent permission not found.",
        )

    updates = permission_data.model_dump(
        exclude_unset=True
    )

    for field, value in updates.items():
        setattr(permission, field, value)

    try:
        db.commit()
        db.refresh(permission)
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to update agent permission.",
        )

    return permission

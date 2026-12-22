"""
Alerts Endpoints
"""

from typing import Optional

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.alert import AlertLevel, AlertStatus
from app.models.user import User
from app.schemas.alert import AlertCreate, AlertResponse, AlertUpdate
from app.services import alert_service

router = APIRouter()


@router.get("/", response_model=dict)
async def list_alerts(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    alert_status: Optional[AlertStatus] = Query(None, alias="status"),
    level: Optional[AlertLevel] = None,
    alert_type: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List alerts with pagination and filters"""
    items, total = await alert_service.list_alerts(
        db, skip, limit, alert_status, level, alert_type
    )
    return {
        "items": [AlertResponse.model_validate(a) for a in items],
        "total": total,
        "skip": skip,
        "limit": limit,
    }


@router.post("/", response_model=AlertResponse, status_code=status.HTTP_201_CREATED)
async def create_alert(
    data: AlertCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Create a new alert"""
    alert = await alert_service.create_alert(db, data, user=current_user)
    await db.commit()
    return alert


@router.get("/{alert_id}", response_model=AlertResponse)
async def get_alert(
    alert_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get alert details by ID"""
    return await alert_service.get_alert_or_404(db, alert_id)


@router.patch("/{alert_id}", response_model=AlertResponse)
async def update_alert(
    alert_id: int,
    data: AlertUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Update alert status (acknowledge/resolve/false positive)"""
    alert = await alert_service.update_alert(db, alert_id, data, current_user)
    await db.commit()
    return alert

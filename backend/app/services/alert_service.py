"""
Alert Service
Business logic for environmental alerts
"""

from datetime import datetime
from typing import Optional, Tuple

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.alert import Alert, AlertStatus
from app.models.user import User
from app.repositories import alert_repository as repo
from app.schemas.alert import AlertCreate, AlertUpdate

# Valid status transitions
_ALLOWED_TRANSITIONS = {
    AlertStatus.OPEN: {AlertStatus.ACKNOWLEDGED, AlertStatus.RESOLVED, AlertStatus.FALSE_POSITIVE},
    AlertStatus.ACKNOWLEDGED: {AlertStatus.RESOLVED, AlertStatus.FALSE_POSITIVE},
    AlertStatus.RESOLVED: set(),
    AlertStatus.FALSE_POSITIVE: set(),
}


async def list_alerts(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 20,
    alert_status: Optional[AlertStatus] = None,
    level: Optional[str] = None,
    alert_type: Optional[str] = None,
) -> Tuple[list[Alert], int]:
    from app.models.alert import AlertLevel

    level_enum = AlertLevel(level) if level else None
    return await repo.list_alerts(
        db, skip, limit, alert_status, level_enum, alert_type
    )


async def create_alert(db: AsyncSession, data: AlertCreate, user: Optional[User] = None) -> Alert:
    """Create an alert (internal use: IoT pipeline, predictions)"""
    return await repo.create_alert(
        db,
        title=data.title,
        description=data.description,
        alert_type=data.alert_type,
        level=data.level,
        location_lat=data.location_lat,
        location_lon=data.location_lon,
        location_name=data.location_name,
        sensor_id=data.sensor_id,
        prediction_id=data.prediction_id,
        user_id=user.id if user else None,
    )


async def get_alert_or_404(db: AsyncSession, alert_id: int) -> Alert:
    alert = await repo.get_alert(db, alert_id)
    if alert is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alert not found",
        )
    return alert


async def update_alert(
    db: AsyncSession,
    alert_id: int,
    data: AlertUpdate,
    user: User,
) -> Alert:
    """Update alert status/action_taken with timestamp bookkeeping"""
    alert = await get_alert_or_404(db, alert_id)

    new_status = data.status
    if new_status is not None:
        if new_status == alert.status:
            pass  # idempotent
        elif new_status not in _ALLOWED_TRANSITIONS.get(alert.status, set()):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Cannot transition alert from '{alert.status.value}' to '{new_status.value}'",
            )
        else:
            alert.status = new_status
            now = datetime.utcnow()
            if new_status == AlertStatus.ACKNOWLEDGED:
                alert.acknowledged_at = now
            elif new_status in (AlertStatus.RESOLVED, AlertStatus.FALSE_POSITIVE):
                alert.resolved_at = now

    if data.action_taken is not None:
        alert.action_taken = data.action_taken

    if alert.user_id is None:
        alert.user_id = user.id

    await db.flush()
    await db.refresh(alert)
    return alert

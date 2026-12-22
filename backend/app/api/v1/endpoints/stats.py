"""
Stats Endpoints
Overview statistics for any authenticated user
"""

from datetime import datetime, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.sensor import Sensor, SensorReading
from app.models.alert import Alert, AlertStatus
from app.repositories import alert_repository as alert_repo

router = APIRouter()


@router.get("/overview")
async def get_stats_overview(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Dashboard overview stats - available to all authenticated users"""
    sensors_total = (await db.execute(select(func.count(Sensor.id)))).scalar() or 0
    sensors_active = (
        await db.execute(
            select(func.count(Sensor.id)).where(Sensor.is_active == True)  # noqa: E712
        )
    ).scalar() or 0

    readings_24h = (
        await db.execute(
            select(func.count(SensorReading.id)).where(
                SensorReading.timestamp >= datetime.utcnow() - timedelta(days=1)
            )
        )
    ).scalar() or 0

    alerts_by_level = await alert_repo.count_open_alerts_by_level(db)
    open_alerts = (
        await db.execute(
            select(func.count(Alert.id)).where(Alert.status == AlertStatus.OPEN)
        )
    ).scalar() or 0

    return {
        "sensors": {"total": sensors_total, "active": sensors_active},
        "readings_last_24h": readings_24h,
        "alerts": {
            "open": open_alerts,
            "acknowledged": (
                await db.execute(
                    select(func.count(Alert.id)).where(Alert.status == AlertStatus.ACKNOWLEDGED)
                )
            ).scalar() or 0,
            "by_level": alerts_by_level,
        },
    }

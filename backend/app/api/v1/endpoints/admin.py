"""
Administration Endpoints
"""

import logging
from datetime import datetime, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy import func, select, text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db, engine
from app.core.config import settings
from app.api.deps import get_current_admin_user, get_redis_client
from app.models.user import User
from app.models.sensor import Sensor, SensorReading
from app.models.alert import Alert, AlertStatus
from app.models.prediction import Prediction
from app.repositories import alert_repository as alert_repo

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/dashboard")
async def get_admin_dashboard(
    current_user: User = Depends(get_current_admin_user),
    db: AsyncSession = Depends(get_db),
):
    """Get admin dashboard statistics"""
    users_count = (await db.execute(select(func.count(User.id)))).scalar() or 0
    sensors_count = (await db.execute(select(func.count(Sensor.id)))).scalar() or 0
    active_sensors = (
        await db.execute(
            select(func.count(Sensor.id)).where(Sensor.is_active == True)  # noqa: E712
        )
    ).scalar() or 0
    readings_today = (
        await db.execute(
            select(func.count(SensorReading.id)).where(
                SensorReading.timestamp >= datetime.utcnow() - timedelta(days=1)
            )
        )
    ).scalar() or 0
    predictions_count = (
        await db.execute(select(func.count(Prediction.id)))
    ).scalar() or 0
    alerts_by_level = await alert_repo.count_open_alerts_by_level(db)
    open_alerts = sum(alerts_by_level.values())

    return {
        "users": {"total": users_count},
        "sensors": {"total": sensors_count, "active": active_sensors},
        "readings_last_24h": readings_today,
        "predictions": {"total": predictions_count},
        "alerts": {"open": open_alerts, "by_level": alerts_by_level},
    }


@router.get("/system/health")
async def get_system_health(
    current_user: User = Depends(get_current_admin_user),
):
    """Get detailed system health status (admin only)"""
    checks = {
        "status": "healthy",
        "environment": settings.ENVIRONMENT,
        "database": "down",
        "redis": "down",
        "mqtt": "unknown",
    }

    try:
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
        checks["database"] = "connected"
    except Exception as e:
        logger.warning(f"Health - database down: {e}")
        checks["status"] = "degraded"

    try:
        redis = await get_redis_client()
        await redis.ping()
        await redis.aclose()
        checks["redis"] = "connected"
    except Exception as e:
        logger.warning(f"Health - redis down: {e}")
        checks["status"] = "degraded"

    try:
        from app.iot.mqtt_client import mqtt_manager
        checks["mqtt"] = "connected" if mqtt_manager.connected else "disconnected"
        if not mqtt_manager.connected:
            checks["status"] = "degraded"
    except Exception as e:
        logger.warning(f"Health - mqtt check failed: {e}")

    return checks

"""
Alert Repository
Data access layer for alerts
"""

from typing import Optional, Tuple

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.alert import Alert, AlertLevel, AlertStatus


async def list_alerts(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 20,
    status: Optional[AlertStatus] = None,
    level: Optional[AlertLevel] = None,
    alert_type: Optional[str] = None,
) -> Tuple[list[Alert], int]:
    """List alerts with pagination and filters"""
    query = select(Alert)
    count_query = select(func.count(Alert.id))

    if status:
        query = query.where(Alert.status == status)
        count_query = count_query.where(Alert.status == status)
    if level:
        query = query.where(Alert.level == level)
        count_query = count_query.where(Alert.level == level)
    if alert_type:
        query = query.where(Alert.alert_type == alert_type)
        count_query = count_query.where(Alert.alert_type == alert_type)

    total = (await db.execute(count_query)).scalar() or 0
    result = await db.execute(
        query.options(selectinload(Alert.sensor))
        .order_by(Alert.triggered_at.desc())
        .offset(skip)
        .limit(limit)
    )
    return list(result.scalars().all()), total


async def get_alert(db: AsyncSession, alert_id: int) -> Optional[Alert]:
    """Get a single alert by ID"""
    result = await db.execute(
        select(Alert)
        .options(selectinload(Alert.sensor))
        .where(Alert.id == alert_id)
    )
    return result.scalar_one_or_none()


async def create_alert(db: AsyncSession, **kwargs) -> Alert:
    """Create a new alert"""
    alert = Alert(**kwargs)
    db.add(alert)
    await db.flush()
    await db.refresh(alert)
    return alert


async def count_open_alerts_by_level(db: AsyncSession) -> dict:
    """Count open alerts grouped by level (for dashboard stats)"""
    result = await db.execute(
        select(Alert.level, func.count(Alert.id))
        .where(Alert.status == AlertStatus.OPEN)
        .group_by(Alert.level)
    )
    return {level.value: count for level, count in result.all()}

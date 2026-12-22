"""
Sensor Repository
Data access layer for sensors and sensor readings
"""

from datetime import datetime
from typing import Optional, Tuple

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.sensor import Sensor, SensorReading


async def list_sensors(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 20,
    is_active: Optional[bool] = None,
    sensor_type: Optional[str] = None,
    search: Optional[str] = None,
) -> Tuple[list[Sensor], int]:
    """List sensors with pagination and filters"""
    query = select(Sensor)
    count_query = select(func.count(Sensor.id))

    if is_active is not None:
        query = query.where(Sensor.is_active == is_active)
        count_query = count_query.where(Sensor.is_active == is_active)
    if sensor_type:
        query = query.where(Sensor.sensor_type == sensor_type)
        count_query = count_query.where(Sensor.sensor_type == sensor_type)
    if search:
        pattern = f"%{search}%"
        query = query.where(
            Sensor.name.ilike(pattern) | Sensor.location_name.ilike(pattern)
        )
        count_query = count_query.where(
            Sensor.name.ilike(pattern) | Sensor.location_name.ilike(pattern)
        )

    total = (await db.execute(count_query)).scalar() or 0
    result = await db.execute(
        query.order_by(Sensor.id).offset(skip).limit(limit)
    )
    return list(result.scalars().all()), total


async def get_sensor(db: AsyncSession, sensor_id: int) -> Optional[Sensor]:
    """Get a single sensor by ID"""
    result = await db.execute(select(Sensor).where(Sensor.id == sensor_id))
    return result.scalar_one_or_none()


async def get_sensor_by_device_id(db: AsyncSession, device_id: str) -> Optional[Sensor]:
    """Get a sensor by its device_id (used by IoT ingestion)"""
    result = await db.execute(select(Sensor).where(Sensor.device_id == device_id))
    return result.scalar_one_or_none()


async def create_sensor(db: AsyncSession, **kwargs) -> Sensor:
    """Create a new sensor"""
    sensor = Sensor(**kwargs)
    db.add(sensor)
    await db.flush()
    await db.refresh(sensor)
    return sensor


async def update_sensor(db: AsyncSession, sensor: Sensor, **kwargs) -> Sensor:
    """Update sensor fields"""
    for key, value in kwargs.items():
        if value is not None and hasattr(sensor, key):
            setattr(sensor, key, value)
    await db.flush()
    await db.refresh(sensor)
    return sensor


async def list_readings(
    db: AsyncSession,
    sensor_id: int,
    skip: int = 0,
    limit: int = 100,
    start: Optional[datetime] = None,
    end: Optional[datetime] = None,
) -> Tuple[list[SensorReading], int]:
    """List readings for a sensor with optional time range"""
    query = select(SensorReading).where(SensorReading.sensor_id == sensor_id)
    count_query = (
        select(func.count(SensorReading.id))
        .where(SensorReading.sensor_id == sensor_id)
    )

    if start:
        query = query.where(SensorReading.timestamp >= start)
        count_query = count_query.where(SensorReading.timestamp >= start)
    if end:
        query = query.where(SensorReading.timestamp <= end)
        count_query = count_query.where(SensorReading.timestamp <= end)

    total = (await db.execute(count_query)).scalar() or 0
    result = await db.execute(
        query.order_by(SensorReading.timestamp.desc())
        .offset(skip)
        .limit(limit)
    )
    return list(result.scalars().all()), total


async def create_reading(db: AsyncSession, **kwargs) -> SensorReading:
    """Insert a sensor reading"""
    reading = SensorReading(**kwargs)
    db.add(reading)
    await db.flush()
    return reading

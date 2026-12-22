"""
Sensor Service
Business logic for sensors and readings
"""

from datetime import datetime
from typing import Optional, Tuple

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.sensor import Sensor, SensorReading
from app.repositories import sensor_repository as repo
from app.schemas.sensor import SensorCreate, SensorUpdate


async def list_sensors(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 20,
    is_active: Optional[bool] = None,
    sensor_type: Optional[str] = None,
    search: Optional[str] = None,
) -> Tuple[list[Sensor], int]:
    return await repo.list_sensors(db, skip, limit, is_active, sensor_type, search)


async def create_sensor(db: AsyncSession, data: SensorCreate) -> Sensor:
    """Create a sensor, enforcing unique device_id"""
    existing = await repo.get_sensor_by_device_id(db, data.device_id)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Sensor with device_id '{data.device_id}' already exists",
        )
    return await repo.create_sensor(db, **data.model_dump())


async def get_sensor_or_404(db: AsyncSession, sensor_id: int) -> Sensor:
    sensor = await repo.get_sensor(db, sensor_id)
    if sensor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sensor not found",
        )
    return sensor


async def update_sensor(db: AsyncSession, sensor_id: int, data: SensorUpdate) -> Sensor:
    sensor = await get_sensor_or_404(db, sensor_id)
    return await repo.update_sensor(db, sensor, **data.model_dump(exclude_unset=True))


async def list_readings(
    db: AsyncSession,
    sensor_id: int,
    skip: int = 0,
    limit: int = 100,
    start: Optional[datetime] = None,
    end: Optional[datetime] = None,
) -> Tuple[list[SensorReading], int]:
    await get_sensor_or_404(db, sensor_id)
    return await repo.list_readings(db, sensor_id, skip, limit, start, end)


async def add_reading(
    db: AsyncSession,
    sensor_id: int,
    value: float,
    unit: Optional[str] = None,
) -> SensorReading:
    """Add a reading and update the sensor's last_seen timestamp"""
    sensor = await get_sensor_or_404(db, sensor_id)
    reading = await repo.create_reading(
        db, sensor_id=sensor.id, value=value, unit=unit
    )
    sensor.last_seen = datetime.utcnow()
    await db.flush()
    return reading

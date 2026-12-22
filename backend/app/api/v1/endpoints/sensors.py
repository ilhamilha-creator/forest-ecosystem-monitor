"""
Sensors / IoT Endpoints
"""

from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.api.deps import get_current_user, require_roles
from app.models.user import User
from app.schemas.sensor import (
    SensorCreate,
    SensorResponse,
    SensorUpdate,
    SensorReadingCreate,
    SensorReadingResponse,
)
from app.services import sensor_service

router = APIRouter()

# Roles allowed to manage sensors (admin + researcher)
SensorManager = require_roles("admin", "researcher")


@router.get("/", response_model=dict)
async def list_sensors(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    is_active: Optional[bool] = None,
    sensor_type: Optional[str] = None,
    search: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List all sensors with pagination and filters"""
    items, total = await sensor_service.list_sensors(
        db, skip, limit, is_active, sensor_type, search
    )
    return {
        "items": [SensorResponse.model_validate(s) for s in items],
        "total": total,
        "skip": skip,
        "limit": limit,
    }


@router.post("/", response_model=SensorResponse, status_code=status.HTTP_201_CREATED)
async def create_sensor(
    data: SensorCreate,
    current_user: User = Depends(SensorManager),
    db: AsyncSession = Depends(get_db),
):
    """Create a new sensor (admin/researcher only)"""
    sensor = await sensor_service.create_sensor(db, data)
    await db.commit()
    return sensor


@router.get("/{sensor_id}", response_model=SensorResponse)
async def get_sensor(
    sensor_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get sensor details by ID"""
    return await sensor_service.get_sensor_or_404(db, sensor_id)


@router.patch("/{sensor_id}", response_model=SensorResponse)
async def update_sensor(
    sensor_id: int,
    data: SensorUpdate,
    current_user: User = Depends(SensorManager),
    db: AsyncSession = Depends(get_db),
):
    """Update a sensor (admin/researcher only)"""
    sensor = await sensor_service.update_sensor(db, sensor_id, data)
    await db.commit()
    return sensor


@router.get("/{sensor_id}/readings", response_model=dict)
async def get_sensor_readings(
    sensor_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    start: Optional[datetime] = None,
    end: Optional[datetime] = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get sensor readings with optional time range"""
    items, total = await sensor_service.list_readings(
        db, sensor_id, skip, limit, start, end
    )
    return {
        "items": [SensorReadingResponse.model_validate(r) for r in items],
        "total": total,
        "skip": skip,
        "limit": limit,
    }


@router.post(
    "/{sensor_id}/readings",
    response_model=SensorReadingResponse,
    status_code=status.HTTP_201_CREATED,
)
async def add_sensor_reading(
    sensor_id: int,
    data: SensorReadingCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Manually add a sensor reading"""
    reading = await sensor_service.add_reading(
        db, sensor_id, data.value, data.unit
    )
    await db.commit()
    return reading

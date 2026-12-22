"""
Sensors / IoT Endpoints
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()


@router.get("/")
async def list_sensors(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List all sensors"""
    return {"message": "Sensors list endpoint - to be implemented"}


@router.post("/")
async def create_sensor(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create new sensor"""
    return {"message": "Create sensor endpoint - to be implemented"}


@router.get("/{sensor_id}/readings")
async def get_sensor_readings(
    sensor_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get sensor readings"""
    return {"message": f"Sensor {sensor_id} readings - to be implemented"}

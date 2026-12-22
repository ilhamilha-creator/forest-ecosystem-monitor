"""
Sensor Schemas - Pydantic v1
"""

from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, List
from datetime import datetime


class SensorBase(BaseModel):
    """Base sensor schema"""
    name: str = Field(..., min_length=1, max_length=100)
    sensor_type: str
    device_id: str
    location_name: Optional[str] = None
    latitude: Optional[float] = Field(None, ge=-90, le=90)
    longitude: Optional[float] = Field(None, ge=-180, le=180)
    altitude: Optional[float] = None
    description: Optional[str] = None


class SensorCreate(SensorBase):
    """Schema for sensor creation"""
    pass


class SensorUpdate(BaseModel):
    """Schema for sensor update"""
    name: Optional[str] = None
    is_active: Optional[bool] = None
    location_name: Optional[str] = None
    description: Optional[str] = None


class SensorResponse(SensorBase):
    """Schema for sensor response"""
    id: int
    is_active: bool
    battery_level: float
    last_seen: Optional[datetime] = None
    installation_date: datetime

    model_config = ConfigDict(from_attributes=True)


class SensorReadingBase(BaseModel):
    """Base sensor reading schema"""
    sensor_id: int
    value: float
    unit: Optional[str] = None


class SensorReadingCreate(SensorReadingBase):
    """Schema for sensor reading creation"""
    pass


class SensorReadingResponse(SensorReadingBase):
    """Schema for sensor reading response"""
    id: int
    timestamp: datetime
    quality_score: float
    is_anomaly: bool

    model_config = ConfigDict(from_attributes=True)


class SensorDataBatch(BaseModel):
    """Batch sensor data from IoT"""
    device_id: str
    readings: List[dict]
    timestamp: datetime

"""
Alert Schemas - Pydantic v1
"""

from pydantic import BaseModel, ConfigDict, Field
from typing import Optional
from datetime import datetime
from app.models.alert import AlertLevel, AlertStatus


class AlertBase(BaseModel):
    """Base alert schema"""
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    alert_type: str
    level: AlertLevel = AlertLevel.WARNING
    location_lat: Optional[float] = None
    location_lon: Optional[float] = None
    location_name: Optional[str] = None

    model_config = ConfigDict(use_enum_values=True)


class AlertCreate(AlertBase):
    """Schema for alert creation"""
    sensor_id: Optional[int] = None
    prediction_id: Optional[int] = None


class AlertUpdate(BaseModel):
    """Schema for alert update"""
    status: Optional[AlertStatus] = None
    action_taken: Optional[str] = None

    model_config = ConfigDict(use_enum_values=True)


class AlertResponse(AlertBase):
    """Schema for alert response"""
    id: int
    status: AlertStatus
    sensor_id: Optional[int] = None
    prediction_id: Optional[int] = None
    triggered_at: datetime
    acknowledged_at: Optional[datetime] = None
    resolved_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True, use_enum_values=True)


class AlertBatch(BaseModel):
    """Batch alert creation"""
    alerts: list[AlertCreate]

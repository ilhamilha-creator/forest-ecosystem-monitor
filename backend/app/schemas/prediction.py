"""
Prediction Schemas - Pydantic v1
"""

from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, List
from datetime import datetime


class PredictionBase(BaseModel):
    """Base prediction schema"""
    disaster_type: str
    probability: float = Field(..., ge=0.0, le=1.0)
    severity: Optional[str] = None
    location_lat: Optional[float] = None
    location_lon: Optional[float] = None
    location_radius: Optional[float] = None
    predicted_timestamp: Optional[datetime] = None


class PredictionCreate(PredictionBase):
    """Schema for prediction creation"""
    pass


class PredictionResponse(PredictionBase):
    """Schema for prediction response"""
    id: int
    confidence: Optional[float] = None
    model_name: Optional[str] = None
    model_version: Optional[str] = None
    recommendation: Optional[str] = None
    status: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class PredictionRequest(BaseModel):
    """Schema for prediction request"""
    location_lat: float = Field(..., ge=-90, le=90)
    location_lon: float = Field(..., ge=-180, le=180)
    radius: Optional[float] = Field(1000, gt=0)  # meters
    disaster_types: Optional[List[str]] = None


class BatchPredictionRequest(BaseModel):
    """Schema for batch prediction request"""
    locations: List[dict]
    disaster_types: Optional[List[str]] = None


class ModelMetricsResponse(BaseModel):
    """Schema for model metrics response"""
    model_name: str
    model_version: str
    accuracy: Optional[float] = None
    precision: Optional[float] = None
    recall: Optional[float] = None
    f1_score: Optional[float] = None
    auc_roc: Optional[float] = None
    training_samples: int
    test_samples: int
    training_time_seconds: Optional[float] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

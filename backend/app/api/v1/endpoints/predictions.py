"""
Predictions / ML Endpoints
"""

from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.prediction import PredictionRequest, PredictionResponse
from app.services import prediction_service

router = APIRouter()


@router.post("/predict", response_model=list[PredictionResponse])
async def create_prediction(
    request: PredictionRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Run a risk prediction for the given location and persist results"""
    predictions = await prediction_service.run_prediction(db, request, current_user.id)
    await db.commit()
    return predictions


@router.get("/", response_model=dict)
async def list_predictions(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    disaster_type: Optional[str] = None,
    status: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List stored predictions with pagination and filters"""
    items, total = await prediction_service.list_predictions(
        db, skip=skip, limit=limit, disaster_type=disaster_type, status=status
    )
    return {
        "items": [PredictionResponse.model_validate(p) for p in items],
        "total": total,
        "skip": skip,
        "limit": limit,
    }


@router.get("/models/metrics")
async def get_model_metrics(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get ML model performance metrics"""
    metrics = await prediction_service.list_model_metrics(db)
    return {"items": metrics, "total": len(metrics)}

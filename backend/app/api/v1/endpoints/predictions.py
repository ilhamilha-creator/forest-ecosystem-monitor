"""
Predictions / ML Endpoints
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()


@router.post("/predict")
async def create_prediction(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create prediction for disaster risk"""
    return {"message": "Prediction endpoint - to be implemented"}


@router.get("/")
async def list_predictions(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List predictions"""
    return {"message": "Predictions list endpoint - to be implemented"}


@router.get("/models/metrics")
async def get_model_metrics(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get ML model performance metrics"""
    return {"message": "Model metrics endpoint - to be implemented"}

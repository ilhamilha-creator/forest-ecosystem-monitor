"""
Prediction Service
Rule-based risk engine over the latest sensor readings.

NOTE: This is a deterministic heuristic engine ("rules_v1"), not the ML
pipeline. Phase C will replace the scoring core with trained models while
keeping this interface.
"""

import json
import logging
from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.ml.prediction_service import ml_prediction_service
from app.models.prediction import Prediction
from app.models.sensor import Sensor, SensorReading
from app.schemas.prediction import PredictionRequest

logger = logging.getLogger(__name__)

MODEL_NAME = "rules_v1"
MODEL_VERSION = "1.0"

DISASTER_TYPES = ["wildfire", "drought", "deforestation", "flood", "storm", "pest_outbreak"]

RECOMMENDATIONS = {
    "wildfire": "Surveillance accrue des foyers. Préparer les équipements de lutte contre les incendies et limiter les activités à risque.",
    "drought": "Conseils d'économie d'eau pour la faune et la flore. Surveiller la mortalité végétale et les points d'eau.",
    "deforestation": "Renforcer les patrouilles et l'imagerie satellite sur la zone. Vérifier les autorisations d'exploitation.",
    "flood": "Surveiller les niveaux des cours d'eau et préparer les zones basses. Alerter les populations riveraines.",
    "storm": "Sécuriser les infrastructures et les zones exposées. Planifier l'inspection post-tempête.",
    "pest_outbreak": "Inspection phytosanitaire des essences sensibles. Préparer les traitements biologiques.",
}


def _clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


def _severity(probability: float) -> str:
    if probability >= 0.8:
        return "critical"
    if probability >= 0.6:
        return "high"
    if probability >= 0.4:
        return "medium"
    return "low"


async def _latest_readings_by_type(db: AsyncSession) -> dict:
    """Return {sensor_type: latest_value} averaged across sensors"""
    sensors = (await db.execute(select(Sensor).where(Sensor.is_active == True))).scalars().all()
    latest: dict[str, list[float]] = {}
    for sensor in sensors:
        result = await db.execute(
            select(SensorReading.value)
            .where(SensorReading.sensor_id == sensor.id)
            .order_by(SensorReading.timestamp.desc())
            .limit(1)
        )
        value = result.scalar_one_or_none()
        if value is not None:
            latest.setdefault(sensor.sensor_type, []).append(value)
    return {k: sum(v) / len(v) for k, v in latest.items() if v}


def _score(features: dict, disaster_type: str) -> float:
    """Heuristic risk score 0..1 for each disaster type"""
    temp = features.get("temperature", 25.0)
    humidity = features.get("humidity", 50.0)
    smoke = features.get("smoke", 0.0)
    soil = features.get("soil_moisture", 30.0)
    wind = features.get("wind_speed", 10.0)
    rain = features.get("rainfall", 0.0)

    if disaster_type == "wildfire":
        # Hot + dry + smoky + windy
        score = (
            0.35 * _clamp((temp - 25) / 25)
            + 0.30 * _clamp((50 - humidity) / 50)
            + 0.20 * _clamp(smoke / settings.SMOKE_CRITICAL)
            + 0.15 * _clamp((wind - 10) / 40)
        )
    elif disaster_type == "drought":
        score = (
            0.40 * _clamp((35 - soil) / 35)
            + 0.25 * _clamp((temp - 20) / 25)
            + 0.20 * _clamp((30 - humidity) / 30)
            + 0.15 * _clamp(1 - rain / 20)
        )
    elif disaster_type == "flood":
        score = 0.5 * _clamp(rain / 30) + 0.3 * _clamp((humidity - 60) / 40) + 0.2 * _clamp((15 - temp) / 15)
    elif disaster_type == "storm":
        score = 0.6 * _clamp((wind - 30) / 50) + 0.4 * _clamp(rain / 40)
    elif disaster_type == "pest_outbreak":
        score = 0.5 * _clamp((temp - 20) / 20) + 0.5 * _clamp((humidity - 50) / 50)
    else:  # deforestation - mostly static risk signal
        score = 0.2 * _clamp((humidity - 40) / 60) + 0.1
    return _clamp(score)


async def run_prediction(
    db: AsyncSession,
    request: PredictionRequest,
    user_id: int,
) -> List[Prediction]:
    """Generate and persist predictions for requested disaster types"""
    features = await _latest_readings_by_type(db)
    types = request.disaster_types or DISASTER_TYPES

    # Map sensor-type keys to ML feature names
    ml_features = {
        "temperature": features.get("temperature"),
        "humidity": features.get("humidity"),
        "wind_speed": features.get("wind_speed"),
        "rainfall": features.get("rainfall"),
        "soil_moisture": features.get("soil_moisture"),
        "smoke_level": features.get("smoke"),
    }

    predictions: List[Prediction] = []
    for dtype in types:
        # Prefer a trained ML model; fall back to the rule engine
        ml_result = ml_prediction_service.predict_proba(ml_features, dtype)
        if ml_result is not None:
            probability, confidence, model_name = ml_result
        else:
            probability = _score(features, dtype)
            confidence = 0.75
            model_name = MODEL_NAME

        prediction = Prediction(
            disaster_type=dtype,
            probability=round(probability, 4),
            severity=_severity(probability),
            confidence=confidence,
            model_name=model_name,
            model_version=MODEL_VERSION,
            location_lat=request.location_lat,
            location_lon=request.location_lon,
            location_radius=request.radius,
            predicted_timestamp=datetime.now(timezone.utc),
            features_used=json.dumps(features),
            recommendation=RECOMMENDATIONS.get(dtype, "Surveillance recommandée."),
            status="pending",
            user_id=user_id,
        )
        db.add(prediction)
        predictions.append(prediction)

    await db.flush()
    for p in predictions:
        await db.refresh(p)

    # Broadcast to connected WebSocket clients
    try:
        from app.core.ws import manager
        for p in predictions:
            await manager.broadcast({
                "type": "prediction",
                "data": {
                    "id": p.id,
                    "disaster_type": p.disaster_type,
                    "probability": p.probability,
                    "severity": p.severity,
                },
            })
    except Exception as e:
        logger.warning(f"WS broadcast failed: {e}")

    return predictions


async def list_predictions(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 50,
    disaster_type: Optional[str] = None,
    status: Optional[str] = None,
) -> tuple[list[Prediction], int]:
    from sqlalchemy import func
    query = select(Prediction)
    count_query = select(func.count(Prediction.id))
    if disaster_type:
        query = query.where(Prediction.disaster_type == disaster_type)
        count_query = count_query.where(Prediction.disaster_type == disaster_type)
    if status:
        query = query.where(Prediction.status == status)
        count_query = count_query.where(Prediction.status == status)
    total = (await db.execute(count_query)).scalar() or 0
    result = await db.execute(
        query.order_by(Prediction.created_at.desc()).offset(skip).limit(limit)
    )
    return list(result.scalars().all()), total


async def list_model_metrics(db: AsyncSession) -> list:
    from app.models.prediction import ModelMetrics
    result = await db.execute(
        select(ModelMetrics).order_by(ModelMetrics.created_at.desc()).limit(50)
    )
    return list(result.scalars().all())

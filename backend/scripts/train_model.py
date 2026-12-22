"""
Train disaster-risk ML models from historical sensor readings + alerts.

Usage:
    cd backend
    DATABASE_URL=sqlite+aiosqlite:///./dev.db python scripts/train_model.py

For each disaster type, a RandomForestClassifier is trained on sliding
1-hour windows of sensor features. Positive label = an alert of that
disaster type was triggered within the following 6 hours.

Trained models are saved to MODEL_PATH/<disaster_type>.joblib and metrics
to the model_metrics table.
"""

import asyncio
import logging
import os
import sys
from collections import defaultdict
from datetime import datetime, timedelta

import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sqlalchemy import select

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.config import settings
from app.core.database import AsyncSessionLocal
from app.ml.prediction_service import DISASTER_TYPES, FEATURE_KEYS
from app.models.alert import Alert
from app.models.prediction import ModelMetrics
from app.models.sensor import Sensor, SensorReading

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
logger = logging.getLogger("train_model")

WINDOW = timedelta(hours=1)
HORIZON = timedelta(hours=6)
MODEL_DIR = os.path.abspath(
    settings.MODEL_PATH if os.path.isabs(settings.MODEL_PATH)
    else os.path.join(os.getcwd(), settings.MODEL_PATH)
)


async def build_dataset(db) -> dict:
    """Return {disaster_type: (X, y)} datasets built from readings+alerts"""
    sensors = (await db.execute(select(Sensor).where(Sensor.is_active == True))).scalars().all()
    alerts = (await db.execute(select(Alert))).scalars().all()

    # Map sensor_type -> list of (timestamp, value)
    readings_by_type: dict[str, list[tuple[datetime, float]]] = defaultdict(list)
    for sensor in sensors:
        result = await db.execute(
            select(SensorReading.timestamp, SensorReading.value)
            .where(SensorReading.sensor_id == sensor.id)
            .order_by(SensorReading.timestamp)
        )
        for ts, value in result.all():
            if ts is not None:
                readings_by_type[sensor.sensor_type].append((ts, float(value)))

    # Alert timestamps per disaster-ish type
    alert_times = defaultdict(list)
    for a in alerts:
        t = a.triggered_at
        if t is not None:
            alert_times[a.alert_type].append(t)

    datasets: dict[str, tuple[list, list]] = {}
    for dtype in DISASTER_TYPES:
        # Positives: windows whose end is within HORIZON before an alert of this type
        positives = alert_times.get(dtype, [])
        X, y = [], []

        # Build hourly grid over the readings time range
        all_ts = [ts for series in readings_by_type.values() for ts, _ in series]
        if not all_ts:
            continue
        t0, t1 = min(all_ts), max(all_ts)
        t = t0
        while t <= t1:
            feats = []
            for key in FEATURE_KEYS:
                sensor_key = "smoke" if key == "smoke_level" else key
                series = readings_by_type.get(sensor_key, [])
                # latest value at or before t
                val = 0.0
                for ts, v in reversed(series):
                    if ts <= t:
                        val = v
                        break
                feats.append(val)
            label = int(any(t < at <= t + HORIZON for at in positives))
            X.append(feats)
            y.append(label)
            t += WINDOW

        if len(set(y)) > 1:
            datasets[dtype] = (np.array(X), np.array(y))
        else:
            logger.warning(f"{dtype}: single-class dataset ({set(y)}), skipped")
    return datasets


async def main():
    os.makedirs(MODEL_DIR, exist_ok=True)
    async with AsyncSessionLocal() as db:
        datasets = await build_dataset(db)
        if not datasets:
            logger.error("No trainable datasets - need readings + alerts of multiple classes")
            return

        for dtype, (X, y) in datasets.items():
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.25, random_state=42, stratify=y
            )
            model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
            model.fit(X_train, y_train)
            model.model_version = "1.0"

            y_pred = model.predict(X_test)
            metrics = {
                "accuracy": accuracy_score(y_test, y_pred),
                "precision": precision_score(y_test, y_pred, zero_division=0),
                "recall": recall_score(y_test, y_pred, zero_division=0),
                "f1": f1_score(y_test, y_pred, zero_division=0),
            }

            path = os.path.join(MODEL_DIR, f"{dtype}.joblib")
            joblib.dump(model, path)
            logger.info(f"{dtype}: saved {path} metrics={metrics}")

            db.add(ModelMetrics(
                model_name=f"random_forest_{dtype}",
                model_version="1.0",
                accuracy=metrics["accuracy"],
                precision=metrics["precision"],
                recall=metrics["recall"],
                f1_score=metrics["f1"],
                training_samples=len(y_train),
                test_samples=len(y_test),
            ))
        await db.commit()
        logger.info("Training complete")


if __name__ == "__main__":
    asyncio.run(main())

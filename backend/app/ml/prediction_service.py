"""
ML Prediction Service
Loads trained models from disk (joblib) and scores feature vectors.

sklearn is imported lazily so the app runs even where the native
OpenMP DLL is blocked (e.g. some Windows App Control policies).
Models are produced by `scripts/train_model.py`.
"""

import logging
import os
from typing import Dict, Optional, Tuple

from app.core.config import settings

logger = logging.getLogger(__name__)

FEATURE_KEYS = [
    "temperature",
    "humidity",
    "wind_speed",
    "rainfall",
    "soil_moisture",
    "smoke_level",
]

DISASTER_TYPES = [
    "wildfire",
    "drought",
    "deforestation",
    "flood",
    "storm",
    "pest_outbreak",
]


def _extract_features(features: Dict) -> list:
    return [float(features.get(k, 0.0) or 0.0) for k in FEATURE_KEYS]


class MLPredictionService:
    """Registry of trained per-disaster models"""

    def __init__(self):
        self.model_path = os.path.abspath(
            settings.MODEL_PATH if os.path.isabs(settings.MODEL_PATH) else os.path.join(os.getcwd(), settings.MODEL_PATH)
        )
        self._models: Dict[str, object] = {}
        self._load_models()

    def _load_models(self):
        try:
            import joblib  # noqa: F401 - availability check
        except ImportError:
            logger.warning("joblib not installed - ML predictions disabled")
            return
        os.makedirs(self.model_path, exist_ok=True)
        for dtype in DISASTER_TYPES:
            path = os.path.join(self.model_path, f"{dtype}.joblib")
            if os.path.exists(path):
                try:
                    import joblib
                    self._models[dtype] = joblib.load(path)
                    logger.info(f"Loaded ML model: {dtype}")
                except Exception as e:
                    logger.error(f"Failed to load model {path}: {e}")
        if not self._models:
            logger.info("No trained models found - rule engine will be used")

    @property
    def available(self) -> bool:
        return bool(self._models)

    def has_model(self, disaster_type: str) -> bool:
        return disaster_type in self._models

    def predict_proba(
        self, features: Dict, disaster_type: str
    ) -> Optional[Tuple[float, float, str]]:
        """
        Return (probability, confidence, model_name) or None if no model.
        """
        model = self._models.get(disaster_type)
        if model is None:
            return None
        try:
            vector = _extract_features(features)
            proba = model.predict_proba([vector])[0]
            # Class 1 = event occurs; if only one class seen in training,
            # predict_proba may return a single column
            probability = float(proba[1]) if len(proba) > 1 else float(proba[0])
            confidence = float(max(proba))
            version = getattr(model, "model_version", "1.0")
            return probability, confidence, f"sklearn_{type(model).__name__}_v{version}"
        except Exception as e:
            logger.error(f"ML prediction failed for {disaster_type}: {e}")
            return None

    def feature_names(self) -> list:
        return FEATURE_KEYS


# Global ML service instance
ml_prediction_service = MLPredictionService()

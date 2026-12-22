"""
ML Prediction Service
Handles disaster risk predictions using multiple ML models
"""

import logging
import numpy as np
import pandas as pd
from typing import Dict, List, Optional
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib
import os
from app.core.config import settings

logger = logging.getLogger(__name__)


class PredictionService:
    """Service for ML predictions"""

    def __init__(self):
        self.models: Dict[str, any] = {}
        self.scalers: Dict[str, StandardScaler] = {}
        self.model_path = settings.MODEL_PATH
        self._load_models()

    def _load_models(self):
        """Load pre-trained models"""
        try:
            os.makedirs(self.model_path, exist_ok=True)

            # Initialize models (in production, load from disk)
            self.models['wildfire'] = RandomForestClassifier(n_estimators=100, random_state=42)
            self.models['drought'] = RandomForestClassifier(n_estimators=100, random_state=42)
            self.models['deforestation'] = RandomForestClassifier(n_estimators=100, random_state=42)

            # Initialize scalers
            self.scalers['wildfire'] = StandardScaler()
            self.scalers['drought'] = StandardScaler()
            self.scalers['deforestation'] = StandardScaler()

            logger.info("✅ ML models initialized")

        except Exception as e:
            logger.error(f"❌ Error loading models: {e}")

    async def predict(
        self,
        features: Dict,
        disaster_type: str = "wildfire"
    ) -> Dict:
        """
        Make prediction for disaster risk

        Args:
            features: Dictionary of environmental features
            disaster_type: Type of disaster to predict

        Returns:
            Dictionary with prediction results
        """
        try:
            if disaster_type not in self.models:
                raise ValueError(f"Unsupported disaster type: {disaster_type}")

            # Extract features
            feature_values = self._extract_features(features)

            # Scale features
            if feature_values:
                feature_array = np.array(feature_values).reshape(1, -1)
                # Note: In production, fit scaler on training data first
                # scaled_features = self.scalers[disaster_type].transform(feature_array)
                scaled_features = feature_array

                # Make prediction
                model = self.models[disaster_type]
                # Note: Train model first in production
                # probability = model.predict_proba(scaled_features)[0][1]
                probability = self._mock_prediction(features, disaster_type)

                # Determine severity
                severity = self._determine_severity(probability)

                # Generate recommendation
                recommendation = self._generate_recommendation(
                    disaster_type,
                    severity,
                    features
                )

                return {
                    "disaster_type": disaster_type,
                    "probability": probability,
                    "severity": severity,
                    "confidence": 0.85,  # Model confidence
                    "model_name": f"random_forest_{disaster_type}",
                    "model_version": "1.0.0",
                    "recommendation": recommendation
                }

            else:
                raise ValueError("Invalid features provided")

        except Exception as e:
            logger.error(f"Prediction error: {e}")
            raise

    def _extract_features(self, features: Dict) -> List[float]:
        """Extract and normalize features"""
        # Default feature set for environmental prediction
        feature_keys = [
            'temperature',
            'humidity',
            'wind_speed',
            'rainfall',
            'soil_moisture',
            'vegetation_index',
            'smoke_level'
        ]

        extracted = []
        for key in feature_keys:
            value = features.get(key, 0)
            extracted.append(float(value))

        return extracted

    def _mock_prediction(self, features: Dict, disaster_type: str) -> float:
        """Mock prediction for demo (replace with real ML model)"""
        # This is a placeholder - in production, use trained models
        temp = features.get('temperature', 25)
        humidity = features.get('humidity', 50)

        if disaster_type == 'wildfire':
            # Higher temp + lower humidity = higher risk
            risk = (temp - 20) / 40 * 0.6 + (50 - humidity) / 50 * 0.4
            return max(0.0, min(1.0, risk))
        elif disaster_type == 'drought':
            # Low rainfall + low humidity = higher risk
            rainfall = features.get('rainfall', 50)
            risk = (50 - rainfall) / 50 * 0.7 + (50 - humidity) / 50 * 0.3
            return max(0.0, min(1.0, risk))
        else:
            return 0.3  # Default moderate risk

    def _determine_severity(self, probability: float) -> str:
        """Determine severity level from probability"""
        if probability >= 0.8:
            return "critical"
        elif probability >= 0.6:
            return "high"
        elif probability >= 0.4:
            return "medium"
        else:
            return "low"

    def _generate_recommendation(
        self,
        disaster_type: str,
        severity: str,
        features: Dict
    ) -> str:
        """Generate actionable recommendation"""
        recommendations = {
            'wildfire': {
                'critical': 'Évacuation immédiate recommandée. Déployer équipes de lutte contre les incendies.',
                'high': 'Surveillance accrue nécessaire. Préparer équipements de lutte incendie.',
                'medium': 'Surveillance régulière. Maintenir hydrants et accès.',
                'low': 'Surveillance normale. Maintenir prévention.'
            },
            'drought': {
                'critical': 'Restriction eau immédiate. Plan urgence déployé.',
                'high': 'Restrictions eau partielles. Surveillance sol accrue.',
                'medium': 'Conseils économie eau. Surveillance végétation.',
                'low': 'Surveillance normale. Maintenir réserves.'
            },
            'deforestation': {
                'critical': 'Patrouilles renforcées. Signalement autorités.',
                'high': 'Surveillance satellite accrue. Alertes communautés.',
                'medium': 'Surveillance régulière. Education locale.',
                'low': 'Monitoring normal. Programmes prévention.'
            }
        }

        return recommendations.get(disaster_type, {}).get(severity, 'Surveillance recommandée.')


# Global prediction service instance
prediction_service = PredictionService()

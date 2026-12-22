"""
Prediction Service Tests
Unit tests for ML prediction service
"""

import pytest
from app.ml.prediction_service import PredictionService


@pytest.fixture
def prediction_service():
    """Create prediction service instance"""
    return PredictionService()


def test_predict_wildfire_risk(prediction_service: PredictionService):
    """Test wildfire risk prediction"""
    features = {
        "temperature": 35.0,
        "humidity": 20.0,
        "wind_speed": 15.0,
        "rainfall": 0.0,
        "soil_moisture": 10.0,
        "vegetation_index": 0.6,
        "smoke_level": 100.0
    }

    result = prediction_service._mock_prediction(features, "wildfire")

    assert 0.0 <= result <= 1.0
    assert result > 0.5  # High temp + low humidity should increase risk


def test_predict_drought_risk(prediction_service: PredictionService):
    """Test drought risk prediction"""
    features = {
        "temperature": 30.0,
        "humidity": 15.0,
        "wind_speed": 10.0,
        "rainfall": 5.0,
        "soil_moisture": 5.0,
        "vegetation_index": 0.3,
        "smoke_level": 0.0
    }

    result = prediction_service._mock_prediction(features, "drought")

    assert 0.0 <= result <= 1.0


def test_determine_severity(prediction_service: PredictionService):
    """Test severity level determination"""
    assert prediction_service._determine_severity(0.9) == "critical"
    assert prediction_service._determine_severity(0.7) == "high"
    assert prediction_service._determine_severity(0.5) == "medium"
    assert prediction_service._determine_severity(0.2) == "low"


def test_extract_features(prediction_service: PredictionService):
    """Test feature extraction"""
    features = {
        "temperature": 25.0,
        "humidity": 50.0,
        "wind_speed": 10.0,
        "rainfall": 20.0,
        "soil_moisture": 30.0,
        "vegetation_index": 0.5,
        "smoke_level": 50.0
    }

    extracted = prediction_service._extract_features(features)

    assert len(extracted) == 7
    assert all(isinstance(f, float) for f in extracted)

"""
Prediction Service Tests
Unit tests for ML prediction service and rule engine
"""

from app.ml.prediction_service import ml_prediction_service, FEATURE_KEYS
from app.services.prediction_service import _clamp, _severity, _score


def test_clamp_bounds():
    assert _clamp(-5.0) == 0.0
    assert _clamp(5.0) == 1.0
    assert _clamp(0.5) == 0.5


def test_determine_severity():
    assert _severity(0.9) == "critical"
    assert _severity(0.7) == "high"
    assert _severity(0.5) == "medium"
    assert _severity(0.2) == "low"


def test_score_returns_probability_range():
    features = {
        "temperature": 35.0,
        "humidity": 20.0,
        "smoke_level": 100.0,
    }
    score = _score(features, "wildfire")
    assert 0.0 <= score <= 1.0


def test_ml_service_without_models():
    """Without trained .joblib files, service reports unavailable"""
    if not ml_prediction_service.available:
        assert ml_prediction_service.predict_proba({}, "wildfire") is None
        assert ml_prediction_service.has_model("wildfire") is False


def test_ml_service_feature_names():
    assert "temperature" in FEATURE_KEYS
    assert "humidity" in FEATURE_KEYS

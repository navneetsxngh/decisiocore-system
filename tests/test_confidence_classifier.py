import pytest
from src.decision_engine.confidence_classifier import classify_confidence_zone

class TestConfidenceClassifier:
    
    def test_high_confidence(self):
        assert classify_confidence_zone(0.85) == 'HIGH_CONFIDENCE'
        assert classify_confidence_zone(0.80) == 'HIGH_CONFIDENCE'
        assert classify_confidence_zone(0.95) == 'HIGH_CONFIDENCE'
    
    def test_medium_confidence(self):
        assert classify_confidence_zone(0.70) == 'MEDIUM_CONFIDENCE'
        assert classify_confidence_zone(0.55) == 'MEDIUM_CONFIDENCE'
        assert classify_confidence_zone(0.60) == 'MEDIUM_CONFIDENCE'
    
    def test_low_confidence(self):
        assert classify_confidence_zone(0.40) == 'LOW_CONFIDENCE'
        assert classify_confidence_zone(0.54) == 'LOW_CONFIDENCE'
        assert classify_confidence_zone(0.20) == 'LOW_CONFIDENCE'
    
    def test_boundary_values(self):
        # Test exact boundaries
        assert classify_confidence_zone(0.80) == 'HIGH_CONFIDENCE'
        assert classify_confidence_zone(0.79) == 'MEDIUM_CONFIDENCE'
        assert classify_confidence_zone(0.55) == 'MEDIUM_CONFIDENCE'
        assert classify_confidence_zone(0.54) == 'LOW_CONFIDENCE'
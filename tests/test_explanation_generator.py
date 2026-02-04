import pytest
from src.decision_engine.explanation_generator import generate_explanation

class TestExplanationGenerator:
    
    def test_low_confidence_explanation(self):
        transaction_data = {
            'transaction_amount': 30000,
            'frequency_last_24h': 5,
            'anomaly_score': 0.3
        }
        reasons = generate_explanation('REJECT', 0.45, 'LOW_CONFIDENCE', 'LOW', 'REJECT', transaction_data)
        assert "Low confidence detected" in reasons
    
    def test_medium_confidence_explanation(self):
        transaction_data = {
            'transaction_amount': 30000,
            'frequency_last_24h': 5,
            'anomaly_score': 0.3
        }
        reasons = generate_explanation('APPROVE', 0.65, 'MEDIUM_CONFIDENCE', 'LOW', 'MANUAL_REVIEW', transaction_data)
        assert "Medium confidence score" in reasons
    
    def test_high_confidence_explanation(self):
        transaction_data = {
            'transaction_amount': 30000,
            'frequency_last_24h': 5,
            'anomaly_score': 0.3
        }
        reasons = generate_explanation('APPROVE', 0.85, 'HIGH_CONFIDENCE', 'LOW', 'APPROVE', transaction_data)
        assert "High confidence in prediction" in reasons
    
    def test_high_transaction_value(self):
        transaction_data = {
            'transaction_amount': 150000,
            'frequency_last_24h': 5,
            'anomaly_score': 0.3
        }
        reasons = generate_explanation('APPROVE', 0.85, 'HIGH_CONFIDENCE', 'HIGH', 'REJECT', transaction_data)
        assert "High transaction value" in reasons
    
    def test_elevated_transaction_amount(self):
        transaction_data = {
            'transaction_amount': 75000,
            'frequency_last_24h': 5,
            'anomaly_score': 0.3
        }
        reasons = generate_explanation('APPROVE', 0.85, 'HIGH_CONFIDENCE', 'MEDIUM', 'MANUAL_REVIEW', transaction_data)
        assert "Elevated transaction amount" in reasons
    
    def test_high_anomaly_detected(self):
        transaction_data = {
            'transaction_amount': 30000,
            'frequency_last_24h': 5,
            'anomaly_score': 0.75
        }
        reasons = generate_explanation('APPROVE', 0.85, 'HIGH_CONFIDENCE', 'HIGH', 'REJECT', transaction_data)
        assert "High anomaly detected" in reasons
    
    def test_unusual_activity_spike(self):
        transaction_data = {
            'transaction_amount': 30000,
            'frequency_last_24h': 5,
            'anomaly_score': 0.45
        }
        reasons = generate_explanation('APPROVE', 0.85, 'HIGH_CONFIDENCE', 'MEDIUM', 'MANUAL_REVIEW', transaction_data)
        assert "Unusual activity spike" in reasons
    
    def test_abnormal_transaction_frequency(self):
        transaction_data = {
            'transaction_amount': 30000,
            'frequency_last_24h': 15,
            'anomaly_score': 0.3
        }
        reasons = generate_explanation('APPROVE', 0.85, 'HIGH_CONFIDENCE', 'MEDIUM', 'MANUAL_REVIEW', transaction_data)
        assert "Abnormal transaction frequency" in reasons
    
    def test_ml_override(self):
        transaction_data = {
            'transaction_amount': 30000,
            'frequency_last_24h': 5,
            'anomaly_score': 0.3
        }
        reasons = generate_explanation('APPROVE', 0.65, 'MEDIUM_CONFIDENCE', 'LOW', 'MANUAL_REVIEW', transaction_data)
        assert any("ML prediction overridden" in reason for reason in reasons)
    
    def test_multiple_reasons(self):
        transaction_data = {
            'transaction_amount': 150000,
            'frequency_last_24h': 15,
            'anomaly_score': 0.75
        }
        reasons = generate_explanation('APPROVE', 0.45, 'LOW_CONFIDENCE', 'HIGH', 'REJECT', transaction_data)
        
        assert "Low confidence detected" in reasons
        assert "High transaction value" in reasons
        assert "High anomaly detected" in reasons
        assert "Abnormal transaction frequency" in reasons
        assert any("ML prediction overridden" in reason for reason in reasons)
        assert len(reasons) >= 4
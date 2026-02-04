import pytest
from src.decision_engine.risk_evaluator import evaluate_risk_level

class TestRiskEvaluator:
    
    def test_high_risk_high_amount(self):
        transaction_data = {
            'transaction_amount': 150000,
            'frequency_last_24h': 5,
            'anomaly_score': 0.3
        }
        assert evaluate_risk_level(transaction_data) == 'HIGH'
    
    def test_high_risk_high_anomaly(self):
        transaction_data = {
            'transaction_amount': 30000,
            'frequency_last_24h': 5,
            'anomaly_score': 0.75
        }
        assert evaluate_risk_level(transaction_data) == 'HIGH'
    
    def test_medium_risk_elevated_amount(self):
        transaction_data = {
            'transaction_amount': 75000,
            'frequency_last_24h': 5,
            'anomaly_score': 0.3
        }
        assert evaluate_risk_level(transaction_data) == 'MEDIUM'
    
    def test_medium_risk_high_frequency(self):
        transaction_data = {
            'transaction_amount': 30000,
            'frequency_last_24h': 15,
            'anomaly_score': 0.2
        }
        assert evaluate_risk_level(transaction_data) == 'MEDIUM'
    
    def test_medium_risk_medium_anomaly(self):
        transaction_data = {
            'transaction_amount': 30000,
            'frequency_last_24h': 5,
            'anomaly_score': 0.45
        }
        assert evaluate_risk_level(transaction_data) == 'MEDIUM'
    
    def test_low_risk(self):
        transaction_data = {
            'transaction_amount': 25000,
            'frequency_last_24h': 3,
            'anomaly_score': 0.2
        }
        assert evaluate_risk_level(transaction_data) == 'LOW'
    
    def test_boundary_values(self):
        # Test exact boundary at 100000
        transaction_data_high = {
            'transaction_amount': 100001,
            'frequency_last_24h': 3,
            'anomaly_score': 0.2
        }
        assert evaluate_risk_level(transaction_data_high) == 'HIGH'
        
        # Test exact boundary at 50000
        transaction_data_medium = {
            'transaction_amount': 50001,
            'frequency_last_24h': 3,
            'anomaly_score': 0.2
        }
        assert evaluate_risk_level(transaction_data_medium) == 'MEDIUM'
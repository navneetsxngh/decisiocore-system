import pytest
from src.decision_engine.decision_logic import make_final_decision

class TestDecisionLogic:
    
    def test_high_confidence_low_risk_approve(self):
        result = make_final_decision('APPROVE', 'HIGH_CONFIDENCE', 'LOW')
        assert result == 'APPROVE'
    
    def test_medium_confidence_manual_review(self):
        result = make_final_decision('APPROVE', 'MEDIUM_CONFIDENCE', 'LOW')
        assert result == 'MANUAL_REVIEW'
        
        result = make_final_decision('APPROVE', 'MEDIUM_CONFIDENCE', 'MEDIUM')
        assert result == 'MANUAL_REVIEW'
        
        result = make_final_decision('APPROVE', 'MEDIUM_CONFIDENCE', 'HIGH')
        assert result == 'MANUAL_REVIEW'
    
    def test_low_confidence_reject(self):
        result = make_final_decision('APPROVE', 'LOW_CONFIDENCE', 'LOW')
        assert result == 'REJECT'
        
        result = make_final_decision('APPROVE', 'LOW_CONFIDENCE', 'MEDIUM')
        assert result == 'REJECT'
        
        result = make_final_decision('REJECT', 'LOW_CONFIDENCE', 'HIGH')
        assert result == 'REJECT'
    
    def test_high_risk_reject(self):
        result = make_final_decision('APPROVE', 'HIGH_CONFIDENCE', 'HIGH')
        assert result == 'REJECT'
        
        result = make_final_decision('APPROVE', 'MEDIUM_CONFIDENCE', 'HIGH')
        assert result == 'MANUAL_REVIEW'
        
        result = make_final_decision('APPROVE', 'LOW_CONFIDENCE', 'HIGH')
        assert result == 'REJECT'
    
    def test_override_scenarios(self):
        # ML says APPROVE but should be overridden
        result = make_final_decision('APPROVE', 'MEDIUM_CONFIDENCE', 'MEDIUM')
        assert result == 'MANUAL_REVIEW'
        
        result = make_final_decision('APPROVE', 'LOW_CONFIDENCE', 'LOW')
        assert result == 'REJECT'
        
        result = make_final_decision('APPROVE', 'HIGH_CONFIDENCE', 'HIGH')
        assert result == 'REJECT'
    
    def test_all_decision_matrix_combinations(self):
        # Systematic test of all combinations
        combinations = [
            ('LOW', 'HIGH_CONFIDENCE', 'APPROVE'),
            ('LOW', 'MEDIUM_CONFIDENCE', 'MANUAL_REVIEW'),
            ('LOW', 'LOW_CONFIDENCE', 'REJECT'),
            ('MEDIUM', 'HIGH_CONFIDENCE', 'MANUAL_REVIEW'),
            ('MEDIUM', 'MEDIUM_CONFIDENCE', 'MANUAL_REVIEW'),
            ('MEDIUM', 'LOW_CONFIDENCE', 'REJECT'),
            ('HIGH', 'HIGH_CONFIDENCE', 'REJECT'),
            ('HIGH', 'MEDIUM_CONFIDENCE', 'MANUAL_REVIEW'),
            ('HIGH', 'LOW_CONFIDENCE', 'REJECT'),
        ]
        
        for risk_level, confidence_zone, expected_decision in combinations:
            result = make_final_decision('APPROVE', confidence_zone, risk_level)
            assert result == expected_decision
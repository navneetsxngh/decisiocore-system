def make_final_decision(ml_prediction, confidence_zone, risk_level):
#       Decision Matrix:
#     - High Confidence + Low Risk → APPROVE
#     - Medium Confidence → MANUAL_REVIEW
#     - Low Confidence → REJECT
#     - High Risk → REJECT (override ML)
    
    if confidence_zone == 'HIGH_CONFIDENCE' and risk_level == 'LOW':
        return 'APPROVE'
    
    elif confidence_zone == 'MEDIUM_CONFIDENCE':
        return 'MANUAL_REVIEW'
    
    elif confidence_zone == 'LOW_CONFIDENCE':
        return 'REJECT'
    
    elif risk_level == 'HIGH':
        return 'REJECT' 
    else:
        return 'MANUAL_REVIEW'
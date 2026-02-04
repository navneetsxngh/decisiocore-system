def generate_explanation(ml_prediction, confidence, confidence_zone, 
                        risk_level, final_decision, transaction_data):
    # Generate WHY the decision was made
    reasons = []
    
    # Confidence-based reasons
    if confidence_zone == 'LOW_CONFIDENCE':
        reasons.append("Low confidence detected")
    elif confidence_zone == 'MEDIUM_CONFIDENCE':
        reasons.append("Medium confidence score")
    elif confidence_zone == 'HIGH_CONFIDENCE':
        reasons.append("High confidence in prediction")
    
    # Risk-based reasons
    if transaction_data['transaction_amount'] > 100000:
        reasons.append("High transaction value")
    elif transaction_data['transaction_amount'] > 50000:
        reasons.append("Elevated transaction amount")
    
    if transaction_data['anomaly_score'] > 0.7:
        reasons.append("High anomaly detected")
    elif transaction_data['anomaly_score'] > 0.4:
        reasons.append("Unusual activity spike")
    
    if transaction_data['frequency_last_24h'] > 10:
        reasons.append("Abnormal transaction frequency")
    
    # Override explanation
    if final_decision != ml_prediction:
        reasons.append(f"ML prediction overridden (ML suggested: {ml_prediction})")
    
    return reasons
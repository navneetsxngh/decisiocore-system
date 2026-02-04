def classify_confidence_zone(confidence):   ## Confidence =  Model Prediction Probability (Model Confidence)
    if confidence >= 0.80:
        return 'HIGH_CONFIDENCE'
    elif confidence >= 0.55:
        return 'MEDIUM_CONFIDENCE'
    else:
        return 'LOW_CONFIDENCE'
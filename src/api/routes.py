from flask import request, jsonify
from datetime import datetime
from ..database import get_db_connection
from ..models import predict
from ..decision_engine import (
    classify_confidence_zone,
    evaluate_risk_level,
    make_final_decision,
    generate_explanation
)

def evaluate_decision(model):
    """
    Main API endpoint for decision evaluation
    POST /decision/evaluate
    """
    try:
        # Get input data
        data = request.json
        
        # Extract features
        transaction_data = {
            'user_id': data['user_id'],
            'transaction_amount': float(data['transaction_amount']),
            'frequency_last_24h': int(data['frequency_last_24h']),
            'historical_success_rate': float(data.get('historical_success_rate', 0)),
            'anomaly_score': float(data['anomaly_score'])
        }
        
        # Get ML prediction
        ml_prediction, ml_confidence = predict(model, transaction_data)
        
        # Classify confidence zone
        confidence_zone = classify_confidence_zone(ml_confidence)
        
        # Evaluate risk level
        risk_level = evaluate_risk_level(transaction_data)
        
        # Make final decision (with override logic)
        final_decision = make_final_decision(ml_prediction, confidence_zone, risk_level)
        
        # Generate explanation
        decision_path = generate_explanation(
            ml_prediction, ml_confidence, confidence_zone,
            risk_level, final_decision, transaction_data
        )
        
        # Save to database
        connection = get_db_connection()
        cursor = connection.cursor()
        
        # Insert into transactions table
        cursor.execute("""
            INSERT INTO transactions 
            (user_id, transaction_amount, frequency_last_24h, 
             historical_success_rate, anomaly_score, model_prediction, model_confidence)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            transaction_data['user_id'],
            transaction_data['transaction_amount'],
            transaction_data['frequency_last_24h'],
            transaction_data['historical_success_rate'],
            transaction_data['anomaly_score'],
            ml_prediction,
            ml_confidence
        ))
        
        transaction_id = cursor.lastrowid
        
        # Generate decision ID
        decision_id = f"DEC-{datetime.now().strftime('%Y-%m%d-%H%M%S')}"
        
        # Insert into decisions table
        cursor.execute("""
            INSERT INTO decisions 
            (decision_id, transaction_id, ml_prediction, ml_confidence, 
             confidence_zone, final_decision, risk_level)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            decision_id, transaction_id, ml_prediction, ml_confidence,
            confidence_zone, final_decision, risk_level
        ))
        
        decision_db_id = cursor.lastrowid
        
        # If ML was overridden, log the override
        if final_decision != ml_prediction:
            override_reason = " | ".join(decision_path)
            cursor.execute("""
                INSERT INTO decision_overrides (decision_id, override_reason)
                VALUES (%s, %s)
            """, (decision_db_id, override_reason))
        
        # If manual review needed, create review record
        if final_decision == 'MANUAL_REVIEW':
            cursor.execute("""
                INSERT INTO manual_reviews (decision_id, status)
                VALUES (%s, 'PENDING')
            """, (decision_db_id,))
        
        connection.commit()
        cursor.close()
        connection.close()
        
        # Return response
        return jsonify({
            'decision_id': decision_id,
            'final_decision': final_decision,
            'ml_prediction': ml_prediction,
            'confidence': round(ml_confidence, 2),
            'confidence_zone': confidence_zone,
            'risk_level': risk_level,
            'decision_path': decision_path
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
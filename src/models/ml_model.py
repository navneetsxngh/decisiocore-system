import pickle
import numpy as np

FEATURES = [
    'transaction_amount',
    'frequency_last_24h',
    'historical_success_rate',
    'anomaly_score'
]
TARGET = 'actual_outcome'

def load_model(model_path="models/rfc.pkl"):
    with open(model_path, "rb") as file:
        model = pickle.load(file)
    return model

def predict(model, transaction_data):
    features = np.array([[
        transaction_data['transaction_amount'],
        transaction_data['frequency_last_24h'],
        transaction_data['historical_success_rate'],
        transaction_data['anomaly_score']
    ]])
    
    ml_prediction_raw = model.predict(features)[0]
    ml_confidence = model.predict_proba(features)[0].max()
    
    ml_prediction = 'APPROVE' if ml_prediction_raw == 1 else 'REJECT'
    
    return ml_prediction, ml_confidence
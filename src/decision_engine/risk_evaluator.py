def evaluate_risk_level(transaction_data):  ## Transaction Amount from the data
    risk_level = 'LOW'
    
    amount = transaction_data['transaction_amount']
    frequency = transaction_data['frequency_last_24h']
    anomaly = transaction_data['anomaly_score']
    
    if amount > 100000 or anomaly > 0.7:
        risk_level = 'HIGH'
    elif amount > 50000 or frequency > 10 or anomaly > 0.4:
        risk_level = 'MEDIUM'
    
    return risk_level
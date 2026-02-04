from .db_config import get_db_connection

def create_tables():
    connection = get_db_connection()
    cursor = connection.cursor()
    
    # 1. Transactions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id VARCHAR(50) NOT NULL,
            transaction_amount DECIMAL(10, 2) NOT NULL,
            frequency_last_24h INT NOT NULL,
            historical_success_rate DECIMAL(5, 2),
            anomaly_score DECIMAL(5, 2),
            
            model_prediction VARCHAR(20) DEFAULT NULL,
            model_confidence DECIMAL(5, 2) DEFAULT NULL,
            
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            
            INDEX idx_user_id (user_id),
            INDEX idx_created_at (created_at),
            INDEX idx_model_prediction (model_prediction)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """)
    
    # 2. Decisions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS decisions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            decision_id VARCHAR(50) UNIQUE NOT NULL,
            transaction_id INT NOT NULL,
            
            ml_prediction VARCHAR(20) NOT NULL,
            ml_confidence DECIMAL(5, 2) NOT NULL,
            confidence_zone VARCHAR(20) NOT NULL,
            
            final_decision VARCHAR(20) NOT NULL,
            risk_level VARCHAR(20),
            
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            
            FOREIGN KEY (transaction_id) REFERENCES transactions(id) ON DELETE CASCADE,
            INDEX idx_decision_id (decision_id),
            INDEX idx_final_decision (final_decision),
            INDEX idx_created_at (created_at)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """)
    
    # 3. Decision overrides table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS decision_overrides (
            id INT AUTO_INCREMENT PRIMARY KEY,
            decision_id INT NOT NULL,
            override_reason TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            
            FOREIGN KEY (decision_id) REFERENCES decisions(id) ON DELETE CASCADE,
            INDEX idx_decision_id (decision_id)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """)
    
    # 4. Manual reviews table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS manual_reviews (
            id INT AUTO_INCREMENT PRIMARY KEY,
            decision_id INT NOT NULL,
            status VARCHAR(20) DEFAULT 'PENDING',
            reviewer_id VARCHAR(50),
            review_notes TEXT,
            reviewed_at TIMESTAMP NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            
            FOREIGN KEY (decision_id) REFERENCES decisions(id) ON DELETE CASCADE,
            INDEX idx_decision_id (decision_id),
            INDEX idx_status (status)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """)
    
    connection.commit()
    cursor.close()
    connection.close()
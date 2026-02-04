# DecisioCore Decision Intelligence System

## Project Structure

```
decisiocore_system/
│
├── app.py                          # Main Flask application entry point
│
├── models/                         # Directory for ML model files
│   └── rfc.pkl                    # Random Forest Classifier model
│
├── src/                           # Source code directory
│   ├── __init__.py
│   │
│   ├── database/                  # Database management
│   │   ├── __init__.py
│   │   ├── db_config.py          # Database connection configuration
│   │   └── schema.py             # Database schema creation
│   │
│   ├── models/                    # ML model integration
│   │   ├── __init__.py
│   │   └── ml_model.py           # Model loading and prediction
│   │
│   ├── decision_engine/           # Core decision logic
│   │   ├── __init__.py
│   │   ├── confidence_classifier.py    # Confidence zone classification
│   │   ├── risk_evaluator.py          # Risk level evaluation
│   │   ├── decision_logic.py          # Final decision override logic
│   │   └── explanation_generator.py   # Decision explanation generation
│   │
│   ├── api/                       # API endpoints
│   │   ├── __init__.py
│   │   └── routes.py             # Flask routes
│   │
│   └── utils/                     # Utility functions (if needed)
│       └── __init__.py
│
├── tests/                         # Test directory (pytest)
│   ├── __init__.py
│   ├── test_confidence_classifier.py
│   ├── test_risk_evaluator.py
│   ├── test_decision_logic.py
│   └── test_explanation_generator.py
│
├── requirements.txt               # Python dependencies
├── pytest.ini                     # Pytest configuration
├── .env.example                   # Environment variable template
└── README.md                      # This file
```

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment Variables**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

3. **Place ML Model**
   ```bash
   # Place your trained model in the models/ directory
   # File should be named: models/rfc.pkl
   ```

4. **Run the Application**
   ```bash
   python app.py
   ```

5. **Run Tests**
   ```bash
   pytest
   ```

## API Endpoint

**POST** `/decision/evaluate`

Request body:
```json
{
    "user_id": "USER123",
    "transaction_amount": 50000,
    "frequency_last_24h": 5,
    "historical_success_rate": 0.85,
    "anomaly_score": 0.35
}
```

Response:
```json
{
    "decision_id": "DEC-20260130145623",
    "final_decision": "APPROVE",
    "ml_prediction": "APPROVE",
    "confidence": 0.87,
    "confidence_zone": "HIGH_CONFIDENCE",
    "risk_level": "LOW",
    "decision_path": ["High confidence in prediction"]
}
```

## Database Schema

The system uses MySQL with the following tables:
- `transactions` - Stores transaction data
- `decisions` - Stores decision records
- `decision_overrides` - Logs ML prediction overrides
- `manual_reviews` - Tracks manual review requests

## Testing

Run all tests:
```bash
pytest
```

Run specific test file:
```bash
pytest tests/test_confidence_classifier.py
```

Run with verbose output:
```bash
pytest -v
```

## Architecture

The system follows a modular architecture:

1. **Database Layer** - Handles all database operations
2. **ML Model Layer** - Manages model loading and predictions
3. **Decision Engine** - Implements the core decision logic
   - Confidence Classification
   - Risk Evaluation
   - Decision Override Logic
   - Explanation Generation
4. **API Layer** - Exposes REST endpoints

## Key Features

- ✅ ML prediction with confidence scoring
- ✅ Multi-dimensional risk evaluation
- ✅ Intelligent decision override logic
- ✅ Explainable decision paths
- ✅ Manual review workflow
- ✅ Complete audit trail
- ✅ Comprehensive test coverage
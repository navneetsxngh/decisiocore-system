from flask import Flask
from src.database import create_database, create_tables
from src.models import load_model
from src.api import evaluate_decision

app = Flask(__name__)

# Initialize database
create_database()
create_tables()

# Load ML model
model = load_model("models/rfc.pkl")

@app.route('/decision/evaluate', methods=['POST'])
def decision_evaluate():
    return evaluate_decision(model)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
import xgboost as xgb
import pandas as pd
from pathlib import Path

# Locate the project folder
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "SentinelGuard_XGBoost.json"

# Load the trained model
model = xgb.XGBClassifier()
model.load_model(str(MODEL_PATH))

# Fraud detection threshold
THRESHOLD = 0.05

# Expected feature order
FEATURES = [
    *[f"V{i}" for i in range(1, 29)],
    "Time", "Amount", "Hour", "Log_Amount"
]

def predict_transaction(transaction):
    df = pd.DataFrame([transaction])
    df = df[FEATURES]

    probability = model.predict_proba(df)[0][1]
    prediction = 1 if probability >= THRESHOLD else 0

    return {
        "prediction": "Fraud" if prediction == 1 else "Legitimate",
        "fraud_probability": round(float(probability) * 100, 2)
    }
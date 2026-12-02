import pandas as pd
import xgboost as xgb

from pathlib import Path
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sentinelguard_security import verify_api_key

app = FastAPI(
    title="SentinelGuard API",
    description="Real-Time Banking Fraud Detection API",
    version="1.0"
)

# Load model
MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "SentinelGuard_XGBoost.json"
)

model = xgb.XGBClassifier()
model.load_model(str(MODEL_PATH))

# Feature order
FEATURES = [
    "Time",
    *[f"V{i}" for i in range(1, 29)],
    "Amount",
    "Hour",
    "Log_Amount"
]


class Transaction(BaseModel):
    features: list[float]


@app.get("/")
def home():
    return {"message": "SentinelGuard API is running!"}


@app.post(
    "/predict",
    dependencies=[Depends(verify_api_key)]
)
def predict(transaction: Transaction):

    if len(transaction.features) != 32:
        raise HTTPException(
            status_code=400,
            detail="Exactly 32 features are required."
        )

    data = pd.DataFrame(
        [transaction.features],
        columns=FEATURES
    )

    probability = float(
        model.predict_proba(data)[0][1]
    )

    score = round(probability * 100, 2)

    if score < 5:
        risk = "LOW"
        action = "Approve"

    elif score < 25:
        risk = "MEDIUM"
        action = "Manual Review"

    else:
        risk = "HIGH"
        action = "Block / Investigate"

    return {
        "fraud_probability": score,
        "risk_level": risk,
        "recommended_action": action
    }
import streamlit as st
import pandas as pd
import numpy as np
import xgboost as xgb
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="SentinelGuard",
    page_icon="🛡️",
    layout="wide"
)

# Load trained model
@st.cache_resource
def load_model():
    model = xgb.XGBClassifier()

    model_path = (
        Path(__file__).resolve().parent.parent
        / "models"
        / "SentinelGuard_XGBoost.json"
    )

    model.load_model(str(model_path))
    return model


model = load_model()

# Required feature order
FEATURES = [
    "Time",
    *[f"V{i}" for i in range(1, 29)],
    "Amount",
    "Hour",
    "Log_Amount"
]

# Dashboard interface
st.title("🛡️ SentinelGuard")

st.subheader(
    "Real-Time Banking Fraud Intelligence System"
)

st.success("Fraud Detection Model Loaded Successfully")

st.sidebar.header("Transaction Details")

amount = st.sidebar.number_input(
    "Transaction Amount (₹)",
    min_value=0.0,
    value=2500.0
)

time_value = st.sidebar.number_input(
    "Transaction Time (seconds)",
    min_value=0.0,
    value=36000.0
)

st.sidebar.info(
    "Enter transaction details and run the risk analysis."
)

# Analyze transaction
if st.button("Analyze Transaction"):

    features = [0.0] * 29
    features[0] = time_value

    transaction = pd.DataFrame(
        [[
            *features,
            amount,
            (time_value / 3600) % 24,
            np.log1p(amount)
        ]],
        columns=FEATURES
    )

    probability = (
        float(model.predict_proba(transaction)[0][1]) * 100
    )

    if probability < 5:
        risk = "LOW"
        action = "Approve Transaction"

    elif probability < 25:
        risk = "MEDIUM"
        action = "Manual Review"

    else:
        risk = "HIGH"
        action = "Block / Investigate"

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Fraud Probability",
        f"{probability:.2f}%"
    )

    col2.metric(
        "Risk Level",
        risk
    )

    col3.metric(
        "Transaction Amount",
        f"₹{amount:,.2f}"
    )

    st.subheader("Recommended Action")

    if risk == "LOW":
        st.success(action)

    elif risk == "MEDIUM":
        st.warning(action)

    else:
        st.error(action)

    st.caption(
        "Demo interface: PCA features V1–V28 are set to zero. "
        "This is not a real transaction assessment."
    )
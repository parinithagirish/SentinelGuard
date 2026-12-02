# SentinelGuard
### Real-Time Banking Fraud Intelligence & Explainable Risk Scoring

## Project Overview
SentinelGuard is an AI-powered banking fraud detection system that uses machine learning to identify potentially fraudulent credit card transactions and classify their risk levels.

The project combines fraud detection, explainable AI, API-based prediction, and an interactive dashboard.

## Technologies Used
- Python
- XGBoost
- Scikit-learn
- Pandas and NumPy
- SHAP
- Streamlit
- FastAPI
- Docker

## Key Features
- Credit card fraud detection
- Handling highly imbalanced datasets
- Machine learning model evaluation
- Fraud detection threshold optimization
- SHAP-based model explainability
- Transaction risk classification
- FastAPI prediction endpoint
- API key authentication
- Interactive Streamlit dashboard
- Basic data drift monitoring
- Model performance monitoring

## Model Performance

| Metric | Result |
|---|---:|
| ROC-AUC | 0.9779 |
| PR-AUC | 0.7792 |
| Fraud Recall | 80.00% |
| False Positive Rate | 0.0512% |
| Average Model Prediction Latency | 6.96 ms |

## Project Structure

```text
SentinelGuard/
├── app/
│   ├── sentinelguard_api.py
│   ├── sentinelguard_dashboard.py
│   ├── sentinelguard_security.py
│   └── predict.py
├── data/
├── models/
│   └── SentinelGuard_XGBoost.json
├── notebooks/
├── reports/
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/parinithagirish/SentinelGuard.git
cd SentinelGuard
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Streamlit Dashboard

```bash
python -m streamlit run app/sentinelguard_dashboard.py
```

## Run the FastAPI Backend

```bash
python -m uvicorn sentinelguard_api:app --app-dir app --reload
```

API documentation:

`http://127.0.0.1:8000/docs`

## Dataset
Kaggle Credit Card Fraud Detection Dataset (MLG-ULB).

The dataset contains anonymized transaction features and a highly imbalanced fraud class.

## Explainable AI
SHAP (SHapley Additive exPlanations) was used to understand feature contributions to the model's predictions.

## Important Note
The dashboard currently uses demonstration values for anonymized PCA features V1–V28. Its predictions are for demonstration purposes only and should not be used for actual banking decisions.

## Project Status
Completed — Machine Learning Model, Evaluation, Explainability, API, Security, Monitoring, and Dashboard.

## Author
Parinitha G.

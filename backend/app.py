try:
    from fastapi import FastAPI  # type: ignore
except ImportError:  # pragma: no cover - provide friendly error when FastAPI is unavailable
    class FastAPI:  # minimal stand-in to avoid import errors in editors/tools
        def __init__(self, *args, **kwargs):
            raise ImportError(
                "FastAPI is not installed in the current environment. Install it with: pip install fastapi"
            )
import pandas as pd

from backend.schemas import PatientData
from backend.model_loader import model

app = FastAPI(
    title="Blood Glucose Prediction API",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "message": "Blood Glucose Prediction API Running"
    }


@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }


@app.post("/predict")
def predict(data: PatientData):

    df = pd.DataFrame([data.dict()])

    prediction = model.predict(df)

    return {
        "Estimated_Glucose": round(float(prediction[0]), 2),
        "Unit": "mg/dL"
    }
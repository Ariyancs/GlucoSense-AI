from fastapi import APIRouter, HTTPException

from backend.app.schemas.patient import PatientData
from backend.app.schemas.response import APIResponse
from backend.app.services.prediction_service import PredictionService

router = APIRouter()


@router.post("/predict", response_model=APIResponse)
def predict(patient: PatientData):
    try:
        glucose = PredictionService.predict(patient)

        return APIResponse(
            success=True,
            message="Prediction generated successfully.",
            data={
                "Estimated_Glucose": glucose,
                "Unit": "mg/dL"
            }
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
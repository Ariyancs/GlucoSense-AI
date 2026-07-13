from fastapi import APIRouter, HTTPException

from backend.app.schemas.patient import PatientData
from backend.app.schemas.explain_schema import ExplainResponse

from backend.app.explainability.shap_service import explain_prediction

router = APIRouter(
    prefix="/explain",
    tags=["Explainability"]
)


@router.post(
    "/",
    response_model=ExplainResponse
)
def explain(patient: PatientData):

    try:

        result = explain_prediction(
            patient.model_dump()
        )

        return ExplainResponse(**result)

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
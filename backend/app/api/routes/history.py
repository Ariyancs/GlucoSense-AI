from fastapi import APIRouter

from backend.app.schemas.response import APIResponse
from backend.app.services.history_service import HistoryService

router = APIRouter()


@router.get("/history", response_model=APIResponse)
def history():

    data = HistoryService.get_all_predictions()

    return APIResponse(

        success=True,

        message="Prediction history fetched successfully.",

        data=data

    )
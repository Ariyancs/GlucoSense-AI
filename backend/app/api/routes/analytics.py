from fastapi import APIRouter

from backend.app.schemas.response import APIResponse
from backend.app.services.analytics_service import AnalyticsService

router = APIRouter()


@router.get(
    "/analytics",
    response_model=APIResponse
)
def analytics():

    data = AnalyticsService.get_analytics()

    return APIResponse(

        success=True,

        message="Analytics generated successfully.",

        data=data

    )
from fastapi import APIRouter

from backend.app.schemas.response import APIResponse

router = APIRouter()


@router.get("/health", response_model=APIResponse)
def health():

    return APIResponse(
        success=True,
        message="API is healthy.",
        data={
            "status": "Healthy"
        }
    )
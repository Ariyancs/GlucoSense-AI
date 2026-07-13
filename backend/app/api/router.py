from fastapi import APIRouter

from backend.app.api.routes.predict import router as predict_router
from backend.app.api.routes.health import router as health_router
from backend.app.api.routes.history import router as history_router
from backend.app.api.routes.analytics import router as analytics_router
from backend.app.api.routes.explain import router as explain_router

router = APIRouter(
    prefix="/api/v1"
)
router.include_router(
    analytics_router,
    tags=["Analytics"]
)

router.include_router(predict_router, tags=["Prediction"])
router.include_router(health_router, tags=["Health"])
router.include_router(history_router, tags=["History"])
router.include_router(explain_router)
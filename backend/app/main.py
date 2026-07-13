from fastapi import FastAPI

from backend.app.api.router import router
from backend.app.core.config import APP_NAME, API_VERSION
from backend.app.core.exceptions import register_exception_handlers

app = FastAPI(
    title=APP_NAME,
    version=API_VERSION
)

register_exception_handlers(app)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Welcome to GlucoSense AI"
    }
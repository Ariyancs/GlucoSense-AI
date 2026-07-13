import joblib

from backend.app.core.config import MODEL_PATH

from backend.app.core.logger import logger

logger.info(f"Loading model from {MODEL_PATH}")

model = joblib.load(MODEL_PATH)

logger.info("Model loaded successfully.")
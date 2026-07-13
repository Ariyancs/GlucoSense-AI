import joblib
import shap

from backend.app.core.config import (
    SHAP_BACKGROUND_PATH,
    MODEL_METADATA_PATH,
)

from backend.app.core.logger import logger
from backend.app.ml.model_loader import model


logger.info("Initializing Explainability Cache...")


# --------------------------------------------------
# Load SHAP Background Dataset
# --------------------------------------------------

background_data = joblib.load(SHAP_BACKGROUND_PATH)

logger.info(
    f"Loaded SHAP background dataset "
    f"({len(background_data)} samples)"
)


# --------------------------------------------------
# Load Metadata
# --------------------------------------------------

metadata = joblib.load(MODEL_METADATA_PATH) if MODEL_METADATA_PATH.suffix == ".pkl" else None


# --------------------------------------------------
# Extract Pipeline Components
# --------------------------------------------------

preprocessor = model.named_steps["preprocessor"]

trained_model = model.named_steps["model"]


# --------------------------------------------------
# Transform Background Dataset
# --------------------------------------------------

background_processed = preprocessor.transform(background_data)


# --------------------------------------------------
# Create SHAP Explainer
# --------------------------------------------------

explainer = shap.LinearExplainer(
    trained_model,
    background_processed
)

logger.info("SHAP Explainer initialized successfully.")
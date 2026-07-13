from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parents[3]

# Explicitly load the .env from the project root
load_dotenv(BASE_DIR / ".env")

APP_NAME = os.getenv("APP_NAME", "GlucoSense AI")
API_VERSION = os.getenv("API_VERSION", "1.0.0")

MODEL_PATH = BASE_DIR / os.getenv("MODEL_PATH", "models/best_model.pkl")
REPORT_FOLDER = BASE_DIR / os.getenv("REPORT_FOLDER", "reports")
RESULT_FOLDER = BASE_DIR / os.getenv("RESULT_FOLDER", "results")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
SHAP_BACKGROUND_PATH = BASE_DIR / "models/shap_background.pkl"
MODEL_METADATA_PATH = BASE_DIR / "models/model_metadata.json"
EXPLAINABILITY_FOLDER = RESULT_FOLDER / "explainability"

MONGODB_URI = os.getenv("MONGODB_URI")
DATABASE_NAME = os.getenv("DATABASE_NAME", "glucosense_ai")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "prediction_history")
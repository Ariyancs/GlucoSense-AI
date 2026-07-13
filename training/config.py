from pathlib import Path

# ===============================
# Project Paths
# ===============================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_ROOT / "data" / "diabetes.csv"

MODEL_DIR = PROJECT_ROOT / "models"

RESULT_DIR = PROJECT_ROOT / "results"

BEST_MODEL_PATH = MODEL_DIR / "best_model.pkl"

METADATA_PATH = MODEL_DIR / "model_metadata.json"

SHAP_BACKGROUND_PATH = MODEL_DIR / "shap_background.pkl"

# ===============================
# ML Configuration
# ===============================

RANDOM_STATE = 42

TEST_SIZE = 0.20

CV_FOLDS = 5

TARGET_COLUMN = "Glucose"

FEATURE_COLUMNS = [

    "Pregnancies",

    "BloodPressure",

    "SkinThickness",

    "Insulin",

    "BMI",

    "DiabetesPedigreeFunction",

    "Age",

    "Outcome"

]
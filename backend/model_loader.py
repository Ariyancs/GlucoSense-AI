import os
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "best_model.pkl")

print("Loading model...")
print(MODEL_PATH)

model = joblib.load(MODEL_PATH)

print("Model Loaded Successfully")
print(type(model))
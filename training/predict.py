import os
import joblib
import pandas as pd

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = os.path.join(BASE_DIR, "models", "glucose_model.pkl")

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load(model_path)

# -----------------------------
# Sample Patient
# -----------------------------
sample = pd.DataFrame([{
    "Pregnancies": 2,
    "BloodPressure": 70,
    "SkinThickness": 30,
    "Insulin": 120,
    "BMI": 28.5,
    "DiabetesPedigreeFunction": 0.45,
    "Age": 35,
    "Outcome": 0
}])

# -----------------------------
# Prediction
# -----------------------------
prediction = model.predict(sample)

print("\n==============================")
print("Estimated Blood Glucose Level")
print("==============================")
print(f"{prediction[0]:.2f} mg/dL")
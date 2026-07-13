import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_path = os.path.join(BASE_DIR, "data", "processed", "diabetes_clean.csv")
model_path = os.path.join(BASE_DIR, "models", "best_model.pkl")
results_dir = os.path.join(BASE_DIR, "results")

os.makedirs(results_dir, exist_ok=True)

# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv(data_path)

X = df.drop(columns=["Glucose"])
y = df["Glucose"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load(model_path)

pred = model.predict(X_test)

# -----------------------------
# Actual vs Predicted
# -----------------------------
plt.figure(figsize=(7,5))
plt.scatter(y_test, pred)
plt.xlabel("Actual Glucose")
plt.ylabel("Predicted Glucose")
plt.title("Actual vs Predicted")
plt.grid(True)
plt.savefig(os.path.join(results_dir, "actual_vs_predicted.png"))
plt.close()

# -----------------------------
# Error Distribution
# -----------------------------
errors = y_test - pred

plt.figure(figsize=(7,5))
plt.hist(errors, bins=20)
plt.xlabel("Prediction Error")
plt.ylabel("Frequency")
plt.title("Error Distribution")
plt.savefig(os.path.join(results_dir, "error_distribution.png"))
plt.close()

# -----------------------------
# Feature Importance
# -----------------------------
if hasattr(model, "feature_importances_"):
    importance = model.feature_importances_

elif hasattr(model, "coef_"):
    importance = np.abs(model.coef_)

else:
    importance = np.ones(len(X.columns))

plt.figure(figsize=(10,5))
plt.bar(X.columns, importance)
plt.xticks(rotation=45)
plt.title("Feature Importance")
plt.tight_layout()
plt.savefig(os.path.join(results_dir, "feature_importance.png"))
plt.close()

print("All graphs generated successfully!")
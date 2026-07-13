import os
import pandas as pd

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

raw_data = os.path.join(BASE_DIR, "data", "diabetes.csv")
processed_folder = os.path.join(BASE_DIR, "data", "processed")

os.makedirs(processed_folder, exist_ok=True)

processed_file = os.path.join(processed_folder, "diabetes_clean.csv")

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv(raw_data)

print("Original Shape :", df.shape)

# -----------------------------
# Replace impossible values with NaN
# -----------------------------
columns = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]

for col in columns:
    df[col] = df[col].replace(0, pd.NA)

# -----------------------------
# Fill missing values
# -----------------------------
for col in columns:
    df[col] = df[col].fillna(df[col].median())

print("\nMissing Values After Cleaning:\n")
print(df.isnull().sum())

# -----------------------------
# Save Clean Dataset
# -----------------------------
df.to_csv(processed_file, index=False)

print("\nClean dataset saved at:")
print(processed_file)

print("\nFinal Shape :", df.shape)
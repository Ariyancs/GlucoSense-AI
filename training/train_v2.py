import warnings
warnings.filterwarnings("ignore")

from datetime import datetime
import pandas as pd

from training.pipeline_builder import build_pipeline
from training.hyperparameter_tuner import tune_model
from training.model_registry import MODEL_REGISTRY
from training.metric_utils import (
    evaluate_model,
    cross_validation_score
)
from training.preprocessing import preprocess
from training.save_utils import (
    save_model,
    save_metadata,
    save_comparison,
    save_shap_background
)

print("=" * 70)
print("🩸 GlucoSense AI v2 - Enterprise Training Pipeline")
print("=" * 70)

# ---------------------------------------------------
# Load Dataset
# ---------------------------------------------------

print("\nLoading dataset...")

X_train, X_test, y_train, y_test, X, y = preprocess()

print(f"Training Samples : {len(X_train)}")
print(f"Testing Samples  : {len(X_test)}")

results = []

best_pipeline = None
best_score = float("-inf")
best_model_name = ""

# ---------------------------------------------------
# Train Every Model
# ---------------------------------------------------

for model_name, model in MODEL_REGISTRY.items():

    print(f"\nTraining {model_name}...")

    # Build Pipeline
    pipeline = build_pipeline(model)

    # Hyperparameter Tuning
    tuned_pipeline = tune_model(
        pipeline,
        X_train,
        y_train
    )

    if tuned_pipeline is not None:
        pipeline = tuned_pipeline

    # Evaluate Model
    metrics = evaluate_model(
        pipeline,
        X_train,
        X_test,
        y_train,
        y_test
    )

    # Cross Validation
    cv = cross_validation_score(
        pipeline,
        X,
        y
    )

    metrics["CV"] = cv
    metrics["Model"] = model_name

    results.append(metrics)

    print(
        f"MAE={metrics['MAE']:.4f} | "
        f"RMSE={metrics['RMSE']:.4f} | "
        f"R²={metrics['R2']:.4f} | "
        f"CV={metrics['CV']:.4f}"
    )

    # Save Best Model
    if metrics["R2"] > best_score:
        best_score = metrics["R2"]
        best_pipeline = pipeline
        best_model_name = model_name

# ---------------------------------------------------
# Comparison Table
# ---------------------------------------------------

comparison = pd.DataFrame(results)
comparison = comparison.sort_values(
    by="R2",
    ascending=False
).reset_index(drop=True)

print("\n")
print("=" * 70)
print("MODEL COMPARISON")
print("=" * 70)
print(comparison)

# ---------------------------------------------------
# Train Best Model Again
# ---------------------------------------------------

print(f"\nRetraining Best Model ({best_model_name}) on Training Data...")

best_pipeline.fit(X_train, y_train)

# ---------------------------------------------------
# Save SHAP Background Data
# ---------------------------------------------------

background_sample = X_train.sample(
    n=min(200, len(X_train)),
    random_state=42
)

save_shap_background(background_sample)

# ---------------------------------------------------
# Save Model & Results
# ---------------------------------------------------

save_model(best_pipeline)

save_comparison(comparison)

metadata = {
    "model_name": best_model_name,
    "version": "2.0",
    "trained_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "mae": float(comparison.iloc[0]["MAE"]),
    "rmse": float(comparison.iloc[0]["RMSE"]),
    "r2": float(comparison.iloc[0]["R2"]),
    "cv_score": float(comparison.iloc[0]["CV"]),
    "dataset": "Pima Indians Diabetes"
}

save_metadata(metadata)

# ---------------------------------------------------
# Training Summary
# ---------------------------------------------------

print("\n")
print("=" * 70)
print("TRAINING COMPLETED SUCCESSFULLY")
print("=" * 70)

print(f"🏆 Best Model : {best_model_name}")
print(f"📈 R² Score   : {comparison.iloc[0]['R2']:.4f}")
print(f"📉 MAE        : {comparison.iloc[0]['MAE']:.4f}")
print(f"📊 RMSE       : {comparison.iloc[0]['RMSE']:.4f}")
print(f"✅ CV Score   : {comparison.iloc[0]['CV']:.4f}")

print("\nSaved Files")
print("✔ models/best_model.pkl")
print("✔ models/model_metadata.json")
print("✔ results/model_comparison.csv")
print("✔ models/shap_background.pkl")

print("\n🚀 GlucoSense AI v2 Training Pipeline Finished.")
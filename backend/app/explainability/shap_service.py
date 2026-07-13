from typing import Dict, List

import pandas as pd

from backend.app.explainability.cache import (
    model,
    explainer,
    preprocessor,
)
from backend.app.explainability.interpreter import (
    generate_clinical_interpretation
)


FEATURE_NAMES = [
    "Pregnancies",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age",
    "Outcome"
]


def explain_prediction(patient_data: Dict):

    # ---------------------------------------
    # Convert input to DataFrame
    # ---------------------------------------

    df = pd.DataFrame([patient_data])

    # ---------------------------------------
    # Prediction
    # ---------------------------------------

    prediction = float(model.predict(df)[0])

    # ---------------------------------------
    # Transform Data
    # ---------------------------------------

    transformed = preprocessor.transform(df)

    # ---------------------------------------
    # SHAP Values
    # ---------------------------------------

    shap_values = explainer(transformed)
    from backend.app.explainability.plots import (
    generate_bar_plot,
    generate_waterfall_plot
    )
    
    waterfall = generate_waterfall_plot(shap_values)

    bar = generate_bar_plot(shap_values)

    values = shap_values.values[0]

    base_value = float(shap_values.base_values[0])

    # ---------------------------------------
    # Feature Contributions
    # ---------------------------------------

    contributions: List[Dict] = []

    for feature, value, impact in zip(
        FEATURE_NAMES,
        df.iloc[0].tolist(),
        values
    ):

        contributions.append({

            "feature": feature,

            "value": float(value),

            "impact": float(impact)

        })

    contributions.sort(
        key=lambda x: abs(x["impact"]),
        reverse=True
    )

    interpretation = generate_clinical_interpretation(
        prediction,
        base_value,
        contributions
    )

    return {
        "prediction": prediction,
        "base_value": base_value,
        "feature_contributions": contributions,
        "clinical_interpretation": interpretation,
        "plots": {

        "waterfall": waterfall,

        "bar": bar
        }
    }
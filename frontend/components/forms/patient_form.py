"""
=========================================================
GlucoSense AI
Reusable Patient Form
=========================================================
"""

from __future__ import annotations

from typing import Any

import streamlit as st


def patient_form() -> tuple[bool, dict[str, Any]]:
    """
    Render the patient input form.

    Returns
    -------
    submitted : bool
        True when the Predict button is clicked.

    patient_data : dict
        Dictionary matching the backend PatientData schema.
    """

    with st.form(
        "patient_prediction_form",
        clear_on_submit=False,
    ):

        st.subheader("👤 Patient Information")

        col1, col2 = st.columns(2)

        with col1:

            pregnancies = st.number_input(
                "Pregnancies",
                min_value=0,
                max_value=20,
                value=1,
                help="Number of pregnancies."
            )

            blood_pressure = st.number_input(
                "Blood Pressure (mmHg)",
                min_value=0.0,
                max_value=200.0,
                value=72.0,
                step=1.0,
                help="Patient blood pressure."
            )

            skin_thickness = st.number_input(
                "Skin Thickness (mm)",
                min_value=0.0,
                max_value=100.0,
                value=20.0,
                step=1.0,
                help="Triceps skin fold thickness."
            )

            insulin = st.number_input(
                "Insulin (μU/mL)",
                min_value=0.0,
                max_value=900.0,
                value=80.0,
                step=1.0,
                help="2-Hour serum insulin."
            )

        with col2:

            bmi = st.number_input(
                "BMI",
                min_value=0.0,
                max_value=70.0,
                value=30.5,
                step=0.1,
                help="Body Mass Index."
            )

            pedigree = st.number_input(
                "Diabetes Pedigree Function",
                min_value=0.0,
                max_value=3.0,
                value=0.47,
                step=0.01,
                help="Likelihood of diabetes based on family history."
            )

            age = st.number_input(
                "Age",
                min_value=1,
                max_value=120,
                value=30,
                step=1,
                help="Patient age."
            )

            outcome = st.selectbox(
                "Outcome",
                options=[0, 1],
                format_func=lambda x: (
                    "Non-Diabetic (0)"
                    if x == 0
                    else "Diabetic (1)"
                ),
                help="Dataset outcome field required by the trained model."
            )

        st.markdown("---")

        submitted = st.form_submit_button(
            "🩸 Predict Blood Glucose",
            use_container_width=True,
            type="primary",
        )

    patient_data = {

        "Pregnancies": int(pregnancies),

        "BloodPressure": float(blood_pressure),

        "SkinThickness": float(skin_thickness),

        "Insulin": float(insulin),

        "BMI": float(bmi),

        "DiabetesPedigreeFunction": float(pedigree),

        "Age": int(age),

        "Outcome": int(outcome),

    }

    return submitted, patient_data
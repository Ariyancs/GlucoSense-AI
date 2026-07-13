"""
=========================================================
GlucoSense AI
Predict Page
=========================================================
Professional Healthcare Prediction Interface
"""

from __future__ import annotations

import streamlit as st

from components.explainability.shap_display import (
    render_explainability,
)

from components.forms.patient_form import (
    patient_form,
)

from components.prediction.result_cards import (
    clinical_card,
    prediction_card,
    prediction_summary,
    risk_card,
    summary_metrics,
)

from services.api import (
    check_health,
    explain,
    predict,
)

from styles.style import load_css


# =========================================================
# Page Config
# =========================================================

st.set_page_config(
    page_title="Predict | GlucoSense AI",
    page_icon="🩸",
    layout="wide",
)

load_css()

# =========================================================
# Session State
# =========================================================

if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None

if "explain_result" not in st.session_state:
    st.session_state.explain_result = None

# =========================================================
# Header
# =========================================================

st.markdown(
    """
<div class="page-title">

🩸 Blood Glucose Prediction

</div>

<div class="page-subtitle">

AI-powered prediction with explainable machine learning.

</div>
""",
    unsafe_allow_html=True,
)

# =========================================================
# Backend Status
# =========================================================

backend_online = check_health()

status_col1, status_col2 = st.columns([4, 1])

with status_col1:

    if backend_online:

        st.success("Backend Connected")

    else:

        st.error("Backend Offline")

with status_col2:

    st.caption("FastAPI")

st.divider()

# =========================================================
# Layout
# =========================================================

left_column, right_column = st.columns(
    [1.2, 1],
    gap="large",
)

# =========================================================
# Left Panel
# =========================================================

with left_column:

    submitted, patient = patient_form()

# =========================================================
# Right Panel
# =========================================================

with right_column:

    st.markdown(
        """
<div class="glass-card">

<h3>ℹ Prediction Information</h3>

This AI model estimates the patient's blood glucose
level using clinical features.

The prediction is accompanied by SHAP explainability,
allowing clinicians to understand which features
contributed most to the prediction.

</div>
""",
        unsafe_allow_html=True,
    )

# =========================================================
# Prediction Workflow
# =========================================================

if submitted:

    progress = st.progress(0)

    status = st.empty()

    try:

        status.info("Preparing patient data...")

        progress.progress(10)

        prediction_response = predict(patient)

        progress.progress(45)

        status.info("Running explainability engine...")

        explain_response = explain(patient)

        progress.progress(80)

        st.session_state.prediction_result = prediction_response

        st.session_state.explain_result = explain_response

        progress.progress(100)

        status.success(
            "Prediction completed successfully."
        )

    except Exception as e:

        progress.empty()

        status.empty()

        st.error(f"Prediction failed\n\n{e}")

# =========================================================
# Read Session State
# =========================================================

prediction_response = st.session_state.prediction_result

explain_response = st.session_state.explain_result

# =========================================================
# Stop Here If Nothing To Show
# =========================================================

if prediction_response is None:

    st.info(
        "Fill the patient information and click "
        "'Predict Blood Glucose' to begin."
    )

    st.stop()

# =========================================================
# Extract Prediction
# =========================================================

glucose = prediction_response["data"]["Estimated_Glucose"]

unit = prediction_response["data"]["Unit"]

st.divider()

st.header("Prediction Result")

prediction_summary(glucose)

prediction_card(
    glucose=glucose,
    unit=unit,
)

risk_card(glucose)
# ==========================================================
# Clinical Interpretation
# ==========================================================

if explain_response is not None:

    st.divider()

    clinical_card(
        explain_response["clinical_interpretation"]
    )

    summary_metrics(
        prediction=explain_response["prediction"],
        base_value=explain_response["base_value"],
    )

    render_explainability(explain_response)

# ==========================================================
# Download Section
# ==========================================================

st.divider()

st.subheader("📥 Export Prediction")

col1, col2 = st.columns(2)

with col1:

    if prediction_response:

        prediction_text = f"""
=============================
GlucoSense AI Prediction Report
=============================

Estimated Glucose :
{glucose:.2f} {unit}

Prediction Time :
{__import__("datetime").datetime.now()}

Patient Information
-------------------

Pregnancies :
{patient["Pregnancies"]}

Blood Pressure :
{patient["BloodPressure"]}

Skin Thickness :
{patient["SkinThickness"]}

Insulin :
{patient["Insulin"]}

BMI :
{patient["BMI"]}

Diabetes Pedigree Function :
{patient["DiabetesPedigreeFunction"]}

Age :
{patient["Age"]}

Outcome :
{patient["Outcome"]}

Clinical Interpretation
-----------------------

{explain_response["clinical_interpretation"]}
"""

        st.download_button(
            "📄 Download Report",
            prediction_text,
            file_name="prediction_report.txt",
            mime="text/plain",
            use_container_width=True,
        )

with col2:

    if prediction_response:

        import pandas as pd

        df = pd.DataFrame(
            [
                {
                    "Estimated Glucose": glucose,
                    "Unit": unit,
                    "Pregnancies": patient["Pregnancies"],
                    "BloodPressure": patient["BloodPressure"],
                    "SkinThickness": patient["SkinThickness"],
                    "Insulin": patient["Insulin"],
                    "BMI": patient["BMI"],
                    "DiabetesPedigreeFunction":
                        patient["DiabetesPedigreeFunction"],
                    "Age": patient["Age"],
                    "Outcome": patient["Outcome"],
                }
            ]
        )

        csv = df.to_csv(index=False)

        st.download_button(
            "📊 Download CSV",
            csv,
            file_name="prediction.csv",
            mime="text/csv",
            use_container_width=True,
        )

# ==========================================================
# Quick Summary
# ==========================================================

st.divider()

st.subheader("📋 Prediction Summary")

summary_col1, summary_col2, summary_col3 = st.columns(3)

with summary_col1:

    st.metric(
        "Predicted Glucose",
        f"{glucose:.2f} {unit}",
    )

with summary_col2:

    if glucose < 100:

        risk = "Low Risk"

    elif glucose < 140:

        risk = "Moderate Risk"

    else:

        risk = "High Risk"

    st.metric(
        "Risk",
        risk,
    )

with summary_col3:

    st.metric(
        "Explainability",
        "Available",
    )

# ==========================================================
# Tips
# ==========================================================

with st.expander("💡 Clinical Notes"):

    st.markdown(
        """
- This prediction is generated using the trained Machine Learning model.

- SHAP Explainability shows how every feature contributed to the prediction.

- Predictions are intended for decision support and should not replace professional medical advice.

- Review the patient's complete medical history before making any clinical decision.
"""
    )

# ==========================================================
# Footer
# ==========================================================

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown(
    """
<div class="footer">

🩸 <b>GlucoSense AI</b><br>

Machine Learning Based Blood Glucose Prediction Platform

<br><br>

Developed using

FastAPI • Scikit-Learn • SHAP • MongoDB Atlas • Streamlit

</div>
""",
    unsafe_allow_html=True,
)
"""
=========================================================
GlucoSense AI
Prediction Result Components
=========================================================
"""

from __future__ import annotations

from datetime import datetime

import streamlit as st


# --------------------------------------------------------
# Risk Calculation
# --------------------------------------------------------

def get_risk(glucose: float) -> tuple[str, str, str]:
    """
    Returns
    -------
    (Risk Label, Color, Icon)
    """

    if glucose < 100:

        return (
            "Low Risk",
            "#16a34a",
            "🟢"
        )

    elif glucose < 140:

        return (
            "Moderate Risk",
            "#f59e0b",
            "🟠"
        )

    return (
        "High Risk",
        "#dc2626",
        "🔴"
    )


# --------------------------------------------------------
# Prediction Card
# --------------------------------------------------------

def prediction_card(
    glucose: float,
    unit: str = "mg/dL"
):

    st.markdown(
        """
        <div class='glass-card'>
        <h3>🩸 Blood Glucose Prediction</h3>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Estimated Glucose",
            f"{glucose:.2f}",
            unit,
        )

    with col2:

        st.metric(
            "Generated",
            datetime.now().strftime(
                "%H:%M:%S"
            ),
        )

    with col3:

        st.metric(
            "Unit",
            unit,
        )


# --------------------------------------------------------
# Risk Card
# --------------------------------------------------------

def risk_card(glucose: float):

    risk, color, icon = get_risk(glucose)

    st.markdown(
        f"""
<div
style="
padding:20px;
border-radius:18px;
background:{color}15;
border-left:8px solid {color};
margin-top:15px;
">

<h3>{icon} {risk}</h3>

<p style="font-size:16px;">

Estimated Blood Glucose:
<b>{glucose:.2f} mg/dL</b>

</p>

</div>
""",
        unsafe_allow_html=True,
    )


# --------------------------------------------------------
# Summary Metrics
# --------------------------------------------------------

def summary_metrics(
    prediction: float,
    base_value: float,
):

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Prediction",
            f"{prediction:.2f}"
        )

    with col2:

        st.metric(
            "Base Value",
            f"{base_value:.2f}"
        )


# --------------------------------------------------------
# Clinical Interpretation
# --------------------------------------------------------

def clinical_card(text: str):

    st.markdown(
        """
<div class='glass-card'>
<h3>🩺 Clinical Interpretation</h3>
</div>
""",
        unsafe_allow_html=True,
    )

    st.info(text)


# --------------------------------------------------------
# Prediction Summary
# --------------------------------------------------------

def prediction_summary(
    glucose: float,
):

    risk, _, icon = get_risk(glucose)

    st.markdown(
        f"""
<div
style="
background:white;
padding:25px;
border-radius:20px;
box-shadow:0 10px 25px rgba(0,0,0,.08);
">

<h2>{icon} Prediction Summary</h2>

<hr>

<h1 style="color:#2563eb;">

{glucose:.2f}

</h1>

<p>

Estimated Blood Glucose

</p>

<h4>

Risk Level :
<b>{risk}</b>

</h4>

</div>
""",
        unsafe_allow_html=True,
    )


# --------------------------------------------------------
# Divider
# --------------------------------------------------------

def section_divider():

    st.markdown("<br>", unsafe_allow_html=True)

    st.divider()

    st.markdown("<br>", unsafe_allow_html=True)
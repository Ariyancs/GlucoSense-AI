"""
=========================================================
GlucoSense AI
SHAP Explainability Component
=========================================================
"""

from __future__ import annotations

import os

import pandas as pd
import plotly.express as px
import streamlit as st
from PIL import Image


# =========================================================
# Feature Contribution DataFrame
# =========================================================

def contribution_dataframe(explain: dict) -> pd.DataFrame:

    rows = []

    for feature in explain.get("feature_contributions", []):

        rows.append(
            {
                "Feature": feature["feature"],
                "Value": feature["value"],
                "Impact": feature["impact"],
            }
        )

    return pd.DataFrame(rows)


# =========================================================
# Clinical Interpretation
# =========================================================

def clinical_interpretation(text: str):

    st.markdown("### 🩺 Clinical Interpretation")
    st.info(text)


# =========================================================
# Feature Contribution Table
# =========================================================

def contribution_table(df: pd.DataFrame):

    st.markdown("### 📊 Feature Contributions")

    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True,
    )


# =========================================================
# Plotly Contribution Chart
# =========================================================

def contribution_chart(df: pd.DataFrame):

    if df.empty:
        return

    plot_df = df.sort_values(
        "Impact",
        ascending=False,
    )

    fig = px.bar(
        plot_df,
        x="Impact",
        y="Feature",
        orientation="h",
        text="Impact",
        color="Impact",
        color_continuous_scale="Blues",
        title="Feature Impact",
    )

    fig.update_layout(
        template="plotly_white",
        height=500,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20,
        ),
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )


# =========================================================
# Positive Contributors
# =========================================================

def positive_contributors(df: pd.DataFrame):

    st.markdown("### 🟢 Positive Contributors")

    positive = df[df["Impact"] > 0]

    if positive.empty:
        st.info("No positive contributors.")
        return

    st.dataframe(
        positive.sort_values(
            "Impact",
            ascending=False,
        ),
        hide_index=True,
        use_container_width=True,
    )


# =========================================================
# Negative Contributors
# =========================================================

def negative_contributors(df: pd.DataFrame):

    st.markdown("### 🔴 Negative Contributors")

    negative = df[df["Impact"] < 0]

    if negative.empty:
        st.info("No negative contributors.")
        return

    st.dataframe(
        negative.sort_values("Impact"),
        hide_index=True,
        use_container_width=True,
    )


# =========================================================
# SHAP Images
# =========================================================

def shap_images(explain: dict):

    plots = explain.get("plots", {})

    waterfall_path = plots.get("waterfall")
    bar_path = plots.get("bar")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 🌊 Waterfall Plot")

        if not waterfall_path:
            st.warning("Waterfall path missing.")
        elif not os.path.exists(waterfall_path):
            st.error(f"File not found:\n{waterfall_path}")
        else:
            try:
                image = Image.open(waterfall_path)
                st.image(
                    image,
                    caption="SHAP Waterfall Plot",
                    use_container_width=True,
                )
            except Exception as e:
                st.exception(e)

    with col2:

        st.markdown("### 📈 SHAP Bar Plot")

        if not bar_path:
            st.warning("Bar plot path missing.")
        elif not os.path.exists(bar_path):
            st.error(f"File not found:\n{bar_path}")
        else:
            try:
                image = Image.open(bar_path)
                st.image(
                    image,
                    caption="SHAP Feature Importance",
                    use_container_width=True,
                )
            except Exception as e:
                st.exception(e)


# =========================================================
# Complete Explainability Dashboard
# =========================================================

def render_explainability(explain: dict):

    st.divider()

    st.header("🧠 AI Explainability")

    st.metric(
        "Prediction",
        f"{explain.get('prediction', 0):.2f} mg/dL",
    )

    st.metric(
        "Base Value",
        f"{explain.get('base_value', 0):.2f}",
    )

    clinical_interpretation(
        explain.get(
            "clinical_interpretation",
            "No interpretation available.",
        )
    )

    df = contribution_dataframe(explain)

    contribution_table(df)

    contribution_chart(df)

    left, right = st.columns(2)

    with left:
        positive_contributors(df)

    with right:
        negative_contributors(df)

    shap_images(explain)
"""
=========================================================
Advanced Analytics Charts
=========================================================
"""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# =========================================================
# MONTHLY TREND
# =========================================================

def monthly_trend(df: pd.DataFrame):

    if df.empty:
        st.info("No monthly data available.")
        return

    monthly = (
        df.groupby("month")["glucose"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        monthly,
        x="month",
        y="glucose",
        text="glucose",
        title="Monthly Average Blood Glucose",
        color="glucose",
        color_continuous_scale="Blues",
    )

    fig.update_layout(
        template="plotly_white",
        height=450,
        xaxis_title="Month",
        yaxis_title="Average Glucose (mg/dL)",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )


# =========================================================
# DAILY TREND
# =========================================================

def daily_trend(df: pd.DataFrame):

    if df.empty:
        st.info("No daily trend available.")
        return

    daily = (
        df.groupby("date")["glucose"]
        .mean()
        .reset_index()
    )

    fig = px.line(
        daily,
        x="date",
        y="glucose",
        markers=True,
        title="Daily Average Glucose",
    )

    fig.update_layout(
        template="plotly_white",
        height=450,
        hovermode="x unified",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )
# =========================================================
# HEATMAP
# =========================================================

def glucose_heatmap(df: pd.DataFrame):

    if df.empty:
        return

    heat = (
        df.groupby(["month", "date"])
        .mean(numeric_only=True)
        .reset_index()
    )

    fig = px.density_heatmap(
        heat,
        x="date",
        y="month",
        z="glucose",
        color_continuous_scale="Blues",
        title="Glucose Heatmap",
    )

    fig.update_layout(
        template="plotly_white",
        height=500,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )


# =========================================================
# TOP 10 HIGHEST
# =========================================================

def highest_predictions(df):

    if df.empty:
        return

    top = (
        df.sort_values(
            "glucose",
            ascending=False,
        )
        .head(10)
    )

    fig = px.bar(
        top,
        x="created_at",
        y="glucose",
        text="glucose",
        color="glucose",
        title="Top 10 Highest Predictions",
        color_continuous_scale="Reds",
    )

    fig.update_layout(
        template="plotly_white",
        height=450,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )


# =========================================================
# LOWEST 10
# =========================================================

def lowest_predictions(df):

    if df.empty:
        return

    low = (
        df.sort_values(
            "glucose"
        )
        .head(10)
    )

    fig = px.bar(
        low,
        x="created_at",
        y="glucose",
        text="glucose",
        color="glucose",
        title="Lowest Predictions",
        color_continuous_scale="Greens",
    )

    fig.update_layout(
        template="plotly_white",
        height=450,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )
# =========================================================
# DONUT CHART
# =========================================================

def donut_chart(df):

    if df.empty:
        return

    low = (df["glucose"] < 100).sum()

    moderate = (
        (df["glucose"] >= 100)
        &
        (df["glucose"] < 140)
    ).sum()

    high = (df["glucose"] >= 140).sum()

    risk = pd.DataFrame(
        {
            "Risk": [
                "Low",
                "Moderate",
                "High",
            ],
            "Count": [
                low,
                moderate,
                high,
            ],
        }
    )

    fig = px.pie(
        risk,
        names="Risk",
        values="Count",
        hole=.6,
        title="Overall Risk Distribution",
    )

    fig.update_layout(
        template="plotly_white",
        height=450,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )


# =========================================================
# KPI SUMMARY
# =========================================================

def summary_statistics(df):

    if df.empty:
        return

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Average",
            f"{df['glucose'].mean():.2f}"
        )

    with c2:
        st.metric(
            "Maximum",
            f"{df['glucose'].max():.2f}"
        )

    with c3:
        st.metric(
            "Minimum",
            f"{df['glucose'].min():.2f}"
        )

    with c4:
        st.metric(
            "Median",
            f"{df['glucose'].median():.2f}"
        )
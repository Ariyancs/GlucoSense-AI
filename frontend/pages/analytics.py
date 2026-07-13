"""
=========================================================
GlucoSense AI
Analytics Dashboard
=========================================================
"""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from services.api import (
    check_health,
    get_analytics,
    get_history,
)

from styles.style import load_css

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Analytics | GlucoSense AI",
    page_icon="📊",
    layout="wide",
)

load_css()

# =========================================================
# HEADER
# =========================================================

st.markdown(
    """
<div class="page-title">
📊 Analytics Dashboard
</div>

<div class="page-subtitle">

AI Prediction Analytics & Healthcare Insights

</div>
""",
    unsafe_allow_html=True,
)

st.divider()

# =========================================================
# BACKEND STATUS
# =========================================================

if check_health():

    st.success("Backend Connected Successfully")

else:

    st.error("Backend Offline")

    st.stop()

# =========================================================
# LOAD ANALYTICS
# =========================================================

try:

    analytics_response = get_analytics()

    analytics = analytics_response["data"]

except Exception as e:

    st.error(e)

    st.stop()

# =========================================================
# LOAD HISTORY
# =========================================================

try:

    history_response = get_history()

    history = history_response["data"]

except Exception:

    history = []

history_df = pd.DataFrame(history)

# =========================================================
# SAFE VALUES
# =========================================================

total_predictions = analytics.get(
    "total_predictions",
    0,
)

average_glucose = analytics.get(
    "average_glucose",
    0,
)

highest_glucose = analytics.get(
    "highest_glucose",
    0,
)

lowest_glucose = analytics.get(
    "lowest_glucose",
    0,
)

latest_predictions = analytics.get(
    "latest_predictions",
    [],
)

# =========================================================
# KPI SECTION
# =========================================================

st.subheader("Executive Analytics")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Total Predictions",
        total_predictions,
    )

with col2:

    st.metric(
        "Average Glucose",
        f"{average_glucose:.2f} mg/dL",
    )

with col3:

    st.metric(
        "Highest",
        f"{highest_glucose:.2f} mg/dL",
    )

with col4:

    st.metric(
        "Lowest",
        f"{lowest_glucose:.2f} mg/dL",
    )

st.divider()

# =========================================================
# PREPARE DATA
# =========================================================

if not history_df.empty:

    history_df["glucose"] = history_df["prediction"].apply(
        lambda x: x.get(
            "Estimated_Glucose",
            0,
        )
    )

    history_df["created_at"] = pd.to_datetime(
        history_df["created_at"],
        errors="coerce",
    )

    history_df["date"] = history_df[
        "created_at"
    ].dt.date

    history_df["month"] = history_df[
        "created_at"
    ].dt.strftime("%b %Y")

else:

    history_df = pd.DataFrame(
        columns=[
            "glucose",
            "created_at",
            "date",
            "month",
        ]
    )

st.info(
    f"Loaded {len(history_df)} prediction records."
)

st.divider()
# =========================================================
# DAILY PREDICTION TREND
# =========================================================

st.subheader("📈 Daily Prediction Trend")

if not history_df.empty:

    daily_df = (
        history_df
        .groupby("date")["glucose"]
        .mean()
        .reset_index()
    )

    fig = px.line(
        daily_df,
        x="date",
        y="glucose",
        markers=True,
        title="Average Daily Blood Glucose",
    )

    fig.update_layout(
        template="plotly_white",
        height=450,
        xaxis_title="Date",
        yaxis_title="Average Glucose (mg/dL)",
        hovermode="x unified",
    )

    fig.update_traces(
        line_width=3,
        marker_size=8,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

else:

    st.info("No prediction data available.")

st.divider()

# =========================================================
# MONTHLY ANALYSIS
# =========================================================

st.subheader("📅 Monthly Analysis")

if not history_df.empty:

    monthly_df = (
        history_df
        .groupby("month")["glucose"]
        .mean()
        .reset_index()
    )

    monthly_chart = px.bar(
        monthly_df,
        x="month",
        y="glucose",
        text="glucose",
        title="Average Monthly Blood Glucose",
        color="glucose",
        color_continuous_scale="Blues",
    )

    monthly_chart.update_layout(
        template="plotly_white",
        height=450,
        xaxis_title="Month",
        yaxis_title="Average Glucose (mg/dL)",
    )

    st.plotly_chart(
        monthly_chart,
        use_container_width=True,
    )

else:

    st.info("No monthly analytics available.")

st.divider()

# =========================================================
# HISTOGRAM
# =========================================================

left, right = st.columns(2)

with left:

    st.subheader("📊 Glucose Distribution")

    if not history_df.empty:

        histogram = px.histogram(
            history_df,
            x="glucose",
            nbins=20,
            title="Distribution of Predictions",
        )

        histogram.update_layout(
            template="plotly_white",
            height=450,
        )

        st.plotly_chart(
            histogram,
            use_container_width=True,
        )

    else:

        st.info("No distribution available.")

# =========================================================
# RISK DISTRIBUTION
# =========================================================

with right:

    st.subheader("🚨 Risk Distribution")

    if not history_df.empty:

        low = (history_df["glucose"] < 100).sum()

        moderate = (
            (history_df["glucose"] >= 100)
            &
            (history_df["glucose"] < 140)
        ).sum()

        high = (
            history_df["glucose"] >= 140
        ).sum()

        risk_df = pd.DataFrame({

            "Risk":[
                "Low",
                "Moderate",
                "High"
            ],

            "Count":[
                low,
                moderate,
                high
            ]

        })

        pie = px.pie(
            risk_df,
            names="Risk",
            values="Count",
            hole=.45,
            title="Prediction Risk Distribution",
        )

        pie.update_layout(
            template="plotly_white",
            height=450,
        )

        st.plotly_chart(
            pie,
            use_container_width=True,
        )

    else:

        st.info("No risk data available.")

st.divider()
# =========================================================
# GAUGE METER
# =========================================================

st.subheader("🎯 Average Glucose Gauge")

gauge = go.Figure(
    go.Indicator(
        mode="gauge+number",
        value=average_glucose,
        number={"suffix": " mg/dL"},
        title={"text": "Average Blood Glucose"},
        gauge={
            "axis": {"range": [0, 250]},
            "bar": {"color": "#2563eb"},
            "steps": [
                {"range": [0, 100], "color": "#dcfce7"},
                {"range": [100, 140], "color": "#fef3c7"},
                {"range": [140, 250], "color": "#fee2e2"},
            ],
            "threshold": {
                "line": {
                    "color": "red",
                    "width": 4,
                },
                "value": average_glucose,
            },
        },
    )
)

gauge.update_layout(
    template="plotly_white",
    height=400,
)

st.plotly_chart(
    gauge,
    use_container_width=True,
)

st.divider()

# =========================================================
# BOX & VIOLIN PLOT
# =========================================================

chart1, chart2 = st.columns(2)

with chart1:

    st.subheader("📦 Box Plot")

    if not history_df.empty:

        box = px.box(
            history_df,
            y="glucose",
            title="Glucose Spread",
        )

        box.update_layout(
            template="plotly_white",
            height=450,
        )

        st.plotly_chart(
            box,
            use_container_width=True,
        )

    else:

        st.info("No data available.")

with chart2:

    st.subheader("🎻 Violin Plot")

    if not history_df.empty:

        violin = px.violin(
            history_df,
            y="glucose",
            box=True,
            points="all",
            title="Glucose Distribution",
        )

        violin.update_layout(
            template="plotly_white",
            height=450,
        )

        st.plotly_chart(
            violin,
            use_container_width=True,
        )

    else:

        st.info("No data available.")

st.divider()

# =========================================================
# TOP HIGHEST PREDICTIONS
# =========================================================

st.subheader("🔥 Highest Predicted Glucose")

if not history_df.empty:

    highest_df = history_df.sort_values(
        "glucose",
        ascending=False,
    ).head(10)

    highest_display = highest_df[
        [
            "created_at",
            "glucose",
        ]
    ].copy()

    highest_display.columns = [
        "Prediction Time",
        "Blood Glucose (mg/dL)",
    ]

    st.dataframe(
        highest_display,
        use_container_width=True,
        hide_index=True,
    )

else:

    st.info("No prediction records found.")

st.divider()

# =========================================================
# COMPLETE ANALYTICS TABLE
# =========================================================

st.subheader("📋 Analytics Dataset")

if not history_df.empty:

    analytics_table = history_df.copy()

    if "_id" in analytics_table.columns:
        analytics_table = analytics_table.drop(columns=["_id"])

    if "prediction" in analytics_table.columns:
        analytics_table = analytics_table.drop(columns=["prediction"])

    st.dataframe(
        analytics_table,
        use_container_width=True,
        hide_index=True,
    )

else:

    st.info("Dataset is empty.")

st.divider()
# =========================================================
# EXPORT ANALYTICS
# =========================================================

st.subheader("📤 Export Analytics")

export_col1, export_col2 = st.columns(2)

with export_col1:

    if not history_df.empty:

        csv = history_df.to_csv(index=False)

        st.download_button(
            label="📄 Download Analytics CSV",
            data=csv,
            file_name="glucosense_analytics.csv",
            mime="text/csv",
            use_container_width=True,
        )

with export_col2:

    report = f"""
==============================
GlucoSense AI Analytics Report
==============================

Total Predictions : {total_predictions}

Average Glucose : {average_glucose:.2f} mg/dL

Highest Glucose : {highest_glucose:.2f} mg/dL

Lowest Glucose : {lowest_glucose:.2f} mg/dL

Generated Automatically by
GlucoSense AI Dashboard
"""

    st.download_button(
        label="📑 Download Summary Report",
        data=report,
        file_name="analytics_summary.txt",
        mime="text/plain",
        use_container_width=True,
    )

st.divider()

# =========================================================
# AI GENERATED INSIGHTS
# =========================================================

st.subheader("🤖 AI Insights")

insight1, insight2 = st.columns(2)

with insight1:

    st.markdown(
        f"""
<div class="glass-card">

<h3>📊 Dataset Overview</h3>

<b>Total Predictions</b><br>
{total_predictions}

<br><br>

<b>Average Glucose</b><br>
{average_glucose:.2f} mg/dL

<br><br>

<b>Highest Prediction</b><br>
{highest_glucose:.2f} mg/dL

<br><br>

<b>Lowest Prediction</b><br>
{lowest_glucose:.2f} mg/dL

</div>
""",
        unsafe_allow_html=True,
    )

with insight2:

    if average_glucose < 100:

        insight = """
Overall glucose values are within the normal range.

Continue maintaining a healthy lifestyle.
"""

        color = "#10b981"

    elif average_glucose < 140:

        insight = """
Average glucose is moderately elevated.

Regular monitoring is recommended.
"""

        color = "#f59e0b"

    else:

        insight = """
Average glucose is high.

Medical evaluation is recommended.

Lifestyle modification and clinical
consultation should be considered.
"""

        color = "#ef4444"

    st.markdown(
        f"""
<div style="
padding:25px;
border-left:8px solid {color};
background:{color}15;
border-radius:18px;
">

<h3>⚕ AI Clinical Observation</h3>

<p>

{insight}

</p>

</div>
""",
        unsafe_allow_html=True,
    )

st.divider()

# =========================================================
# DATA QUALITY
# =========================================================

st.subheader("📈 Dataset Quality")

quality1, quality2, quality3 = st.columns(3)

with quality1:

    st.metric(
        "Records",
        len(history_df),
    )

with quality2:

    missing = history_df.isna().sum().sum()

    st.metric(
        "Missing Values",
        int(missing),
    )

with quality3:

    st.metric(
        "Latest Predictions",
        len(latest_predictions),
    )

st.divider()

# =========================================================
# CLINICAL NOTES
# =========================================================

with st.expander("🩺 Clinical Recommendations"):

    st.markdown(
        """
### Recommendations

• Review patient history together with the prediction.

• Blood glucose prediction should support—not replace—clinical judgment.

• Monitor patients with consistently high predicted glucose.

• Consider laboratory confirmation for elevated predictions.

• Use SHAP Explainability to understand feature influence.

• Continue collecting prediction data to improve long-term analytics.

• Export reports for documentation when required.
"""
    )

st.divider()

# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
<div class="footer">

<hr>

<h3>🩸 GlucoSense AI</h3>

<b>Enterprise Blood Glucose Prediction Platform</b>

<br><br>

FastAPI • MongoDB Atlas • Streamlit

<br>

Scikit-Learn • SHAP Explainability • Plotly

<br><br>

Developed for AI-assisted Healthcare Analytics

</div>
""",
    unsafe_allow_html=True,
)
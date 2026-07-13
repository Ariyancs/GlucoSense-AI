"""
=========================================================
GlucoSense AI
Prediction History
=========================================================
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from services.api import (
    check_health,
    get_history,
)

from styles.style import load_css


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Prediction History",
    page_icon="📜",
    layout="wide",
)

load_css()

# =========================================================
# HEADER
# =========================================================

st.markdown(
    """
<div class="page-title">

📜 Prediction History

</div>

<div class="page-subtitle">

Browse all previous blood glucose predictions stored in MongoDB.

</div>
""",
    unsafe_allow_html=True,
)

st.divider()

# =========================================================
# BACKEND HEALTH
# =========================================================

if check_health():

    st.success("Backend Connected")

else:

    st.error("Backend Offline")

    st.stop()

# =========================================================
# LOAD HISTORY
# =========================================================

try:

    response = get_history()

    history = response["data"]

except Exception as e:

    st.error(e)

    st.stop()

history_df = pd.DataFrame(history)

# =========================================================
# PROCESS DATA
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

else:

    history_df = pd.DataFrame(
        columns=[
            "_id",
            "created_at",
            "glucose",
        ]
    )

# =========================================================
# SUMMARY METRICS
# =========================================================

metric1, metric2, metric3 = st.columns(3)

with metric1:

    st.metric(
        "Total Records",
        len(history_df),
    )

with metric2:

    if len(history_df):

        st.metric(
            "Average",
            f"{history_df['glucose'].mean():.2f} mg/dL",
        )

    else:

        st.metric(
            "Average",
            "0",
        )

with metric3:

    if len(history_df):

        st.metric(
            "Maximum",
            f"{history_df['glucose'].max():.2f} mg/dL",
        )

    else:

        st.metric(
            "Maximum",
            "0",
        )

st.divider()
# =========================================================
# SEARCH & FILTERS
# =========================================================

st.subheader("🔍 Search & Filters")

search_col, risk_col, date_col = st.columns([2, 1, 1])

with search_col:

    search = st.text_input(
        "Search Prediction ID",
        placeholder="Enter Prediction ID...",
    )

with risk_col:

    risk_filter = st.selectbox(
        "Risk Level",
        [
            "All",
            "Low",
            "Moderate",
            "High",
        ],
    )

with date_col:

    sort_order = st.selectbox(
        "Sort",
        [
            "Newest",
            "Oldest",
        ],
    )

# =========================================================
# FILTER DATAFRAME
# =========================================================

filtered_df = history_df.copy()

# ---------------- Search ----------------

if search.strip():

    filtered_df = filtered_df[
        filtered_df["_id"]
        .astype(str)
        .str.contains(
            search,
            case=False,
            na=False,
        )
    ]

# ---------------- Risk ----------------

if risk_filter != "All":

    if risk_filter == "Low":

        filtered_df = filtered_df[
            filtered_df["glucose"] < 100
        ]

    elif risk_filter == "Moderate":

        filtered_df = filtered_df[
            (filtered_df["glucose"] >= 100)
            &
            (filtered_df["glucose"] < 140)
        ]

    elif risk_filter == "High":

        filtered_df = filtered_df[
            filtered_df["glucose"] >= 140
        ]

# ---------------- Sort ----------------

if sort_order == "Newest":

    filtered_df = filtered_df.sort_values(
        "created_at",
        ascending=False,
    )

else:

    filtered_df = filtered_df.sort_values(
        "created_at",
        ascending=True,
    )

# =========================================================
# RECORD COUNT
# =========================================================

st.success(
    f"Showing {len(filtered_df)} prediction(s)"
)

st.divider()

# =========================================================
# PAGINATION
# =========================================================

ROWS_PER_PAGE = 10

total_rows = len(filtered_df)

total_pages = max(
    1,
    (total_rows + ROWS_PER_PAGE - 1)
    // ROWS_PER_PAGE,
)

page = st.number_input(
    "Page",
    min_value=1,
    max_value=total_pages,
    value=1,
)

start = (page - 1) * ROWS_PER_PAGE

end = start + ROWS_PER_PAGE

page_df = filtered_df.iloc[start:end]

st.caption(
    f"Showing records {start+1} - {min(end,total_rows)} of {total_rows}"
)

st.divider()

# =========================================================
# DISPLAY TABLE
# =========================================================

st.subheader("📋 Prediction History")

display_df = page_df.copy()

if not display_df.empty:

    display_df.rename(
        columns={
            "_id": "Prediction ID",
            "created_at": "Prediction Time",
            "glucose": "Blood Glucose (mg/dL)",
        },
        inplace=True,
    )

    if "prediction" in display_df.columns:
        display_df.drop(
            columns=["prediction"],
            inplace=True,
        )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True,
    )

else:

    st.info("No prediction records found.")

st.divider()
# =========================================================
# EXPORT SECTION
# =========================================================

st.subheader("📤 Export History")

export1, export2 = st.columns(2)

with export1:

    if not filtered_df.empty:

        csv = filtered_df.to_csv(index=False)

        st.download_button(
            label="📄 Download CSV",
            data=csv,
            file_name="prediction_history.csv",
            mime="text/csv",
            use_container_width=True,
        )

with export2:

    report = f"""
=========================================
GlucoSense AI Prediction History Report
=========================================

Total Records : {len(filtered_df)}

Average Glucose : {filtered_df['glucose'].mean():.2f}

Highest Glucose : {filtered_df['glucose'].max():.2f}

Lowest Glucose : {filtered_df['glucose'].min():.2f}

Generated Automatically
"""

    st.download_button(
        label="📑 Download Summary",
        data=report,
        file_name="history_summary.txt",
        mime="text/plain",
        use_container_width=True,
    )

st.divider()

# =========================================================
# HISTORY STATISTICS
# =========================================================

st.subheader("📊 Statistics")

stat1, stat2, stat3, stat4 = st.columns(4)

with stat1:

    st.metric(
        "Records",
        len(filtered_df),
    )

with stat2:

    if len(filtered_df):

        st.metric(
            "Average",
            f"{filtered_df['glucose'].mean():.2f}",
        )

    else:

        st.metric(
            "Average",
            "0",
        )

with stat3:

    if len(filtered_df):

        st.metric(
            "Maximum",
            f"{filtered_df['glucose'].max():.2f}",
        )

    else:

        st.metric(
            "Maximum",
            "0",
        )

with stat4:

    if len(filtered_df):

        st.metric(
            "Minimum",
            f"{filtered_df['glucose'].min():.2f}",
        )

    else:

        st.metric(
            "Minimum",
            "0",
        )

st.divider()

# =========================================================
# AI HISTORY INSIGHTS
# =========================================================

st.subheader("🤖 AI Insights")

if len(filtered_df):

    avg = filtered_df["glucose"].mean()

    highest = filtered_df["glucose"].max()

    lowest = filtered_df["glucose"].min()

    if avg < 100:

        risk = "Low"

        color = "#10b981"

        message = (
            "Overall prediction history indicates "
            "a healthy glucose profile."
        )

    elif avg < 140:

        risk = "Moderate"

        color = "#f59e0b"

        message = (
            "The dataset contains moderately elevated "
            "glucose predictions."
        )

    else:

        risk = "High"

        color = "#ef4444"

        message = (
            "The prediction history contains a high "
            "number of elevated glucose values."
        )

    st.markdown(
        f"""
<div style="
padding:25px;
border-left:8px solid {color};
background:{color}15;
border-radius:18px;
">

<h3>⚕ Overall Risk : {risk}</h3>

<p>{message}</p>

<p>

Average Glucose :
<b>{avg:.2f} mg/dL</b>

</p>

<p>

Highest Prediction :
<b>{highest:.2f} mg/dL</b>

</p>

<p>

Lowest Prediction :
<b>{lowest:.2f} mg/dL</b>

</p>

</div>
""",
        unsafe_allow_html=True,
    )

else:

    st.info("No records available for analysis.")

st.divider()

# =========================================================
# CLINICAL NOTES
# =========================================================

with st.expander("🩺 Clinical Notes"):

    st.markdown(
        """
### Clinical Interpretation

- Historical predictions help identify long-term trends.

- Elevated glucose values should always be confirmed with laboratory testing.

- Use prediction history alongside SHAP Explainability for better understanding.

- Export reports for documentation and research purposes.

- Continue collecting prediction data to improve future model performance.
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

Prediction History Module

<br><br>

FastAPI • MongoDB Atlas • Streamlit

<br>

Machine Learning • SHAP • Plotly

<br><br>

Healthcare AI Platform

</div>
""",
    unsafe_allow_html=True,
)
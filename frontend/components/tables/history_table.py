"""
Prediction History Table Component.

RESPONSE SHAPE HANDLING:
No confirmed contract exists yet for GET /api/v1/history. Rather than
assume a specific shape (and risk being wrong again), `_extract_records()`
below defensively unwraps several plausible shapes:

  - a bare list:                [ {...}, {...} ]
  - {"success": true, "data": [ {...}, ... ]}
  - {"success": true, "data": {"history": [ {...}, ... ]}}
  - {"success": true, "data": {"records": [ {...}, ... ]}}
  - {"history": [ {...}, ... ]}

Whatever the actual record fields turn out to be, this component
builds its table, search, date filter, and export purely from
whatever columns are present in the returned records — nothing is
hardcoded to specific field names except best-effort detection of a
timestamp-like column for the date filter.

If your real /history contract differs from all of the above (e.g.
uses server-side pagination query params), update ONLY
`_extract_records()` in this file.
"""

from __future__ import annotations

from typing import Any, List, Optional

import pandas as pd
import streamlit as st

from components.tables.export_utils import to_csv_bytes, to_pdf_bytes, build_filename

# Column names we'll try, in order, when looking for a timestamp-like
# field to power the date filter. First match wins.
_CANDIDATE_DATE_COLUMNS = [
    "timestamp",
    "created_at",
    "prediction_time",
    "date",
    "datetime",
    "time",
]


def _extract_records(response: Any) -> List[dict]:
    """Defensively pull a list of record dicts out of the /history response."""

    if isinstance(response, list):
        return response

    if not isinstance(response, dict):
        return []

    data = response.get("data", response)

    if isinstance(data, list):
        return data

    if isinstance(data, dict):
        for key in ("history", "records", "predictions", "items"):
            if isinstance(data.get(key), list):
                return data[key]

    return []


def _detect_date_column(df: pd.DataFrame) -> Optional[str]:
    for col in _CANDIDATE_DATE_COLUMNS:
        if col in df.columns:
            return col
    return None


def render_history_table(response: Any) -> None:
    """Render the searchable, filterable, paginated, exportable history table."""

    records = _extract_records(response)

    if not records:
        st.markdown(
            """
            <div style="border:1px dashed #cbd5e1;border-radius:16px;
                        padding:2.5rem 1.5rem;text-align:center;color:#94a3b8;">
                <div style="font-size:2rem;">📋</div>
                <div style="margin-top:0.5rem;font-weight:600;">No prediction history yet</div>
                <div style="font-size:0.85rem;">Predictions you make on the Predict page will appear here.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    df = pd.DataFrame(records)
    date_col = _detect_date_column(df)

    if date_col:
        df[date_col] = pd.to_datetime(df[date_col], errors="coerce")

    # ---------------------------------------------------------------
    # Filters
    # ---------------------------------------------------------------
    filter_cols = st.columns([2, 1, 1]) if date_col else st.columns([2])

    with filter_cols[0]:
        search_term = st.text_input("🔎 Search history", placeholder="Search across all fields...")

    filtered_df = df.copy()

    if date_col:
        min_date = df[date_col].min()
        max_date = df[date_col].max()
        with filter_cols[1]:
            start_date = st.date_input(
                "From",
                value=min_date.date() if pd.notna(min_date) else None,
            )
        with filter_cols[2]:
            end_date = st.date_input(
                "To",
                value=max_date.date() if pd.notna(max_date) else None,
            )
        if start_date:
            filtered_df = filtered_df[filtered_df[date_col].dt.date >= start_date]
        if end_date:
            filtered_df = filtered_df[filtered_df[date_col].dt.date <= end_date]

    if search_term:
        mask = filtered_df.apply(
            lambda row: row.astype(str).str.contains(search_term, case=False, na=False).any(),
            axis=1,
        )
        filtered_df = filtered_df[mask]

    st.caption(f"Showing {len(filtered_df)} of {len(df)} predictions")

    # ---------------------------------------------------------------
    # Pagination
    # ---------------------------------------------------------------
    page_size_col, page_num_col = st.columns([1, 3])
    with page_size_col:
        page_size = st.selectbox("Rows per page", options=[10, 25, 50, 100], index=1)

    total_rows = len(filtered_df)
    total_pages = max(1, -(-total_rows // page_size))  # ceil division

    with page_num_col:
        page_number = st.number_input(
            "Page", min_value=1, max_value=total_pages, value=1, step=1
        )

    start_idx = (page_number - 1) * page_size
    end_idx = start_idx + page_size
    page_df = filtered_df.iloc[start_idx:end_idx]

    st.dataframe(page_df, width='stretch', hide_index=True)

    # ---------------------------------------------------------------
    # Export (exports the full FILTERED set, not just the current page)
    # ---------------------------------------------------------------
    export_col1, export_col2, _ = st.columns([1, 1, 3])

    with export_col1:
        st.download_button(
            "⬇️ Export CSV",
            data=to_csv_bytes(filtered_df),
            file_name=build_filename("prediction_history", "csv"),
            mime="text/csv",
            width='stretch',
        )

    with export_col2:
        pdf_bytes = to_pdf_bytes(filtered_df, title="GlucoSense AI — Prediction History")
        if pdf_bytes is not None:
            st.download_button(
                "⬇️ Export PDF",
                data=pdf_bytes,
                file_name=build_filename("prediction_history", "pdf"),
                mime="application/pdf",
                width='stretch',
            )
        else:
            st.button(
                "⬇️ Export PDF",
                disabled=True,
                width='stretch',
                help="Install fpdf2 to enable PDF export: pip install fpdf2",
            )
"""
=========================================================
Professional Sidebar
GlucoSense AI
=========================================================
"""

from __future__ import annotations

import streamlit as st
from services.api import check_health


def sidebar() -> str:
    """Professional Sidebar Navigation"""

    with st.sidebar:

        # -------------------------------------------------
        # Logo
        # -------------------------------------------------

        st.markdown(
            """
            <div style="text-align:center;padding:15px 0;">
                <h1 style="margin-bottom:0;">🩸</h1>
                <h2 style="color:#2563eb;margin-bottom:5px;">
                    GlucoSense AI
                </h2>
                <p style="color:gray;font-size:14px;">
                    Enterprise Healthcare Platform
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.divider()

        # -------------------------------------------------
        # Backend Status
        # -------------------------------------------------

        st.markdown("### ⚙️ System Status")

        try:
            if check_health():
                st.success("Backend Online")
            else:
                st.error("Backend Offline")
        except Exception:
            st.warning("Unable to check backend")

        st.divider()

        # -------------------------------------------------
        # Navigation
        # -------------------------------------------------

        st.markdown("### 🧭 Navigation")

        page = st.radio(
            "",
            [
                "🏠 Dashboard",
                "🩺 Predict",
                "📜 History",
                "📊 Analytics",
                "ℹ️ About",
            ],
            label_visibility="collapsed",
        )

        st.divider()

        # -------------------------------------------------
        # Platform Info
        # -------------------------------------------------

        st.markdown("### 🚀 Platform")

        st.markdown("""
**Version**
- v2.0

**Framework**
- FastAPI

**Database**
- MongoDB Atlas

**Explainability**
- SHAP AI

**Frontend**
- Streamlit
""")

        st.divider()

        # -------------------------------------------------
        # Developer
        # -------------------------------------------------

        st.markdown("### 👨‍💻 Developer")

        st.markdown("""
**Ariyan Bhakat**

B.Tech (ECE)

RCC Institute of Information Technology

Machine Learning • AI • Data Science
""")

        st.divider()

        st.caption("© 2026 GlucoSense AI")

    # Remove emoji before returning page name

    return page.split(" ", 1)[1]
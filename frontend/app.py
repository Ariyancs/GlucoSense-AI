"""
=========================================================
GlucoSense AI
Main Application
=========================================================
"""

from __future__ import annotations

import streamlit as st

# =========================================================
# Components
# =========================================================

from components.sidebar import sidebar
from styles.style import load_css

# =========================================================
# Pages
# =========================================================

from pages.dashboard import dashboard
from pages.predict import predict
from pages.analytics import analytics
from pages.history import history
from pages.about import about

# =========================================================
# Page Configuration
# =========================================================

st.set_page_config(
    page_title="🩸 GlucoSense AI",
    page_icon="🩸",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# Session State
# =========================================================

if "current_page" not in st.session_state:
    st.session_state.current_page = "Dashboard"

# =========================================================
# Load Theme
# =========================================================

load_css()

# =========================================================
# Sidebar Navigation
# =========================================================

selected_page = sidebar()

st.session_state.current_page = selected_page

# =========================================================
# Page Routing
# =========================================================

PAGES = {
    "Dashboard": dashboard,
    "Predict": predict,
    "Analytics": analytics,
    "History": history,
    "About": about,
}

page_function = PAGES.get(
    st.session_state.current_page,
    dashboard,
)

page_function()
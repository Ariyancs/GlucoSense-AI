from styles.style import load_css
import io
import math
from datetime import datetime

import pandas as pd
import requests
import streamlit as st
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="GlucoSense AI | Blood Glucose Prediction System",
    page_icon="🩸",
    layout="wide",
    initial_sidebar_state="expanded"
)
load_css()

API_URL = "http://127.0.0.1:8000"

# =========================================================
# REFERENCE POPULATION STATS (Pima Indians Diabetes dataset,
# approximate published mean/std — used only for the
# "where do you stand" percentile comparison, purely
# informational, does not touch the model/backend)
# =========================================================
REFERENCE_STATS = {
    "Pregnancies":              {"mean": 3.85,   "std": 3.37,  "label": "Pregnancies"},
    "BloodPressure":            {"mean": 69.10,  "std": 19.36, "label": "Blood Pressure (mm Hg)"},
    "SkinThickness":            {"mean": 20.54,  "std": 15.95, "label": "Skin Thickness (mm)"},
    "Insulin":                  {"mean": 79.80,  "std": 115.2, "label": "Insulin (mu U/ml)"},
    "BMI":                      {"mean": 31.99,  "std": 7.88,  "label": "BMI (kg/m²)"},
    "DiabetesPedigreeFunction": {"mean": 0.4725, "std": 0.331, "label": "Diabetes Pedigree Function"},
    "Age":                      {"mean": 33.24,  "std": 11.76, "label": "Age (years)"},
}


def percentile_vs_reference(value, mean, std):
    """Normal-approximation percentile using math.erf (no scipy dependency)."""
    if std <= 0:
        return 50.0
    z = (value - mean) / (std * math.sqrt(2))
    return round(0.5 * (1 + math.erf(z)) * 100, 1)


# =========================================================
# API HEALTH CHECK
# =========================================================
def check_api_status():
    try:
        r = requests.get(f"{API_URL}/", timeout=2)
        if r.status_code == 200:
            return True
    except Exception:
        try:
            r = requests.get(f"{API_URL}/docs", timeout=2)
            return r.status_code == 200
        except Exception:
            return False
    return False


if "api_online" not in st.session_state:
    st.session_state.api_online = check_api_status()

if "history" not in st.session_state:
    st.session_state.history = []  # list of dicts: session-only prediction log


def classify_risk(glucose):
    if glucose < 90:
        return "Low", "#eab308", "🟡", (
            "Blood glucose is below the normal range. Consider consuming a "
            "carbohydrate-rich meal and monitor for symptoms of hypoglycemia."
        )
    elif glucose <= 140:
        return "Normal", "#22c55e", "🟢", (
            "Blood glucose is within the healthy range. Maintain a balanced diet, "
            "regular exercise, and routine health checkups."
        )
    elif glucose <= 200:
        return "Prediabetic", "#f97316", "🟠", (
            "Blood glucose is elevated. It is advisable to consult a physician and "
            "consider dietary and lifestyle modifications."
        )
    else:
        return "High Risk", "#ef4444", "🔴", (
            "Blood glucose is significantly elevated. Immediate medical "
            "consultation is strongly recommended."
        )


# =========================================================
# PDF REPORT GENERATION (reportlab, in-memory)
# =========================================================
def generate_pdf_report(record: dict) -> bytes:
    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf, pagesize=A4,
        topMargin=22 * mm, bottomMargin=18 * mm,
        leftMargin=20 * mm, rightMargin=20 * mm
    )
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleBlue", parent=styles["Title"], textColor=colors.HexColor("#0b3d5c"),
        fontSize=20, spaceAfter=2
    )
    subtitle_style = ParagraphStyle(
        "Subtitle", parent=styles["Normal"], textColor=colors.HexColor("#6b7f8c"),
        fontSize=10, spaceAfter=14
    )
    section_style = ParagraphStyle(
        "Section", parent=styles["Heading2"], textColor=colors.HexColor("#0b3d5c"),
        fontSize=13, spaceBefore=14, spaceAfter=8
    )
    body_style = ParagraphStyle(
        "Body", parent=styles["Normal"], fontSize=10.5, leading=15,
        textColor=colors.HexColor("#2c3e4a")
    )
    disclaimer_style = ParagraphStyle(
        "Disclaimer", parent=styles["Normal"], fontSize=8, leading=11,
        textColor=colors.HexColor("#8a99a3")
    )

    story = []
    story.append(Paragraph("GlucoSense AI", title_style))
    story.append(Paragraph("Blood Glucose Prediction Report", subtitle_style))
    story.append(HRFlowable(width="100%", color=colors.HexColor("#14b8a6"), thickness=1.2))
    story.append(Spacer(1, 10))

    story.append(Paragraph(
        f"<b>Generated:</b> {record['timestamp']}", body_style
    ))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Patient Parameters", section_style))
    patient_rows = [["Parameter", "Value"]]
    field_labels = {
        "Pregnancies": "Pregnancies",
        "BloodPressure": "Blood Pressure (mm Hg)",
        "SkinThickness": "Skin Thickness (mm)",
        "Insulin": "Insulin (mu U/ml)",
        "BMI": "BMI (kg/m2)",
        "DiabetesPedigreeFunction": "Diabetes Pedigree Function",
        "Age": "Age (years)",
        "Outcome": "Previous Diabetes Diagnosis",
    }
    for key, label in field_labels.items():
        val = record["inputs"][key]
        if key == "Outcome":
            val = "Yes" if val == 1 else "No"
        patient_rows.append([label, str(val)])

    patient_table = Table(patient_rows, colWidths=[85 * mm, 70 * mm])
    patient_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0e4d73")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTSIZE", (0, 0), (-1, -1), 9.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#dde8ed")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f9fb")]),
    ]))
    story.append(patient_table)
    story.append(Spacer(1, 16))

    story.append(Paragraph("Prediction Result", section_style))
    result_rows = [
        ["Estimated Glucose", f"{record['glucose']:.2f} mg/dL"],
        ["Risk Level", record["risk_label"]],
        ["Reference Range", "70 - 140 mg/dL"],
    ]
    result_table = Table(result_rows, colWidths=[85 * mm, 70 * mm])
    result_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f4f9fb")),
        ("FONTSIZE", (0, 0), (-1, -1), 10.5),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#dde8ed")),
    ]))
    story.append(result_table)
    story.append(Spacer(1, 16))

    story.append(Paragraph("Health Recommendation", section_style))
    story.append(Paragraph(record["recommendation"], body_style))
    story.append(Spacer(1, 20))

    story.append(HRFlowable(width="100%", color=colors.HexColor("#dde8ed"), thickness=0.8))
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "This report is generated by an AI-based estimation model for educational and "
        "decision-support purposes only. It is not a medical diagnosis. Please consult a "
        "licensed physician for clinical interpretation and treatment decisions.",
        disclaimer_style
    ))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "GlucoSense AI - Machine Learning Based Blood Glucose Prediction System - (c) 2026",
        disclaimer_style
    ))

    doc.build(story)
    buf.seek(0)
    return buf.getvalue()


# =========================================================
# GLOBAL CSS — HOSPITAL / HEALTHCARE THEME
# =========================================================
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(180deg, #f4f9fb 0%, #eef4f7 100%);
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0b3d5c 0%, #0e4d73 100%);
    border-right: none;
}

section[data-testid="stSidebar"] * {
    color: #eaf4fa !important;
}

section[data-testid="stSidebar"] .stRadio > label {
    font-weight: 600;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: rgba(255,255,255,0.06);
    padding: 10px 14px;
    border-radius: 10px;
    margin-bottom: 8px;
    transition: all 0.2s ease-in-out;
    border: 1px solid rgba(255,255,255,0.08);
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(255,255,255,0.15);
    cursor: pointer;
}

.sidebar-brand {
    text-align: center;
    padding: 10px 0 20px 0;
    border-bottom: 1px solid rgba(255,255,255,0.15);
    margin-bottom: 20px;
}

.sidebar-brand h1 {
    font-size: 26px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 2px;
}

.sidebar-brand p {
    font-size: 12px;
    color: #b7d6e8;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.sidebar-status {
    display: flex;
    align-items: center;
    gap: 8px;
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 10px;
    padding: 10px 12px;
    margin-bottom: 18px;
    font-size: 13px;
    font-weight: 600;
}

.sidebar-footer {
    position: fixed;
    bottom: 15px;
    font-size: 11px;
    color: #9cc3d8;
    padding: 0 10px;
}

.hero-banner {
    background: linear-gradient(135deg, #0e4d73 0%, #14b8a6 100%);
    padding: 32px 40px;
    border-radius: 18px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 10px 30px rgba(14, 77, 115, 0.25);
    position: relative;
    overflow: hidden;
}

.hero-banner::after {
    content: "";
    position: absolute;
    top: -60px;
    right: -60px;
    width: 220px;
    height: 220px;
    background: rgba(255,255,255,0.08);
    border-radius: 50%;
}

.hero-banner h1 {
    font-size: 32px;
    font-weight: 800;
    margin-bottom: 6px;
}

.hero-banner p {
    font-size: 15px;
    opacity: 0.92;
    font-weight: 400;
}

.badge {
    display: inline-block;
    background: rgba(255,255,255,0.18);
    padding: 5px 14px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    margin-top: 12px;
    margin-right: 8px;
    letter-spacing: 0.5px;
}

.section-title {
    font-size: 20px;
    font-weight: 700;
    color: #0b3d5c;
    margin: 28px 0 14px 0;
    border-left: 4px solid #14b8a6;
    padding-left: 12px;
}

.info-card {
    background: #ffffff;
    padding: 22px 24px;
    border-radius: 16px;
    box-shadow: 0 4px 18px rgba(11, 61, 92, 0.07);
    border: 1px solid #eaf1f5;
    height: 100%;
    transition: transform 0.2s ease;
}

.info-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 24px rgba(11, 61, 92, 0.12);
}

.info-card .icon-badge {
    font-size: 26px;
    background: #e6f7f4;
    width: 50px;
    height: 50px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 12px;
    margin-bottom: 12px;
}

.info-card h3 {
    font-size: 13px;
    color: #6b7f8c;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 6px;
}

.info-card .value {
    font-size: 24px;
    font-weight: 800;
    color: #0b3d5c;
}

.status-dot {
    display: inline-block;
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: #22c55e;
    margin-right: 6px;
    box-shadow: 0 0 0 4px rgba(34,197,94,0.15);
}

.status-dot.offline {
    background: #ef4444;
    box-shadow: 0 0 0 4px rgba(239,68,68,0.15);
}

.feature-card {
    background: #ffffff;
    border-radius: 16px;
    padding: 26px 28px;
    box-shadow: 0 4px 18px rgba(11, 61, 92, 0.07);
    border: 1px solid #eaf1f5;
}

.feature-item {
    display: flex;
    align-items: center;
    padding: 10px 0;
    font-size: 14.5px;
    color: #2c3e4a;
    font-weight: 500;
    border-bottom: 1px solid #f1f5f7;
}

.feature-item:last-child {
    border-bottom: none;
}

.feature-item .tick {
    color: #14b8a6;
    font-weight: 800;
    margin-right: 12px;
    font-size: 16px;
}

.percentile-row {
    margin-bottom: 14px;
}

.percentile-label {
    display: flex;
    justify-content: space-between;
    font-size: 13px;
    font-weight: 600;
    color: #2c3e4a;
    margin-bottom: 4px;
}

.percentile-track {
    width: 100%;
    height: 10px;
    background: #eaf1f5;
    border-radius: 6px;
    overflow: hidden;
}

.percentile-fill {
    height: 100%;
    background: linear-gradient(90deg, #0e4d73, #14b8a6);
    border-radius: 6px;
}

div.stButton > button, div.stDownloadButton > button {
    background: linear-gradient(135deg, #0e4d73 0%, #14b8a6 100%);
    color: #ffffff;
    font-weight: 700;
    border: none;
    border-radius: 12px;
    padding: 12px 20px;
    transition: all 0.2s ease;
    box-shadow: 0 6px 16px rgba(14, 77, 115, 0.25);
}

div.stButton > button:hover, div.stDownloadButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 22px rgba(14, 77, 115, 0.32);
    color: #ffffff;
}

.app-footer {
    text-align: center;
    padding: 26px 10px 10px 10px;
    color: #7d919c;
    font-size: 12.5px;
    border-top: 1px solid #dde8ed;
    margin-top: 40px;
}

.app-footer b {
    color: #0b3d5c;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# SIDEBAR
# =========================================================
with st.sidebar:

    st.markdown("""
    <div class="sidebar-brand">
        <h1>🩸 GlucoSense AI</h1>
        <p>Blood Glucose Prediction</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🔄  Refresh API Status", use_container_width=True):
        st.session_state.api_online = check_api_status()

    status_class = "" if st.session_state.api_online else "offline"
    status_text = "Backend Online" if st.session_state.api_online else "Backend Offline"

    st.markdown(f"""
    <div class="sidebar-status">
        <span class="status-dot {status_class}"></span> {status_text}
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigation",
        [
            "🏠  Dashboard",
            "🩺  Predict",
            "📈  History",
            "📊  Analytics",
            "📄  About"
        ],
        label_visibility="collapsed"
    )

    st.markdown("""
    <div class="sidebar-footer">
        © 2026 GlucoSense AI<br>
        Final Year Project · RCCIIT
    </div>
    """, unsafe_allow_html=True)


def render_footer():
    st.markdown("""
    <div class="app-footer">
        Built with <b>Python · Scikit-Learn · FastAPI · Streamlit</b><br>
        © 2026 GlucoSense AI — Machine Learning Based Blood Glucose Prediction System
    </div>
    """, unsafe_allow_html=True)


def render_percentile_bars(inputs: dict):
    """Small population-comparison widget shown after a prediction."""
    keys_to_show = ["BMI", "Age", "BloodPressure", "Insulin"]
    for key in keys_to_show:
        ref = REFERENCE_STATS[key]
        value = inputs[key]
        pct = percentile_vs_reference(value, ref["mean"], ref["std"])
        st.markdown(f"""
        <div class="percentile-row">
            <div class="percentile-label">
                <span>{ref['label']}</span>
                <span>{value} · {pct:.0f}th percentile vs. reference population</span>
            </div>
            <div class="percentile-track">
                <div class="percentile-fill" style="width:{max(2, min(100, pct))}%;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)


# =========================================================
# DASHBOARD PAGE
# =========================================================
if page == "🏠  Dashboard":

    status_badge = "⚡ Model Status: Active" if st.session_state.api_online else "⚠️ Backend Offline"

    st.markdown(f"""
    <div class="hero-banner">
        <h1>🩸 Machine Learning Based Blood Glucose Prediction System</h1>
        <p>AI-powered clinical decision support tool for early glucose risk estimation using patient health parameters.</p>
        <span class="badge">{status_badge}</span>
        <span class="badge">🕒 {datetime.now().strftime("%d %b %Y, %I:%M %p")}</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">System Overview</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown("""
        <div class="info-card">
            <div class="icon-badge">🧠</div>
            <h3>Algorithm</h3>
            <div class="value">Linear Regression</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <div class="icon-badge">📁</div>
            <h3>Dataset</h3>
            <div class="value">Pima Diabetes</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="info-card">
            <div class="icon-badge">🎯</div>
            <h3>R² Score</h3>
            <div class="value">0.349</div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        dot_class = "" if st.session_state.api_online else "offline"
        status_val = "Ready" if st.session_state.api_online else "Offline"
        st.markdown(f"""
        <div class="info-card">
            <div class="icon-badge">✅</div>
            <h3>Model Status</h3>
            <div class="value"><span class="status-dot {dot_class}"></span>{status_val}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Project Capabilities</div>', unsafe_allow_html=True)

    colA, colB = st.columns(2)

    with colA:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-item"><span class="tick">✓</span>Real-time Blood Glucose Prediction</div>
            <div class="feature-item"><span class="tick">✓</span>Trained Regression ML Model</div>
            <div class="feature-item"><span class="tick">✓</span>FastAPI High-Performance Backend</div>
            <div class="feature-item"><span class="tick">✓</span>Interactive Streamlit Dashboard</div>
            <div class="feature-item"><span class="tick">✓</span>Batch Prediction via CSV Upload</div>
        </div>
        """, unsafe_allow_html=True)

    with colB:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-item"><span class="tick">✓</span>Automated Risk Level Classification</div>
            <div class="feature-item"><span class="tick">✓</span>Data-driven Health Recommendations</div>
            <div class="feature-item"><span class="tick">✓</span>Downloadable PDF Patient Reports</div>
            <div class="feature-item"><span class="tick">✓</span>Session Prediction History &amp; Trends</div>
            <div class="feature-item"><span class="tick">✓</span>Population Percentile Comparison</div>
        </div>
        """, unsafe_allow_html=True)

    if not st.session_state.api_online:
        st.error(f"🔌 Backend not reachable at {API_URL}. Start the FastAPI server, then click **Refresh API Status** in the sidebar.")
    else:
        st.info("👈 Use the sidebar to navigate to **Predict** for a live glucose estimation.")

    render_footer()

# =========================================================
# PREDICT PAGE
# =========================================================
elif page == "🩺  Predict":

    st.markdown("""
    <div class="hero-banner">
        <h1>🩺 Patient Glucose Prediction</h1>
        <p>Enter the patient's clinical parameters below to generate an AI-based blood glucose estimate.</p>
    </div>
    """, unsafe_allow_html=True)

    if not st.session_state.api_online:
        st.warning(f"⚠️ Backend appears offline at {API_URL}. You can still fill the form, but prediction will fail until the server is running.")

    st.markdown('<div class="section-title">Patient Information</div>', unsafe_allow_html=True)

    with st.container():
        st.markdown('<div class="feature-card">', unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            patient_name = st.text_input("Patient Name / ID (optional)", value="")
            pregnancies = st.number_input("Pregnancies", 0, 20, 2)
            bp = st.number_input("Blood Pressure (mm Hg)", 0, 200, 70)
            skin = st.number_input("Skin Thickness (mm)", 0, 100, 30)

        with col2:
            insulin = st.number_input("Insulin (mu U/ml)", 0, 900, 120)
            bmi = st.number_input("BMI (kg/m²)", 0.0, 70.0, 28.5)
            pedigree = st.number_input("Diabetes Pedigree Function", 0.0, 5.0, 0.45)
            age = st.number_input("Age (years)", 1, 120, 35)

        outcome = st.selectbox("Previous Diabetes Diagnosis", [0, 1],
                                format_func=lambda x: "Yes" if x == 1 else "No")

        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    predict_clicked = st.button("🔍  Predict Blood Glucose", use_container_width=True)

    if predict_clicked:

        payload = {
            "Pregnancies": pregnancies,
            "BloodPressure": bp,
            "SkinThickness": skin,
            "Insulin": insulin,
            "BMI": bmi,
            "DiabetesPedigreeFunction": pedigree,
            "Age": age,
            "Outcome": outcome
        }

        try:
            with st.spinner("🔬 Analyzing patient data..."):
                response = requests.post(f"{API_URL}/predict", json=payload, timeout=10)
                response.raise_for_status()
                result = response.json()
                glucose = result["Estimated_Glucose"]

            st.session_state.api_online = True
            st.success("✅ Prediction generated successfully.")

            risk_label, risk_color, risk_icon, recommendation = classify_risk(glucose)

            record = {
                "timestamp": datetime.now().strftime("%d %b %Y, %I:%M:%S %p"),
                "patient_name": patient_name if patient_name else "Unnamed Patient",
                "inputs": payload,
                "glucose": glucose,
                "risk_label": risk_label,
                "recommendation": recommendation,
            }
            st.session_state.history.append(record)
            st.session_state.last_record = record

            st.markdown('<div class="section-title">Prediction Results</div>', unsafe_allow_html=True)

            r1, r2, r3 = st.columns(3)

            with r1:
                st.markdown(f"""
                <div class="info-card">
                    <div class="icon-badge">🩸</div>
                    <h3>Estimated Glucose</h3>
                    <div class="value">{glucose:.2f} <span style="font-size:14px; font-weight:600; color:#6b7f8c;">mg/dL</span></div>
                </div>
                """, unsafe_allow_html=True)

            with r2:
                st.markdown(f"""
                <div class="info-card">
                    <div class="icon-badge">{risk_icon}</div>
                    <h3>Risk Level</h3>
                    <div class="value" style="color:{risk_color};">{risk_label}</div>
                </div>
                """, unsafe_allow_html=True)

            with r3:
                st.markdown(f"""
                <div class="info-card">
                    <div class="icon-badge">📋</div>
                    <h3>Reference Range</h3>
                    <div class="value" style="font-size:16px;">70 – 140 mg/dL</div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            st.markdown(f"""
            <div class="feature-card" style="border-left: 5px solid {risk_color};">
                <h3 style="color:#0b3d5c; font-size:16px; margin-bottom:8px;">🩺 Health Recommendation</h3>
                <p style="color:#2c3e4a; font-size:14.5px; line-height:1.6; margin:0;">{recommendation}</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown('<div class="section-title">How This Patient Compares</div>', unsafe_allow_html=True)
            st.markdown('<div class="feature-card">', unsafe_allow_html=True)
            st.caption("Percentile position relative to the reference training population (informational only).")
            render_percentile_bars(payload)
            st.markdown('</div>', unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            pdf_bytes = generate_pdf_report(record)
            st.download_button(
                label="📥  Download PDF Report",
                data=pdf_bytes,
                file_name=f"glucose_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        except requests.exceptions.RequestException:
            st.session_state.api_online = False
            st.error("🔌 Cannot connect to the FastAPI backend. Please ensure the server is running at " + API_URL)

    st.markdown('<div class="section-title">Batch Prediction (CSV Upload)</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-card">', unsafe_allow_html=True)
    st.caption(
        "Upload a CSV with columns: Pregnancies, BloodPressure, SkinThickness, Insulin, "
        "BMI, DiabetesPedigreeFunction, Age, Outcome — to predict glucose for many patients at once."
    )

    uploaded_csv = st.file_uploader("Upload patient CSV", type=["csv"], label_visibility="collapsed")

    if uploaded_csv is not None:
        required_cols = [
            "Pregnancies", "BloodPressure", "SkinThickness", "Insulin",
            "BMI", "DiabetesPedigreeFunction", "Age", "Outcome"
        ]
        try:
            df = pd.read_csv(uploaded_csv)
            missing = [c for c in required_cols if c not in df.columns]
            if missing:
                st.error(f"CSV is missing required column(s): {', '.join(missing)}")
            else:
                run_batch = st.button("🚀  Run Batch Prediction", use_container_width=True)
                if run_batch:
                    results = []
                    progress = st.progress(0, text="Starting batch prediction...")
                    errors = 0
                    for i, row in df.iterrows():
                        row_payload = {c: row[c] for c in required_cols}
                        try:
                            resp = requests.post(f"{API_URL}/predict", json=row_payload, timeout=10)
                            resp.raise_for_status()
                            g = resp.json()["Estimated_Glucose"]
                            risk_label, *_ = classify_risk(g)
                            results.append({**row_payload, "Estimated_Glucose": round(g, 2), "Risk_Level": risk_label})
                        except requests.exceptions.RequestException:
                            errors += 1
                            results.append({**row_payload, "Estimated_Glucose": None, "Risk_Level": "Error"})
                        progress.progress((i + 1) / len(df), text=f"Processing patient {i + 1} of {len(df)}...")

                    progress.empty()
                    results_df = pd.DataFrame(results)

                    if errors:
                        st.warning(f"⚠️ {errors} row(s) failed — backend may have been unreachable for those requests.")
                    else:
                        st.success(f"✅ Batch prediction complete for {len(df)} patients.")

                    st.dataframe(results_df, use_container_width=True)

                    csv_out = results_df.to_csv(index=False).encode("utf-8")
                    st.download_button(
                        "📥  Download Results CSV",
                        data=csv_out,
                        file_name=f"batch_predictions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                        mime="text/csv",
                        use_container_width=True
                    )
        except Exception as e:
            st.error(f"Could not read CSV: {e}")

    st.markdown('</div>', unsafe_allow_html=True)

    render_footer()

# =========================================================
# HISTORY / TRENDS PAGE
# =========================================================
elif page == "📈  History":

    st.markdown("""
    <div class="hero-banner">
        <h1>📈 Prediction History &amp; Trends</h1>
        <p>Session log of every prediction made in this browser session, with glucose trend over time.</p>
    </div>
    """, unsafe_allow_html=True)

    if not st.session_state.history:
        st.info("No predictions yet in this session. Go to **Predict** to generate your first result — it will appear here automatically.")
    else:
        hist_df = pd.DataFrame([{
            "Time": r["timestamp"],
            "Patient": r["patient_name"],
            "Glucose (mg/dL)": round(r["glucose"], 2),
            "Risk Level": r["risk_label"],
            "Age": r["inputs"]["Age"],
            "BMI": r["inputs"]["BMI"],
        } for r in st.session_state.history])

        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(f"""
            <div class="info-card">
                <div class="icon-badge">🧾</div>
                <h3>Total Predictions</h3>
                <div class="value">{len(hist_df)}</div>
            </div>
            """, unsafe_allow_html=True)
        with c2:
            st.markdown(f"""
            <div class="info-card">
                <div class="icon-badge">📊</div>
                <h3>Average Glucose</h3>
                <div class="value">{hist_df['Glucose (mg/dL)'].mean():.1f}</div>
            </div>
            """, unsafe_allow_html=True)
        with c3:
            high_risk_count = (hist_df["Risk Level"] == "High Risk").sum()
            st.markdown(f"""
            <div class="info-card">
                <div class="icon-badge">🔴</div>
                <h3>High Risk Cases</h3>
                <div class="value">{high_risk_count}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('<div class="section-title">Glucose Trend</div>', unsafe_allow_html=True)
        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
        st.caption("Estimated glucose across predictions made in this session, in chronological order.")
        trend_df = hist_df[["Glucose (mg/dL)"]].reset_index(drop=True)
        trend_df.index = trend_df.index + 1
        st.line_chart(trend_df, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="section-title">Prediction Log</div>', unsafe_allow_html=True)
        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
        st.dataframe(hist_df, use_container_width=True)

        csv_data = hist_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "📥  Download History CSV",
            data=csv_data,
            file_name=f"prediction_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            use_container_width=True
        )
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🗑️  Clear History", use_container_width=True):
            st.session_state.history = []
            st.rerun()

    render_footer()

# =========================================================
# ANALYTICS PAGE
# =========================================================
elif page == "📊  Analytics":

    st.markdown("""
    <div class="hero-banner">
        <h1>📊 Model Performance Analytics</h1>
        <p>Evaluation metrics and diagnostic visualizations for the trained regression model.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Evaluation Metrics</div>', unsafe_allow_html=True)

    m1, m2, m3 = st.columns(3)

    with m1:
        st.markdown("""
        <div class="info-card">
            <div class="icon-badge">📉</div>
            <h3>Mean Absolute Error</h3>
            <div class="value">20.70</div>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown("""
        <div class="info-card">
            <div class="icon-badge">📐</div>
            <h3>Root Mean Sq. Error</h3>
            <div class="value">25.59</div>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown("""
        <div class="info-card">
            <div class="icon-badge">🎯</div>
            <h3>R² Score</h3>
            <div class="value">0.349</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Feature Importance</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-card">', unsafe_allow_html=True)
    st.caption("Relative contribution of each clinical parameter to the model's prediction.")
    try:
        st.image("results/feature_importance.png", use_container_width=True)
    except Exception:
        st.warning("Image not found: results/feature_importance.png")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-title">Actual vs Predicted</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-card">', unsafe_allow_html=True)
    st.caption("Comparison between actual and model-predicted glucose values on the test set.")
    try:
        st.image("results/actual_vs_predicted.png", use_container_width=True)
    except Exception:
        st.warning("Image not found: results/actual_vs_predicted.png")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-title">Error Distribution</div>', unsafe_allow_html=True)
    st.markdown('<div class="feature-card">', unsafe_allow_html=True)
    st.caption("Distribution of prediction residuals across the test dataset.")
    try:
        st.image("results/error_distribution.png", use_container_width=True)
    except Exception:
        st.warning("Image not found: results/error_distribution.png")
    st.markdown('</div>', unsafe_allow_html=True)

    render_footer()

# =========================================================
# ABOUT PAGE
# =========================================================
else:

    st.markdown("""
    <div class="hero-banner">
        <h1>📄 About This Project</h1>
        <p>Machine Learning Based Blood Glucose Prediction System — Final Year Engineering Project.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Project Summary</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">
        <p style="color:#2c3e4a; font-size:14.5px; line-height:1.7; margin:0;">
        GlucoSense AI is a machine learning based clinical decision-support tool that estimates
        a patient's blood glucose level from routinely collected health parameters such as BMI,
        blood pressure, insulin level, age, and pregnancy history. The system is trained on the
        Pima Indians Diabetes dataset and served through a FastAPI backend, with this Streamlit
        application acting as the interactive frontend. It is built to demonstrate an end-to-end
        applied machine learning workflow — from data preprocessing and model training to
        deployment and a production-style user interface.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Technology Stack</div>', unsafe_allow_html=True)

    t1, t2 = st.columns(2)

    with t1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-item"><span class="tick">✓</span>Python</div>
            <div class="feature-item"><span class="tick">✓</span>Scikit-Learn</div>
            <div class="feature-item"><span class="tick">✓</span>Pandas &amp; NumPy</div>
            <div class="feature-item"><span class="tick">✓</span>Matplotlib</div>
        </div>
        """, unsafe_allow_html=True)

    with t2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-item"><span class="tick">✓</span>FastAPI</div>
            <div class="feature-item"><span class="tick">✓</span>Streamlit</div>
            <div class="feature-item"><span class="tick">✓</span>Uvicorn</div>
            <div class="feature-item"><span class="tick">✓</span>Pydantic</div>
            <div class="feature-item"><span class="tick">✓</span>ReportLab (PDF reports)</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Machine Learning Pipeline</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">
        <div class="feature-item"><span class="tick">1.</span>Data Preprocessing — cleaning, scaling &amp; handling missing values</div>
        <div class="feature-item"><span class="tick">2.</span>Model Training — comparison of multiple regression algorithms</div>
        <div class="feature-item"><span class="tick">3.</span>Model Evaluation — MAE, RMSE, R² Score</div>
        <div class="feature-item"><span class="tick">4.</span>Best Model Selection &amp; Serialization (.pkl)</div>
        <div class="feature-item"><span class="tick">5.</span>REST API Deployment via FastAPI</div>
        <div class="feature-item"><span class="tick">6.</span>Interactive Dashboard via Streamlit</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Project Credits</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">
        <div class="feature-item"><span class="tick">🎓</span>Final Year Project — Electronics &amp; Communication Engineering</div>
        <div class="feature-item"><span class="tick">🏫</span>RCC Institute of Information Technology (RCCIIT)</div>
    </div>
    """, unsafe_allow_html=True)

    render_footer()
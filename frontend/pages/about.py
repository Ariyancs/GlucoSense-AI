"""
=========================================================
GlucoSense AI
About
=========================================================
"""

from __future__ import annotations

import streamlit as st

from styles.style import load_css

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="About | GlucoSense AI",
    page_icon="ℹ️",
    layout="wide",
)

load_css()

# =========================================================
# HEADER
# =========================================================

st.markdown(
    """
<div class="page-title">

🩸 About GlucoSense AI

</div>

<div class="page-subtitle">

Enterprise Machine Learning Based Blood Glucose Prediction Platform

</div>
""",
    unsafe_allow_html=True,
)

st.divider()

# =========================================================
# HERO SECTION
# =========================================================

left, right = st.columns([2,1])

with left:

    st.markdown("""
### Project Overview

**GlucoSense AI** is an intelligent healthcare application that predicts
blood glucose levels using Machine Learning.

The platform combines:

- Machine Learning Prediction
- Explainable AI (SHAP)
- FastAPI Backend
- MongoDB Atlas
- Interactive Analytics
- Streamlit Dashboard

The objective is to assist healthcare professionals by providing
AI-assisted blood glucose prediction with transparent explanations.
""")

with right:

    st.info("""
### Project Information

**Version**

v2.0 Enterprise

**Status**

Production Ready

**Type**

Healthcare AI Platform

**Prediction**

Blood Glucose Level
""")

st.divider()

# =========================================================
# FEATURES
# =========================================================

st.header("✨ Features")

feature1, feature2 = st.columns(2)

with feature1:

    st.markdown("""
### Machine Learning

✔ Blood Glucose Prediction

✔ Hyperparameter Tuning

✔ Cross Validation

✔ Model Registry

✔ Automatic Best Model

✔ Explainable AI
""")

with feature2:

    st.markdown("""
### Application

✔ FastAPI REST API

✔ MongoDB Atlas

✔ Streamlit Dashboard

✔ Plotly Analytics

✔ Prediction History

✔ PDF & CSV Export
""")

st.divider()
# =========================================================
# ARCHITECTURE
# =========================================================

st.header("🏗 System Architecture")

st.code(
"""
User

↓

Streamlit Frontend

↓

FastAPI Backend

↓

Machine Learning Pipeline

↓

MongoDB Atlas

↓

SHAP Explainability

↓

Prediction Result
"""
)

st.divider()

# =========================================================
# TECHNOLOGY STACK
# =========================================================

st.header("🛠 Technology Stack")

col1,col2,col3 = st.columns(3)

with col1:

    st.success("""
### Frontend

• Streamlit

• Plotly

• Pandas

• CSS
""")

with col2:

    st.info("""
### Backend

• FastAPI

• Pydantic

• Uvicorn

• MongoDB
""")

with col3:

    st.warning("""
### AI / ML

• Scikit-Learn

• SHAP

• NumPy

• Joblib
""")

st.divider()
# =========================================================
# ML PIPELINE
# =========================================================

st.header("🧠 Machine Learning Pipeline")

st.markdown("""

1. Data Collection

↓

2. Data Cleaning

↓

3. Feature Engineering

↓

4. Model Training

↓

5. Hyperparameter Tuning

↓

6. Cross Validation

↓

7. Best Model Selection

↓

8. Prediction

↓

9. Explainability (SHAP)

""")

st.divider()

# =========================================================
# FUTURE SCOPE
# =========================================================

st.header("🚀 Future Scope")

future1,future2 = st.columns(2)

with future1:

    st.markdown("""

### Planned Features

- User Authentication

- Doctor Dashboard

- Hospital Integration

- Cloud Deployment

- Mobile Application

- Real-time Monitoring

""")

with future2:

    st.markdown("""

### AI Improvements

- Deep Learning Models

- Auto Retraining

- Better Explainability

- Time Series Prediction

- Personalized Recommendations

- Clinical Decision Support

""")

st.divider()
# =========================================================
# DEVELOPER
# =========================================================

st.header("👨‍💻 Developer")

left,right = st.columns([2,1])

with left:

    st.markdown("""
### Ariyan Bhakat

Final Year B.Tech Student

Electronics & Communication Engineering

RCC Institute of Information Technology

Interested in

- Machine Learning

- Data Science

- AI

- Full Stack Development

- Healthcare AI
""")

with right:

    st.info("""

GitHub

github.com/Ariyancs

LinkedIn

linkedin.com/in/ariyanbhakat06

Portfolio Project

GlucoSense AI
""")

st.divider()

# =========================================================
# ACKNOWLEDGEMENT
# =========================================================

with st.expander("Acknowledgement"):

    st.write("""
This project was developed as a Final Year Engineering Project
to demonstrate the practical application of Machine Learning,
Healthcare Analytics, Explainable AI and Full Stack Development.
""")

st.divider()

# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">

<hr>

<h2>🩸 GlucoSense AI</h2>

Enterprise Machine Learning Based Blood Glucose Prediction Platform

<br><br>

FastAPI • Streamlit • MongoDB Atlas

<br>

Machine Learning • SHAP • Plotly

<br><br>

© 2026 Ariyan Bhakat

</div>
""", unsafe_allow_html=True)
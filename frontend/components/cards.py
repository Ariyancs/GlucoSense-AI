"""
=========================================================
GlucoSense AI
Reusable Cards
=========================================================
"""

from __future__ import annotations

import streamlit as st


# =====================================================
# PAGE HEADER
# =====================================================

def page_header(
    title: str,
    subtitle: str,
    icon: str = "🩸",
):

    st.markdown(
        f"""
<div
style="
padding:25px;
border-radius:20px;
background:linear-gradient(135deg,#2563eb,#1d4ed8);
color:white;
margin-bottom:25px;
box-shadow:0 10px 25px rgba(37,99,235,.25);
">

<h1 style="margin:0;">
{icon} {title}
</h1>

<p style="margin-top:10px;font-size:17px;">

{subtitle}

</p>

</div>
""",
        unsafe_allow_html=True,
    )


# =====================================================
# KPI CARD
# =====================================================

def metric_card(
    title: str,
    value,
    subtitle: str = "",
    color="#2563eb",
):

    st.markdown(
        f"""
<div
style="
background:white;
padding:22px;
border-radius:20px;
box-shadow:0 10px 25px rgba(0,0,0,.08);
border-top:6px solid {color};
">

<h4
style="
color:#64748b;
margin-bottom:12px;
">

{title}

</h4>

<h1
style="
margin:0;
color:{color};
">

{value}

</h1>

<p
style="
margin-top:10px;
color:#94a3b8;
">

{subtitle}

</p>

</div>
""",
        unsafe_allow_html=True,
    )


# =====================================================
# STATUS CARD
# =====================================================

def status_card(
    title,
    value,
    status_color="#10b981",
):

    st.markdown(
        f"""
<div
style="
padding:20px;
background:{status_color}15;
border-left:7px solid {status_color};
border-radius:18px;
margin-bottom:15px;
">

<h4>{title}</h4>

<h2
style="
color:{status_color};
">

{value}

</h2>

</div>
""",
        unsafe_allow_html=True,
    )


# =====================================================
# INFORMATION CARD
# =====================================================

def info_card(
    title,
    body,
):

    st.markdown(
        f"""
<div
style="
padding:25px;
background:white;
border-radius:18px;
box-shadow:0 10px 25px rgba(0,0,0,.06);
">

<h3>{title}</h3>

<p
style="
font-size:15px;
line-height:1.8;
">

{body}

</p>

</div>
""",
        unsafe_allow_html=True,
    )
# =====================================================
# RISK BADGE
# =====================================================

def risk_badge(glucose):

    if glucose < 100:

        color = "#10b981"

        risk = "Low Risk"

    elif glucose < 140:

        color = "#f59e0b"

        risk = "Moderate Risk"

    else:

        color = "#ef4444"

        risk = "High Risk"

    st.markdown(
        f"""
<div
style="
padding:20px;
border-radius:18px;
background:{color}15;
border-left:8px solid {color};
">

<h3
style="
color:{color};
">

{risk}

</h3>

<h2>

{glucose:.2f} mg/dL

</h2>

</div>
""",
        unsafe_allow_html=True,
    )


# =====================================================
# PREDICTION CARD
# =====================================================

def prediction_card(
    glucose,
):

    st.markdown(
        f"""
<div
style="
background:linear-gradient(
135deg,
#2563eb,
#1d4ed8
);

padding:35px;

border-radius:22px;

color:white;

text-align:center;

box-shadow:
0 15px 35px rgba(37,99,235,.35);

">

<h3>

Estimated Blood Glucose

</h3>

<h1
style="
font-size:60px;
margin:0;
">

{glucose:.2f}

</h1>

<h4>

mg/dL

</h4>

</div>
""",
        unsafe_allow_html=True,
    )


# =====================================================
# SECTION TITLE
# =====================================================

def section_title(text):

    st.markdown(
        f"""

## {text}

"""
    )


# =====================================================
# EMPTY STATE
# =====================================================

def empty_state(message):

    st.info(message)


# =====================================================
# FOOTER
# =====================================================

def footer():

    st.markdown(
        """
<hr>

<center>

<b>🩸 GlucoSense AI</b>

<br>

Machine Learning Based Blood Glucose Prediction

<br><br>

FastAPI • Streamlit • MongoDB • SHAP

</center>
""",
        unsafe_allow_html=True,
    )
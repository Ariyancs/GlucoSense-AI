"""
=========================================================
GlucoSense AI
Professional Theme
=========================================================
"""

import streamlit as st


def load_css() -> None:
    """Load custom CSS theme."""

    st.markdown(
        """
<style>

/* -------------------------------
   GLOBAL
--------------------------------*/

html,
body,
[class*="css"]{

    font-family:
    "Inter",
    sans-serif;

}

.block-container{

    padding-top:2rem;
    padding-bottom:2rem;
    padding-left:2rem;
    padding-right:2rem;

}

/* -------------------------------
   HEADINGS
--------------------------------*/

.page-title{

    font-size:38px;

    font-weight:700;

    color:#1e3a8a;

    margin-bottom:0px;

}

.page-subtitle{

    font-size:16px;

    color:#64748b;

    margin-bottom:30px;

}

/* -------------------------------
   CARDS
--------------------------------*/

.glass-card{

    background:rgba(255,255,255,.92);

    border-radius:18px;

    padding:24px;

    border:1px solid #edf2f7;

    box-shadow:

    0 10px 35px rgba(0,0,0,.08);

    margin-bottom:18px;

}

.metric-card{

    background:

    linear-gradient(

    135deg,

    #2563eb,

    #1d4ed8

    );

    color:white;

    padding:25px;

    border-radius:18px;

    box-shadow:

    0 10px 30px rgba(37,99,235,.30);

}

/* -------------------------------
   BUTTON
--------------------------------*/

.stButton>button{

    width:100%;

    border-radius:12px;

    height:52px;

    border:none;

    font-size:16px;

    font-weight:600;

    background:#2563eb;

    color:white;

    transition:.3s;

}

.stButton>button:hover{

    background:#1d4ed8;

}

/* -------------------------------
   INPUTS
--------------------------------*/

div[data-baseweb="input"]{

    border-radius:12px;

}

.stSelectbox{

    border-radius:12px;

}

/* -------------------------------
   SIDEBAR
--------------------------------*/

section[data-testid="stSidebar"]{

    background:#0f172a;

}

section[data-testid="stSidebar"] *{

    color:white;

}

/* -------------------------------
   METRIC
--------------------------------*/

div[data-testid="metric-container"]{

    background:white;

    border-radius:16px;

    padding:18px;

    border:1px solid #edf2f7;

    box-shadow:

    0 8px 24px rgba(0,0,0,.05);

}

/* -------------------------------
   ALERTS
--------------------------------*/

.success-box{

background:#ecfdf5;

padding:18px;

border-radius:15px;

border-left:6px solid #10b981;

}

.warning-box{

background:#fff7ed;

padding:18px;

border-radius:15px;

border-left:6px solid #f59e0b;

}

.danger-box{

background:#fef2f2;

padding:18px;

border-radius:15px;

border-left:6px solid #ef4444;

}

/* -------------------------------
   TABLE
--------------------------------*/

thead tr{

background:#2563eb;

color:white;

}

tbody tr:hover{

background:#f8fafc;

}

/* -------------------------------
   BADGES
--------------------------------*/

.badge-green{

background:#dcfce7;

color:#15803d;

padding:6px 12px;

border-radius:50px;

font-weight:600;

display:inline-block;

}

.badge-orange{

background:#ffedd5;

color:#ea580c;

padding:6px 12px;

border-radius:50px;

font-weight:600;

display:inline-block;

}

.badge-red{

background:#fee2e2;

color:#dc2626;

padding:6px 12px;

border-radius:50px;

font-weight:600;

display:inline-block;

}

/* -------------------------------
   FOOTER
--------------------------------*/

.footer{

text-align:center;

font-size:14px;

color:#94a3b8;

margin-top:50px;

}

</style>
        """,
        unsafe_allow_html=True,
    )
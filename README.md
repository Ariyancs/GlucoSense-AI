# 🩸 GlucoSense AI
### Machine Learning Based Blood Glucose Prediction Platform

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit)
![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-green?logo=mongodb)
![Scikit-learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikitlearn)
![SHAP](https://img.shields.io/badge/Explainability-SHAP-purple)
![License](https://img.shields.io/badge/License-MIT-blue)

---

## 📌 Overview

**GlucoSense AI** is an end-to-end healthcare machine learning platform that predicts blood glucose levels using patient clinical data. The application combines machine learning, explainable AI (SHAP), FastAPI, Streamlit, and MongoDB Atlas to deliver accurate predictions along with transparent explanations.

The project was developed as a final-year engineering project and designed with production-quality architecture and modular code organization.

---

# ✨ Features

- 🩸 Blood Glucose Prediction using Machine Learning
- ⚡ FastAPI REST API
- 🎨 Professional Streamlit Dashboard
- 🧠 SHAP Explainable AI
- 📊 Interactive Plotly Analytics
- 📜 Prediction History
- ☁ MongoDB Atlas Integration
- 📄 Prediction Report Export
- 📈 Statistical Dashboard
- 🏥 Clinical Interpretation
- 🔍 Feature Contribution Analysis

---

# 🏗 System Architecture

```
                Streamlit Frontend
                        │
                        │ REST API
                        ▼
                 FastAPI Backend
                        │
        ┌───────────────┼───────────────┐
        │               │               │
        ▼               ▼               ▼
 Machine Learning    SHAP Engine    MongoDB Atlas
     Model         Explainability   Prediction Logs
```

---

# 📂 Project Structure

```
BloodGlucosePrediction/
│
├── backend/
│   ├── api/
│   ├── database/
│   ├── explainability/
│   ├── ml/
│   ├── schemas/
│   ├── services/
│   └── main.py
│
├── frontend/
│   ├── components/
│   ├── pages/
│   ├── services/
│   ├── styles/
│   └── app.py
│
├── training/
│
├── models/
│
├── data/
│
├── results/
│
├── reports/
│
├── requirements.txt
│
└── README.md
```

---

# 🚀 Technology Stack

## Backend

- FastAPI
- Uvicorn
- Pydantic
- Joblib

## Frontend

- Streamlit
- Plotly
- Pandas

## Machine Learning

- Scikit-learn
- SHAP
- NumPy

## Database

- MongoDB Atlas

---

# 🧠 Machine Learning Pipeline

- Data Preprocessing
- Feature Scaling
- Model Training
- Model Evaluation
- Prediction Pipeline
- Explainability using SHAP

---

# 📊 Explainable AI

The platform integrates SHAP (SHapley Additive exPlanations) to improve transparency.

### Available Explanations

- Waterfall Plot
- Feature Importance Plot
- Clinical Interpretation
- Feature Contribution Table
- Positive Contributors
- Negative Contributors

---

# 📈 Dashboard

The dashboard includes

- Executive KPIs
- Average Blood Glucose
- Prediction Trend
- Risk Distribution
- Recent Predictions
- Prediction Timeline
- Analytics

---

# 📷 Screenshots

## Dashboard

> Add screenshot here

```
screenshots/dashboard.png
```

---

## Prediction

> Add screenshot here

```
screenshots/predict.png
```

---

## Explainability

> Add screenshot here

```
screenshots/explainability.png
```

---

## Analytics

> Add screenshot here

```
screenshots/analytics.png
```

---

# ⚙ Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/GlucoSense-AI.git

cd GlucoSense-AI
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Run Backend

```bash
uvicorn backend.app.main:app --reload
```

Backend URL

```
http://127.0.0.1:8000
```

---

# ▶ Run Frontend

```bash
streamlit run frontend/app.py
```

Frontend URL

```
http://localhost:8501
```

---

# 📡 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/predict` | POST | Blood glucose prediction |
| `/explain` | POST | SHAP explainability |
| `/analytics` | GET | Dashboard analytics |
| `/history` | GET | Prediction history |
| `/health` | GET | Health check |

---

# 🎯 Future Improvements

- User Authentication
- Docker Deployment
- CI/CD Pipeline
- Cloud Deployment
- Model Monitoring
- Multi-model Support
- PDF Reports
- Dark Mode

---

# 👨‍💻 Developer

**Ariyan Bhakat**

B.Tech – Electronics & Communication Engineering

RCC Institute of Information Technology

### LinkedIn

https://www.linkedin.com/in/ariyanbhakat06

### GitHub

https://github.com/Ariyancs

---

# ⭐ If you found this project useful, please give it a star!
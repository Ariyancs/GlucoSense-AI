"""
=========================================================
GlucoSense AI
API Service Layer
=========================================================
Centralized API communication for the frontend.
"""

from __future__ import annotations

from typing import Any

import requests

# =========================================================
# Configuration
# =========================================================

BASE_URL = "http://127.0.0.1:8000/api/v1"

TIMEOUT = 60

# =========================================================
# Endpoints
# =========================================================

PREDICT_URL = f"{BASE_URL}/predict"
EXPLAIN_URL = f"{BASE_URL}/explain/"
ANALYTICS_URL = f"{BASE_URL}/analytics"
HISTORY_URL = f"{BASE_URL}/history"
HEALTH_URL = f"{BASE_URL}/health"

# =========================================================
# Internal Helper
# =========================================================


def _handle_response(response: requests.Response) -> dict[str, Any]:
    """
    Validate HTTP response and return JSON.
    """

    response.raise_for_status()

    return response.json()


# =========================================================
# Health Check
# =========================================================


def check_health() -> bool:
    """
    Returns True if backend is online.
    """

    try:

        response = requests.get(
            HEALTH_URL,
            timeout=5,
        )

        return response.status_code == 200

    except Exception:

        return False


# =========================================================
# Prediction
# =========================================================


def predict(patient: dict[str, Any]) -> dict[str, Any]:
    """
    POST /predict
    """

    response = requests.post(
        PREDICT_URL,
        json=patient,
        timeout=TIMEOUT,
    )

    return _handle_response(response)


# =========================================================
# Explainability
# =========================================================


def explain(patient: dict[str, Any]) -> dict[str, Any]:
    """
    POST /explain
    """

    response = requests.post(
        EXPLAIN_URL,
        json=patient,
        timeout=TIMEOUT,
    )

    return _handle_response(response)


# =========================================================
# Analytics
# =========================================================


def get_analytics() -> dict[str, Any]:
    """
    GET /analytics
    """

    response = requests.get(
        ANALYTICS_URL,
        timeout=TIMEOUT,
    )

    return _handle_response(response)


# =========================================================
# Prediction History
# =========================================================


def get_history() -> dict[str, Any]:
    """
    GET /history
    """

    response = requests.get(
        HISTORY_URL,
        timeout=TIMEOUT,
    )

    return _handle_response(response)


# =========================================================
# Export History (CSV)
# =========================================================


def export_history_csv() -> bytes:
    """
    Convert history response to CSV bytes.
    """

    import io

    import pandas as pd

    data = get_history()

    history = data.get("data", [])

    df = pd.DataFrame(history)

    csv_buffer = io.StringIO()

    df.to_csv(
        csv_buffer,
        index=False,
    )

    return csv_buffer.getvalue().encode()


# =========================================================
# Risk Level Helper
# =========================================================


def calculate_risk(glucose: float) -> tuple[str, str]:
    """
    Returns:
        (Risk Label, Color)
    """

    if glucose < 100:

        return (
            "Low Risk",
            "#10b981",
        )

    elif glucose < 140:

        return (
            "Moderate Risk",
            "#f59e0b",
        )

    return (
        "High Risk",
        "#ef4444",
    )


# =========================================================
# Prediction Time Helper
# =========================================================


def prediction_timestamp() -> str:
    """
    Returns formatted timestamp.
    """

    from datetime import datetime

    return datetime.now().strftime(
        "%d %b %Y %I:%M:%S %p"
    )
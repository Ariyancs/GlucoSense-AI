"""
Export Utilities.

Client-side export helpers for the History page. CSV export has no
external dependency. PDF export uses `fpdf2` (pure-Python, lightweight)
and degrades gracefully with an actionable message if it isn't
installed, rather than crashing the page.

Install with:  pip install fpdf2
"""

from __future__ import annotations

from typing import Optional

import pandas as pd


def to_csv_bytes(df: pd.DataFrame) -> bytes:
    """Serialize a DataFrame to CSV bytes for st.download_button."""
    return df.to_csv(index=False).encode("utf-8")


def to_pdf_bytes(df: pd.DataFrame, title: str = "Prediction History") -> Optional[bytes]:
    """Serialize a DataFrame to a simple tabular PDF.

    Returns None if the `fpdf2` package is not installed, so callers
    can show a friendly install hint instead of crashing.
    """

    try:
        from fpdf import FPDF  # fpdf2 package, imported as `fpdf`
    except ImportError:
        return None

    pdf = FPDF(orientation="L", unit="mm", format="A4")
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, title, ln=True)
    pdf.set_font("Helvetica", "", 8)

    columns = list(df.columns)
    page_width = pdf.w - 2 * pdf.l_margin
    col_width = page_width / max(len(columns), 1)
    row_height = 6

    pdf.set_font("Helvetica", "B", 8)
    for col in columns:
        pdf.cell(col_width, row_height, str(col)[:22], border=1)
    pdf.ln(row_height)

    pdf.set_font("Helvetica", "", 8)
    for _, row in df.iterrows():
        for col in columns:
            pdf.cell(col_width, row_height, str(row[col])[:22], border=1)
        pdf.ln(row_height)

    output = pdf.output(dest="S")
    if isinstance(output, str):
        return output.encode("latin-1")
    return bytes(output)


def build_filename(prefix: str, extension: str) -> str:
    from datetime import datetime

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{prefix}_{stamp}.{extension}"
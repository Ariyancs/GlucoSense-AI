import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import shap

from backend.app.core.config import EXPLAINABILITY_FOLDER


EXPLAINABILITY_FOLDER.mkdir(
    parents=True,
    exist_ok=True
)


def generate_waterfall_plot(shap_values):

    plt.figure(figsize=(8, 6))

    shap.plots.waterfall(
        shap_values[0],
        show=False
    )

    output_path = (
        EXPLAINABILITY_FOLDER /
        "waterfall.png"
    )

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    return str(output_path)


def generate_bar_plot(shap_values):

    plt.figure(figsize=(8, 6))

    shap.plots.bar(
        shap_values,
        show=False
    )

    output_path = (
        EXPLAINABILITY_FOLDER /
        "feature_importance.png"
    )

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    return str(output_path)
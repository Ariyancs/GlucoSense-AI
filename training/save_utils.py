import json

import pandas as pd

import joblib

from pathlib import Path

from training.config import (
    BEST_MODEL_PATH,
    METADATA_PATH,
    RESULT_DIR,
    SHAP_BACKGROUND_PATH
)


def save_model(model):

    BEST_MODEL_PATH.parent.mkdir(

        exist_ok=True,

        parents=True

    )

    joblib.dump(

        model,

        BEST_MODEL_PATH

    )


def save_metadata(metadata):

    with open(

        METADATA_PATH,

        "w"

    ) as f:

        json.dump(

            metadata,

            f,

            indent=4

        )


def save_comparison(df):

    RESULT_DIR.mkdir(

        exist_ok=True,

        parents=True

    )

    df.to_csv(

        RESULT_DIR / "model_comparison.csv",

        index=False

    )
    
def save_shap_background(background_df):

    SHAP_BACKGROUND_PATH.parent.mkdir(
        exist_ok=True,
        parents=True
    )

    joblib.dump(
        background_df,
        SHAP_BACKGROUND_PATH
    )
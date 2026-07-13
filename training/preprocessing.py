import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split

from training.config import (
    DATA_PATH,
    FEATURE_COLUMNS,
    TARGET_COLUMN,
    TEST_SIZE,
    RANDOM_STATE
)


def load_dataset():

    df = pd.read_csv(DATA_PATH)

    # Replace impossible values with NaN
    columns_with_missing = [
        "BloodPressure",
        "SkinThickness",
        "Insulin",
        "BMI"
    ]

    for column in columns_with_missing:
        df[column] = df[column].replace(0, np.nan)
    df = df[df["Glucose"] != 0]

    return df


def preprocess():

    df = load_dataset()

    X = df[FEATURE_COLUMNS]

    y = df[TARGET_COLUMN]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE
    )

    return (
        X_train,
        X_test,
        y_train,
        y_test,
        X,
        y
    )
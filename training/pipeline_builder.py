from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import (
    LinearRegression,
    Ridge,
    Lasso,
    ElasticNet
)


LINEAR_MODELS = (
    LinearRegression,
    Ridge,
    Lasso,
    ElasticNet
)


def build_pipeline(model):

    numeric_features = [
        "Pregnancies",
        "BloodPressure",
        "SkinThickness",
        "Insulin",
        "BMI",
        "DiabetesPedigreeFunction",
        "Age",
        "Outcome"
    ]

    if isinstance(model, LINEAR_MODELS):

        transformer = Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ])

    else:

        transformer = Pipeline([
            ("imputer", SimpleImputer(strategy="median"))
        ])

    preprocessor = ColumnTransformer([
        ("numeric", transformer, numeric_features)
    ])

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])

    return pipeline
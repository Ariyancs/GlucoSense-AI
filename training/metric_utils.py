import numpy as np

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from sklearn.model_selection import cross_val_score


def evaluate_model(model, X_train, X_test, y_train, y_test):

    # Train
    model.fit(X_train, y_train)

    # Predict
    predictions = model.predict(X_test)

    # Metrics
    mae = mean_absolute_error(y_test, predictions)

    rmse = np.sqrt(mean_squared_error(y_test, predictions))

    r2 = r2_score(y_test, predictions)

    return {

        "MAE": round(mae, 4),

        "RMSE": round(rmse, 4),

        "R2": round(r2, 4)

    }


def cross_validation_score(model, X, y):

    scores = cross_val_score(

        model,

        X,

        y,

        cv=5,

        scoring="r2"

    )

    return round(scores.mean(), 4)
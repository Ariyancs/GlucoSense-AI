from sklearn.model_selection import RandomizedSearchCV

from sklearn.ensemble import (
    RandomForestRegressor,
    GradientBoostingRegressor,
    ExtraTreesRegressor
)


def tune_model(pipeline, X_train, y_train):

    model = pipeline.named_steps["model"]

    if isinstance(model, RandomForestRegressor):

        params = {

            "model__n_estimators": [100, 200, 300, 500],

            "model__max_depth": [None, 5, 10, 20],

            "model__min_samples_split": [2, 5, 10],

            "model__min_samples_leaf": [1, 2, 4],

            "model__max_features": ["sqrt", "log2", None]

        }

    elif isinstance(model, GradientBoostingRegressor):

        params = {

            "model__n_estimators": [100, 200, 300],

            "model__learning_rate": [0.01, 0.05, 0.1],

            "model__max_depth": [2, 3, 4],

            "model__subsample": [0.8, 1.0]

        }

    elif isinstance(model, ExtraTreesRegressor):

        params = {

            "model__n_estimators": [100, 200, 300],

            "model__max_depth": [None, 10, 20],

            "model__min_samples_split": [2, 5],

            "model__min_samples_leaf": [1, 2]

        }

    else:
        return pipeline

    print("   🔍 Hyperparameter tuning...")

    search = RandomizedSearchCV(
        estimator=pipeline,
        param_distributions=params,
        n_iter=20,
        cv=5,
        scoring="r2",
        random_state=42,
        n_jobs=-1,
        verbose=0
    )

    search.fit(X_train, y_train)

    print(f"   ✅ Best Parameters: {search.best_params_}")

    return search.best_estimator_
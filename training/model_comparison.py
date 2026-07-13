import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.svm import SVR

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_path = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "diabetes_clean.csv"
)

model_dir = os.path.join(BASE_DIR, "models")

os.makedirs(model_dir, exist_ok=True)

# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv(data_path)

y = df["Glucose"]
X = df.drop(columns=["Glucose"])

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# -----------------------------
# Models
# -----------------------------
models = {

    "Linear Regression": LinearRegression(),

    "Decision Tree": DecisionTreeRegressor(random_state=42),

    "Random Forest": RandomForestRegressor(
        n_estimators=300,
        random_state=42
    ),

    "Gradient Boosting": GradientBoostingRegressor(
        random_state=42
    ),

    "SVR": SVR()

}

results = []

best_model = None
best_r2 = -100

for name, model in models.items():

    model.fit(X_train, y_train)

    pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, pred)
    rmse = mean_squared_error(y_test, pred) ** 0.5
    r2 = r2_score(y_test, pred)

    results.append([name, mae, rmse, r2])

    import copy

if r2 > best_r2:
    best_r2 = r2
    best_model = copy.deepcopy(model)

result_df = pd.DataFrame(
    results,
    columns=[
        "Model",
        "MAE",
        "RMSE",
        "R2"
    ]
)

print("\n")
print(result_df)

joblib.dump(
    best_model,
    os.path.join(
        model_dir,
        "best_model.pkl"
    )
)

print("\nBest model saved!")
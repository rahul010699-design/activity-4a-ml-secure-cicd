
import json
from pathlib import Path

import joblib
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "ml" / "model"
METRICS_DIR = BASE_DIR / "metrics"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
METRICS_DIR.mkdir(parents=True, exist_ok=True)


def train_model():
    # Sample house dataset
    X = [
        [1000, 2, 10],
        [1200, 2, 8],
        [1500, 3, 5],
        [1800, 3, 4],
        [2000, 4, 3],
        [2200, 4, 2],
        [2500, 4, 1],
        [2800, 5, 2],
        [3000, 5, 1],
        [1100, 2, 12],
        [1600, 3, 7],
        [2100, 4, 6],
        [2400, 4, 4],
        [2700, 5, 3],
        [3200, 5, 2],
    ]

    # Prices in INR
    y = [
        2500000, 2900000, 3800000,
        4500000, 5200000, 5800000,
        6500000, 7300000, 7800000,
        2700000, 4100000, 5500000,
        6200000, 7000000, 8500000,
    ]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    metrics = {
        "model_version": "1.0.0",
        "model_name": "house_price_prediction",
        "r2_score": round(float(r2_score(y_test, predictions)), 4),
        "mae": round(float(mean_absolute_error(y_test, predictions)), 2),
        "r2_threshold": 0.70,
        "training_samples": len(X_train),
        "testing_samples": len(X_test),
    }

    model_path = MODEL_DIR / "model.joblib"
    metrics_path = METRICS_DIR / "metrics.json"

    joblib.dump(model, model_path)

    with open(metrics_path, "w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=4)

    print("Model training completed!")
    print(f"Model saved: {model_path}")
    print(f"Metrics saved: {metrics_path}")
    print(json.dumps(metrics, indent=4))


if __name__ == "__main__":
    train_model()

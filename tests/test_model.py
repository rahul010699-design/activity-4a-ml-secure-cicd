
import json
from pathlib import Path

import joblib

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "ml" / "model" / "model.joblib"
METRICS_PATH = BASE_DIR / "metrics" / "metrics.json"


def test_model_file_exists():
    assert MODEL_PATH.exists()


def test_model_can_load():
    model = joblib.load(MODEL_PATH)
    assert model is not None


def test_model_prediction():
    model = joblib.load(MODEL_PATH)

    prediction = model.predict([[2000, 4, 3]])

    assert len(prediction) == 1
    assert prediction[0] > 0


def test_model_quality_threshold():
    with open(METRICS_PATH, "r", encoding="utf-8") as file:
        metrics = json.load(file)

    assert metrics["r2_score"] >= metrics["r2_threshold"]

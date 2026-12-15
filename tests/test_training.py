import json

import joblib

from ml import train as training


def setup_test_directories(tmp_path, monkeypatch):
    model_dir = tmp_path / "model"
    metrics_dir = tmp_path / "metrics"

    model_dir.mkdir(parents=True)
    metrics_dir.mkdir(parents=True)

    monkeypatch.setattr(training, "MODEL_DIR", model_dir)
    monkeypatch.setattr(training, "METRICS_DIR", metrics_dir)

    return model_dir, metrics_dir


def test_train_model_creates_artifacts(tmp_path, monkeypatch):
    model_dir, metrics_dir = setup_test_directories(
        tmp_path, monkeypatch
    )

    training.train_model()

    assert (model_dir / "model.joblib").exists()
    assert (metrics_dir / "metrics.json").exists()


def test_training_metrics_are_valid(tmp_path, monkeypatch):
    _, metrics_dir = setup_test_directories(tmp_path, monkeypatch)

    training.train_model()

    with (metrics_dir / "metrics.json").open(encoding="utf-8") as file:
        metrics = json.load(file)

    assert metrics["model_version"] == "1.0.0"
    assert metrics["model_name"] == "house_price_prediction"
    assert metrics["r2_score"] >= metrics["r2_threshold"]
    assert metrics["training_samples"] == 12
    assert metrics["testing_samples"] == 3


def test_saved_model_can_predict(tmp_path, monkeypatch):
    model_dir, _ = setup_test_directories(tmp_path, monkeypatch)

    training.train_model()

    model = joblib.load(model_dir / "model.joblib")
    prediction = model.predict([[1200, 2, 5]])

    assert len(prediction) == 1
    assert prediction[0] > 0


import asyncio
import json
import os
from contextlib import asynccontextmanager
from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException

from app.schemas import HouseFeatures, PredictionResponse

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "ml" / "model" / "model.joblib"
METRICS_PATH = BASE_DIR / "metrics" / "metrics.json"

# Injected by GitHub Actions or Docker during production builds.
COMMIT_SHA = os.getenv("GIT_COMMIT_SHA", "unknown")

model = None
metrics = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    global model, metrics

    if not MODEL_PATH.exists():
        raise RuntimeError(f"Model file not found: {MODEL_PATH}")

    if not METRICS_PATH.exists():
        raise RuntimeError(f"Metrics file not found: {METRICS_PATH}")

    model = await asyncio.to_thread(joblib.load, MODEL_PATH)

    metrics_text = await asyncio.to_thread(
        METRICS_PATH.read_text,
        encoding="utf-8",
    )
    metrics = json.loads(metrics_text)

    yield


app = FastAPI(
    title="House Price Prediction API",
    description="ML prediction API with model and commit traceability",
    version="1.0.0",
    lifespan=lifespan,
)

@app.middleware("http")
async def add_security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model_name": metrics.get("model_name"),
        "model_version": metrics.get("model_version"),
        "commit_sha": COMMIT_SHA,
    }


@app.post("/predict", response_model=PredictionResponse)
def predict(features: HouseFeatures):
    if model is None:
        raise HTTPException(status_code=503, detail="Model is not loaded")

    input_data = [[
        features.area_sqft,
        features.bedrooms,
        features.age_years,
    ]]

    prediction = model.predict(input_data)[0]

    return PredictionResponse(
        predicted_price=round(float(prediction), 2),
        model_version=metrics["model_version"],
    )

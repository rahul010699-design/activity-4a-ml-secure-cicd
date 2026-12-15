# Activity 4A - Secure ML Application with CI/CD

## Project Overview
A house price prediction API built using Machine Learning and FastAPI, with Docker containerization and automated security checks.

## Technology Stack
- Python 3.14
- FastAPI and Pydantic
- Scikit-learn
- Pytest and pytest-cov
- Ruff, Bandit and pip-audit
- Docker and Chainguard Python
- Trivy
- GitHub Actions

## Application Features
- House price prediction using Linear Regression.
- GET /health endpoint.
- POST /predict endpoint.
- Pydantic input validation.
- Model version tracking.
- SHA256 model integrity verification.

## Model Metrics
- Model version: 1.0.0
- R2 score: 0.9959
- MAE: 85346.67
- Quality threshold: 0.70
- Training samples: 12
- Testing samples: 3

Note: This is a demonstration model trained using a small synthetic dataset.

## Testing Results
- 10 tests passed.
- 94% total test coverage.
- Ruff checks passed.
- Bandit scan passed.
- pip-audit reported no known vulnerabilities.
- Model hash verification passed.

## Run Locally

Install dependencies:
python -m pip install -r requirements.txt

Start API:
python -m uvicorn app.main:app --reload

API documentation:
http://127.0.0.1:8000/docs

## Run Tests
python -m pytest tests/ --cov=app --cov=ml --cov-report=term-missing

## Docker

Build:
docker build -f Dockerfile.chainguard -t house-price-api:latest .

Run:
docker run -d --name house-price-api -p 8002:8080 house-price-api:latest

Health endpoint:
http://localhost:8002/health

Prediction endpoint:
http://localhost:8002/predict

## CI/CD
Workflow: .github/workflows/ci.yml

Configured checks include Ruff, pytest, Bandit, pip-audit, Gitleaks, Hadolint, model quality validation, SHA256 verification and Trivy.

GitHub Actions execution remains pending verification.

## Google Cloud Deployment
Cloud deployment is pending because the configured Google Cloud billing account is delinquent/disabled.

Pending work:
- Artifact Registry
- Cloud Storage model versioning
- IAM service account
- Terraform deployment
- Cloud Run
- Cloud Monitoring dashboard and alerts

## Evidence
Screenshots are maintained in docs/evidence/.

## Project Status
Local application, tests, Docker build and security checks have been completed. GitHub CI execution and Google Cloud deployment remain pending.



# Activity 4A - Secure ML Application with CI/CD

## 1. Project Overview

A house price prediction API built using Machine Learning and FastAPI, with containerization, automated testing, model integrity checks, and security-focused CI workflows.



## 2. Technology Stack



- Python 3.14

- FastAPI and Pydantic

- Scikit-learn and Linear Regression

- Pytest and pytest-cov

- Ruff, Bandit and pip-audit

- Docker and Chainguard Python images

- Hadolint and Trivy

- OWASP ZAP Baseline Scan

- GitHub Actions

- Terraform and Google Cloud configuration



## 3. Application Features



- House price prediction.

- GET `/health` endpoint.

- POST `/predict` endpoint.

- Pydantic request validation.

- Model version tracking.

- SHA256 model integrity verification.

- Security response header: `X-Content-Type-Options: nosniff`.



## 4. Model Metrics



- Model version: 1.0.0

- Model: Linear Regression

- R2 score: 0.9959

- MAE: 85346.67

- Quality threshold: 0.70

- Training samples: 12

- Testing samples: 3



Note: This is a demonstration model trained using a small synthetic dataset. Its evaluation results should not be interpreted as production performance.



## 5. Testing Results

- 10 tests passed.
- 93% total test coverage (latest local Windows run).
- Ruff checks passed.
- Bandit security scan passed with no issues.
- pip-audit reported no known vulnerabilities.
- Model quality gate passed.
- Model SHA256 integrity verification passed.

## 6. Docker Security



- Multi-stage Chainguard Docker build.

- Base images pinned by immutable SHA256 digests.

- Non-root runtime user.

- Hadolint Dockerfile validation.

- Trivy HIGH and CRITICAL vulnerability gate configured in CI.



## 7. OWASP ZAP Baseline Scan



Final passive baseline scan target:



`http://host.docker.internal:8002/health`



Final results:



- PASS: 62

- WARN: 0

- FAIL: 0

- INFO: 0



The initial scan identified a missing X-Content-Type-Options header. The application was updated with security middleware and the subsequent scan passed this check.



The ZAP spider also reported that the root `/` endpoint returned HTTP 404. The application exposes `/health` and `/predict`; this is not a security alert.



This was a passive baseline scan, not a full penetration test.



Reports are stored in `docs/evidence/`.



## 8. Local Rollback Demonstration



A PowerShell script demonstrates a local rollback simulation:



`scripts/local-rollback-demo.ps1`



The demonstration verifies container failure detection, starts a known-good image, checks application health, and performs a prediction request.



This is a local simulation, not an actual Cloud Run rollback.



## 9. Load Test

Latest local test results:

- Total requests: 200
- Successful requests: 200
- Failed requests: 0
- Duration: 2.07 seconds
- Throughput: 96.6 requests/second
- Average latency: 102.43 ms
- P50 latency: 52.9 ms
- P95 latency: 95.74 ms
- P99 latency: 1033.39 ms

Results are stored in `metrics/load-test-results.json`.

These measurements represent a local demonstration test, not production capacity or Cloud Run performance.

## 10. Run Locally



Install dependencies:



```powershell

python -m pip install -r requirements.txt

```



Start API:



```powershell

python -m uvicorn app.main:app --reload

```



API documentation:



`http://127.0.0.1:8000/docs`



## 11. Run Tests



```powershell

python -m pytest tests/ --cov=app --cov=ml --cov-report=term-missing

```



## 12. Docker



Build:



```powershell

docker build -f Dockerfile.chainguard -t house-price-api:latest .

```



Run:



```powershell

docker run -d --name house-price-api -p 8002:8080 house-price-api:latest

```



Health endpoint:



`http://localhost:8002/health`



Prediction endpoint:



`http://localhost:8002/predict`



## 13. CI/CD Pipeline



Workflow: `.github/workflows/ci.yml`



Configured checks include:



- Ruff

- Pytest and coverage

- Bandit

- pip-audit

- Gitleaks

- Hadolint

- Model quality gate

- SHA256 model verification

- Trivy HIGH and CRITICAL vulnerability gate



GitHub Actions Run #9 passed all three jobs. Final verification: Run #10 also passed all three jobs for commit `7faa520`.



## 14. Terraform and Google Cloud



Terraform configuration is maintained in the `terraform/` directory.



Configured infrastructure includes:



- Artifact Registry repository

- Versioned Cloud Storage bucket

- Dedicated Cloud Run service account

- Least-privilege model bucket access

- Cloud Run service configuration
- Cloud Monitoring dashboard and alert policy configuration: terraform/monitoring.tf



Terraform formatting and validation completed successfully.



### Cloud Deployment Status



Actual Google Cloud deployment is pending because the configured billing account is closed/disabled.



Not deployed or verified:



- Artifact Registry resources

- Cloud Storage bucket

- Cloud Run service

- Live Cloud Monitoring dashboard and alert policy (configuration prepared locally; not deployed)

- Cloud-based deployment and rollback



Terraform configuration is prepared but has not been applied.



## 15. Evidence



Evidence is maintained in:



- `docs/evidence/`

- `metrics/`

- `scripts/`



## 16. Project Status

Completed locally:

- ML model and FastAPI application
- Automated tests (10 passed, 93% latest local coverage)
- Secure Docker build
- Model quality and integrity gates
- Passive ZAP baseline scan
- Local rollback simulation
- Local load test
- Terraform configuration and validation
- GitHub Actions CI pipeline (Runs #9 and #10 passed all three jobs)
- GitHub Actions Run #9 screenshot (`docs/evidence/github-actions-run-9.png`)

Pending:

- Actual Google Cloud deployment (billing account unavailable)
- Deploy Cloud Monitoring dashboard and alert policy after GCP billing is restored
- Cloud-based deployment and rollback verification





---

## 17. Model Training and Production Release Lifecycle

The ML model follows a controlled release process before production deployment.

### 1. Model Training
- Train the house price prediction model using the training dataset.
- Generate the trained model artifact (`ml/model/model.joblib`).
- Save model evaluation metrics in `metrics/metrics.json`.

### 2. Model Quality Validation
- Execute `scripts/check_model_quality.py`.
- Verify that the model R² score meets the minimum threshold of 0.7.
- Reject models that do not meet the quality requirement.

### 3. Model Integrity Verification
- Generate the SHA256 checksum using `scripts/generate_model_hash.py`.
- Store the checksum in `ml/model/model.sha256`.
- Verify model integrity using `scripts/verify_model_hash.py`.

### 4. Automated CI Validation
GitHub Actions performs:
- Model SHA256 integrity verification before tests.
- Model quality validation.
- Ruff code-quality checks.
- Automated tests with a minimum 90% coverage requirement.
- Bandit security scanning.
- pip-audit dependency vulnerability scanning.
- Gitleaks secret detection.

### 5. Container Build
- Build the production image using `Dockerfile.chainguard`.
- Inject the Git commit SHA during the Docker build.
- Scan the container image using Trivy.

### 6. Production Deployment
- Push the validated Docker image to Google Artifact Registry.
- Deploy the application to Google Cloud Run.
- Verify application health and prediction endpoints.

### 7. Monitoring and Rollback
- Monitor Cloud Run request count, latency and HTTP errors.
- Use Cloud Monitoring alert policies.
- Roll back to a previous healthy Cloud Run revision when necessary.

**Current deployment status:** Local model training, validation, testing, security checks and container build configuration are prepared. Actual Google Cloud deployment, live monitoring and Cloud Run rollback remain pending until GCP billing is available.

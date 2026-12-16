import json
import sys
from pathlib import Path

metrics_path = Path(
    sys.argv[1] if len(sys.argv) > 1 else "metrics/metrics.json"
)

if not metrics_path.exists():
    raise SystemExit(f"ERROR: Metrics file not found: {metrics_path}")

metrics = json.loads(metrics_path.read_text(encoding="utf-8"))

score = metrics["r2_score"]
threshold = metrics["r2_threshold"]

print(f"Model: {metrics.get('model_name', 'unknown')}")
print(f"Model R2 score: {score}")
print(f"Required R2 threshold: {threshold}")

if score < threshold:
    raise SystemExit(
        "FAILED: Model quality gate rejected the model."
    )

print("PASSED: Model quality gate.")

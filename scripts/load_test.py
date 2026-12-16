
import json
import statistics
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

URL = "http://localhost:8003/predict"
TOTAL_REQUESTS = 200
WORKERS = 10

PAYLOAD = json.dumps({
    "area_sqft": 1200,
    "bedrooms": 2,
    "age_years": 5,
}).encode("utf-8")


def send_request():
    start = time.perf_counter()

    try:
        request = Request(
            URL,
            data=PAYLOAD,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        with urlopen(request, timeout=10) as response:
            response.read()

        return True, (time.perf_counter() - start) * 1000

    except (URLError, TimeoutError, OSError):
        return False, (time.perf_counter() - start) * 1000


def main():
    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=WORKERS) as executor:
        results = list(
            executor.map(
                lambda _: send_request(),
                range(TOTAL_REQUESTS),
            )
        )

    duration = time.perf_counter() - start

    latencies = [latency for _, latency in results]
    successful = sum(success for success, _ in results)
    failed = TOTAL_REQUESTS - successful

    sorted_latencies = sorted(latencies)

    def percentile(values, percent):
        index = round((percent / 100) * (len(values) - 1))
        return values[index]

    report = {
        "target": URL,
        "total_requests": TOTAL_REQUESTS,
        "successful_requests": successful,
        "failed_requests": failed,
        "duration_seconds": round(duration, 3),
        "requests_per_second": round(TOTAL_REQUESTS / duration, 2),
        "average_latency_ms": round(statistics.mean(latencies), 2),
        "p50_latency_ms": round(percentile(sorted_latencies, 50), 2),
        "p95_latency_ms": round(percentile(sorted_latencies, 95), 2),
        "p99_latency_ms": round(percentile(sorted_latencies, 99), 2),
    }

    output = Path("metrics/load-test-results.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=4), encoding="utf-8")

    print(json.dumps(report, indent=4))
    print(f"\nResults saved to: {output}")


if __name__ == "__main__":
    main()

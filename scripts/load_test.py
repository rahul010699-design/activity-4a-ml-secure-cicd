import http.client
import json
import statistics
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HOST = "localhost"
PORT = 8003
PATH = "/predict"
URL = f"http://{HOST}:{PORT}{PATH}"

TOTAL_REQUESTS = 200
WORKERS = 10
TIMEOUT = 10

PAYLOAD = json.dumps({
    "area_sqft": 1200,
    "bedrooms": 2,
    "age_years": 5,
}).encode("utf-8")


def send_request():
    start = time.perf_counter()
    connection = http.client.HTTPConnection(
        HOST,
        PORT,
        timeout=TIMEOUT,
    )

    try:
        connection.request(
            "POST",
            PATH,
            body=PAYLOAD,
            headers={"Content-Type": "application/json"},
        )

        response = connection.getresponse()
        response.read()

        success = 200 <= response.status < 300

        return success, (time.perf_counter() - start) * 1000

    except (OSError, TimeoutError, http.client.HTTPException):
        return False, (time.perf_counter() - start) * 1000

    finally:
        connection.close()


def percentile(values, percent):
    index = round((percent / 100) * (len(values) - 1))
    return values[index]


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

import json
import os
import time
from urllib.parse import urlencode
from urllib.request import urlopen

from aiops.anomaly_detection.detector import detect_anomaly

PROMETHEUS_URL = os.getenv(
    "PROMETHEUS_URL", "http://localhost:9090"
)

QUERY = (
    '100 - (avg by (instance) '
    '(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)'
)


def analyze_nodes():
    end = time.time()
    start = end - 3600

    params = urlencode({
        "query": QUERY,
        "start": start,
        "end": end,
        "step": "1m",
    })

    url = f"{PROMETHEUS_URL}/api/v1/query_range?{params}"

    with urlopen(url, timeout=15) as response:
        payload = json.loads(response.read())

    if payload.get("status") != "success":
        raise RuntimeError(f"Prometheus query failed: {payload}")

    reports = []

    for series in payload["data"]["result"]:
        values = [float(value) for _, value in series["values"]]

        if len(values) < 3:
            continue

        reports.append({
            "node": series["metric"].get("instance", "unknown"),
            **detect_anomaly(values[:-1], values[-1]),
        })

    return reports


if __name__ == "__main__":
    reports = analyze_nodes()

    if not reports:
        print("No CPU metric history available.")
    for report in reports:
        print(json.dumps(report, indent=2))

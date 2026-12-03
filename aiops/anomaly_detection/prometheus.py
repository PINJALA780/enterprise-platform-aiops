import json
import os
from urllib.parse import urlencode
from urllib.request import urlopen


PROMETHEUS_URL = os.getenv(
    "PROMETHEUS_URL",
    "http://kube-prometheus-stack-prometheus.monitoring.svc:9090",
)


def query_prometheus(query: str) -> list[dict]:
    params = urlencode({"query": query})
    url = f"{PROMETHEUS_URL}/api/v1/query?{params}"

    with urlopen(url, timeout=10) as response:
        payload = json.loads(response.read())

    if payload.get("status") != "success":
        raise RuntimeError("Prometheus query failed")

    return payload["data"]["result"]


def get_node_cpu_usage() -> list[dict]:
    query = (
        '100 - (avg by (instance) '
        '(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)'
    )
    return query_prometheus(query)

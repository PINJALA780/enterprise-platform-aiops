import json
import os
from urllib.parse import urlencode
from urllib.request import urlopen


def fetch_alerts(base_url: str | None = None) -> list[dict]:
    base_url = (base_url or os.getenv(
        "ALERTMANAGER_URL", "http://localhost:9093"
    )).rstrip("/")

    query = urlencode({
        "active": "true",
        "silenced": "false",
        "inhibited": "false",
    })

    url = f"{base_url}/api/v2/alerts?{query}"

    with urlopen(url, timeout=10) as response:
        payload = json.loads(response.read().decode("utf-8"))

    alerts = []
    for item in payload:
        if item.get("status", {}).get("state") != "active":
            continue

        alerts.append({
            "labels": item.get("labels", {}),
            "annotations": item.get("annotations", {}),
            "startsAt": item.get("startsAt"),
            "fingerprint": item.get("fingerprint"),
            "status": "firing",
        })

    return alerts

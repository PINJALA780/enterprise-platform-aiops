from collections import defaultdict


SEVERITY_RANK = {
    "info": 1,
    "warning": 2,
    "error": 3,
    "critical": 4,
}


def correlate_alerts(alerts: list[dict]) -> list[dict]:
    """
    Group alerts affecting the same namespace and workload.
    """

    groups = defaultdict(list)

    for alert in alerts:
        labels = alert.get("labels", {})

        namespace = labels.get("namespace", "unknown")
        workload = (
            labels.get("service")
            or labels.get("app")
            or labels.get("deployment")
            or labels.get("statefulset")
            or labels.get("alertname", "unknown")
        )

        groups[(namespace, workload)].append(alert)

    results = []

    for (namespace, workload), related in groups.items():
        highest = max(
            related,
            key=lambda a: SEVERITY_RANK.get(
                a.get("labels", {}).get("severity", "info"), 1
            ),
        )

        results.append({
            "namespace": namespace,
            "workload": workload,
            "alert_count": len(related),
            "alert_names": [
                a.get("labels", {}).get("alertname", "Unknown")
                for a in related
            ],
            "highest_severity": highest.get(
                "labels", {}
            ).get("severity", "info"),
            "summaries": [
                a.get("annotations", {}).get("summary", "")
                for a in related
            ],
        })

    return results

import json
import sys

from aiops.alertmanager import fetch_alerts
from aiops.pipeline import analyze_incident
from aiops.anomaly_detection.analyze import analyze_nodes


def main():
    try:
        alerts = fetch_alerts()
        incidents = analyze_incident(alerts)

        try:
            anomalies = analyze_nodes()
            anomaly_status = "success"
            anomaly_error = None
        except Exception as exc:
            anomalies = []
            anomaly_status = "unavailable"
            anomaly_error = str(exc)

        print(json.dumps({
            "source": "Prometheus Alertmanager + Prometheus Metrics",
            "alerts_received": len(alerts),
            "incidents_analyzed": len(incidents),
            "reports": incidents,
            "anomaly_analysis": {
                "status": anomaly_status,
                "metric": "node CPU utilization",
                "lookback": "1 hour",
                "nodes_analyzed": len(anomalies),
                "results": anomalies,
                "error": anomaly_error,
            },
            "automation_policy": {
                "automatic_remediation": False,
                "human_approval_required": True,
            },
        }, indent=2))

    except Exception as exc:
        print(f"AIOps analysis failed: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

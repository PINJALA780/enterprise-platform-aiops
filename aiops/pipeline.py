from aiops.correlation.engine import correlate_alerts
from aiops.rca.analyzer import analyze_root_cause
from aiops.recommendations.engine import generate_recommendation


def analyze_incident(alerts: list[dict]) -> list[dict]:
    ignored = {"watchdog", "infoinhibitor"}
    actionable = [
        alert for alert in alerts
        if alert.get("labels", {}).get("alertname", "").lower() not in ignored
    ]
    correlated = correlate_alerts(actionable)
    reports = []

    for group in correlated:
        rca = analyze_root_cause(group)

        reports.append({
            "correlation": group,
            "root_cause_analysis": rca,
            "recommendation": generate_recommendation(group, rca),
        })

    return reports

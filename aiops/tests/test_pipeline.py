from aiops.pipeline import analyze_incident


def test_pipeline_correlates_alerts_and_analyzes_root_cause():
    alerts = [
        {
            "labels": {
                "alertname": "HighCPUUsage",
                "namespace": "enterprise",
                "service": "reference-service",
                "severity": "critical",
            },
            "annotations": {"summary": "High CPU utilization detected"},
        },
        {
            "labels": {
                "alertname": "CPUThrottling",
                "namespace": "enterprise",
                "service": "reference-service",
                "severity": "warning",
            },
            "annotations": {"summary": "CPU throttling detected"},
        },
    ]

    reports = analyze_incident(alerts)

    assert len(reports) == 1
    assert reports[0]["correlation"]["alert_count"] == 2
    assert reports[0]["root_cause_analysis"]["likely_cause"] == "High CPU utilization"
    assert reports[0]["root_cause_analysis"]["requires_human_approval"] is True

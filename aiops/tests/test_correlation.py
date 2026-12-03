from aiops.correlation.engine import correlate_alerts


def test_related_alerts_are_grouped():
    alerts = [
        {
            "labels": {
                "alertname": "HighCPU",
                "namespace": "production",
                "app": "payment-service",
                "severity": "warning",
            },
            "annotations": {"summary": "CPU usage high"},
        },
        {
            "labels": {
                "alertname": "HighMemory",
                "namespace": "production",
                "app": "payment-service",
                "severity": "critical",
            },
            "annotations": {"summary": "Memory usage high"},
        },
    ]

    result = correlate_alerts(alerts)

    assert len(result) == 1
    assert result[0]["alert_count"] == 2
    assert result[0]["highest_severity"] == "critical"
    assert set(result[0]["alert_names"]) == {"HighCPU", "HighMemory"}


def test_different_workloads_are_separated():
    alerts = [
        {"labels": {"namespace": "production", "app": "payments"}},
        {"labels": {"namespace": "production", "app": "orders"}},
    ]

    result = correlate_alerts(alerts)

    assert len(result) == 2


def test_empty_alert_list():
    assert correlate_alerts([]) == []

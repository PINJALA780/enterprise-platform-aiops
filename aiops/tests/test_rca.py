from aiops.rca.analyzer import analyze_root_cause


def test_cpu_root_cause():
    result = analyze_root_cause({
        "workload": "payment-service",
        "namespace": "production",
        "alert_names": ["HighCPU"],
        "summaries": ["CPU usage exceeded 90%"],
    })

    assert result["likely_cause"] == "High CPU utilization"
    assert result["requires_human_approval"] is True


def test_memory_root_cause():
    result = analyze_root_cause({
        "workload": "orders",
        "namespace": "production",
        "alert_names": ["OOMKilled"],
        "summaries": ["Memory pressure detected"],
    })

    assert result["likely_cause"] == "Memory pressure"


def test_unknown_signal():
    result = analyze_root_cause({
        "workload": "unknown-service",
        "namespace": "production",
        "alert_names": ["CustomAlert"],
        "summaries": [],
    })

    assert result["requires_human_approval"] is True
    assert result["likely_cause"].startswith("Unknown")

from aiops.anomaly_detection.detector import detect_anomaly


def test_normal_cpu_usage():
    result = detect_anomaly([10, 11, 9, 10, 11], 10)
    assert result["anomaly"] is False


def test_abnormal_cpu_usage():
    result = detect_anomaly([10, 11, 9, 10, 11], 90)
    assert result["anomaly"] is True


def test_insufficient_history():
    result = detect_anomaly([10, 11], 90)
    assert result["anomaly"] is False
    assert result["z_score"] is None


def test_constant_baseline():
    result = detect_anomaly([10, 10, 10], 10)
    assert result["anomaly"] is False

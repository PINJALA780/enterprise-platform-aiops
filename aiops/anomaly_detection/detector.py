from statistics import mean, pstdev


def detect_anomaly(
    historical_values: list[float],
    current_value: float,
    threshold: float = 2.5,
) -> dict:
    if len(historical_values) < 3:
        return {
            "anomaly": False,
            "reason": "Insufficient historical data",
            "z_score": None,
        }

    baseline = mean(historical_values)
    deviation = pstdev(historical_values)

    if deviation == 0:
        is_anomaly = current_value != baseline
        z_score = None if is_anomaly else 0.0
    else:
        z_score = (current_value - baseline) / deviation
        is_anomaly = abs(z_score) >= threshold

    return {
        "anomaly": is_anomaly,
        "baseline": round(baseline, 2),
        "current_value": current_value,
        "z_score": round(z_score, 2) if z_score is not None else None,
        "threshold": threshold,
        "reason": (
            "Value deviates significantly from historical baseline"
            if is_anomaly else "Value is within expected range"
        ),
    }

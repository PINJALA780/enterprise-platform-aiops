def generate_recommendation(correlation: dict, rca: dict) -> dict:
    severity = correlation.get("highest_severity", "info").lower()

    risk_levels = {
        "critical": "high",
        "error": "high",
        "warning": "medium",
        "info": "low",
    }

    return {
        "workload": rca.get("workload", "unknown"),
        "namespace": rca.get("namespace", "unknown"),
        "likely_cause": rca.get("likely_cause"),
        "recommended_action": rca.get("recommended_action"),
        "risk_level": risk_levels.get(severity, "medium"),
        "evidence": rca.get("evidence"),
        "approval_status": "pending",
        "requires_human_approval": True,
        "automatic_execution_enabled": False,
    }

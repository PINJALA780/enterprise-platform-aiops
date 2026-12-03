def analyze_root_cause(correlation: dict) -> dict:
    names = [name.lower() for name in correlation.get("alert_names", [])]
    summaries = " ".join(correlation.get("summaries", [])).lower()
    signals = " ".join(names) + " " + summaries

    if "kubelettoomanypods" in names or "too many pods" in summaries:
        cause = "Kubernetes node pod capacity exhausted"
        evidence = "Kubelet reports that the node is running at pod capacity"
        action = "Inspect node pod density, maxPods configuration and available node capacity"
    elif any(x in names for x in ["kubecontrollermanagerdown", "kubeschedulerdown"]):
        cause = "Kubernetes control-plane monitoring target unavailable"
        evidence = "Prometheus reports that the control-plane scrape target disappeared"
        action = "Check Prometheus target discovery and EKS control-plane monitoring configuration"
    elif "cpu" in signals:
        cause = "High CPU utilization"
        evidence = "CPU-related alert detected"
        action = "Inspect CPU usage, hot processes and resource limits"
    elif any(x in signals for x in ["memory", "out of memory"]) or "oom" in names:
        cause = "Memory pressure"
        evidence = "Memory or OOM-related alert detected"
        action = "Inspect memory usage, OOM events and container limits"
    elif "latency" in signals or "timeout" in signals:
        cause = "Application latency or dependency slowdown"
        evidence = "Latency or timeout alert detected"
        action = "Inspect application traces and downstream dependencies"
    elif "error" in signals or "5xx" in signals:
        cause = "Application errors"
        evidence = "Error-related alert detected"
        action = "Inspect application logs and recent deployments"
    elif "pod" in signals or "restart" in signals:
        cause = "Kubernetes workload instability"
        evidence = "Pod or restart-related alert detected"
        action = "Inspect pod events, probes and container logs"
    else:
        cause = "Unknown - further investigation required"
        evidence = "No matching diagnostic signal"
        action = "Inspect metrics, logs, traces and Kubernetes events"

    return {
        "workload": correlation.get("workload", "unknown"),
        "namespace": correlation.get("namespace", "unknown"),
        "likely_cause": cause,
        "evidence": evidence,
        "recommended_action": action,
        "requires_human_approval": True,
    }

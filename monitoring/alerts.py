def generate_alert(metrics):

    alerts = []

    if metrics["failure_rate"] > 5:
        alerts.append("High failure rate")

    if metrics["avg_response_time_ms"] > 500:
        alerts.append("High response latency")

    if metrics["accuracy"] < 85:
        alerts.append("Accuracy degradation")

    return alerts


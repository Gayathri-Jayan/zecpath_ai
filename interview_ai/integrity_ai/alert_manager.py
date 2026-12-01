def generate_alerts(flags):

    alerts = []

    for flag in flags:

        alerts.append(
            f"Warning: {flag.replace('_', ' ').title()} detected."
        )

    return alerts
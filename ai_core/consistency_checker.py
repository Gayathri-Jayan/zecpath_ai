def check_consistency(scores):

    values = list(scores.values())

    spread = max(values) - min(values)

    if spread <= 15:
        return "High"

    elif spread <= 30:
        return "Moderate"

    return "Low"
def normalize_score(score):
    try:
        score = float(score)
    except (TypeError, ValueError):
        return 0.0

    return round(max(0, min(score, 100)), 2)


def calculate_consistent_score(scores, weights=None):

    if not scores:
        return 0.0

    normalized = {
        key: normalize_score(value)
        for key, value in scores.items()
    }

    if weights is None:
        weights = {
            "ats": 0.20,
            "screening": 0.15,
            "hr": 0.20,
            "technical": 0.25,
            "machine_test": 0.20
        }

    total_weight = sum(weights.values())

    if total_weight == 0:
        return 0.0

    final_score = sum(
        normalized.get(key, 0) * weight
        for key, weight in weights.items()
    ) / total_weight

    return round(final_score, 2)
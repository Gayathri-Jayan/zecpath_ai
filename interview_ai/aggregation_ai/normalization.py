"""
Normalize score between 0 and 100
"""

def normalize(score):

    return max(0, min(round(score,2),100))


def normalize_scores(scores):
    """
    Normalize all scores to the range 0–100.
    """
    normalized = {}

    for key, value in scores.items():
        normalized[key] = max(min(value, 100), 0)

    return normalized
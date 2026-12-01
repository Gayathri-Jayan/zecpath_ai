"""
Decision Confidence Score
"""

def calculate_confidence(final_score,
                         behavior_score,
                         integrity_score):

    confidence = (
        final_score * 0.60 +
        behavior_score * 0.20 +
        integrity_score * 0.20
    )

    return round(confidence, 2)

def calculate_decision_confidence(scores):
    """
    Calculate confidence based on score consistency.
    """
    if not scores:
        return 0

    variance = max(scores) - min(scores)

    confidence = max(100 - variance, 50)

    return round(confidence, 2)


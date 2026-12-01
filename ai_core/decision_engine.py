def validate_decision_score(score):

    score = max(0, min(float(score), 100))

    return round(score, 2)
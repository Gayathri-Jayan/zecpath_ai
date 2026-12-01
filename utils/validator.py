def validate_score(score):
    if score is None:
        raise ValueError("Score cannot be None")

    if not isinstance(score, (int, float)):
        raise TypeError("Score must be numeric")

    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100")

    return True

def handle_edge_cases(answer):

    if not answer or len(answer.strip()) == 0:
        return "empty"

    if len(answer.split()) < 3:
        return "too_short"

    if len(answer) > 1000:
        return "too_long"

    return "valid"
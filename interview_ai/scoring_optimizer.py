def normalize(score):

    score = max(0, score)

    score = min(score, 100)

    return round(score, 2)
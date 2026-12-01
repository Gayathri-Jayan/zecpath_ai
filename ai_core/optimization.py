def optimize_scores(scores):

    optimized = scores.copy()

    for key, value in optimized.items():

        if value < 0:
            optimized[key] = 0

        elif value > 100:
            optimized[key] = 100

    return optimized
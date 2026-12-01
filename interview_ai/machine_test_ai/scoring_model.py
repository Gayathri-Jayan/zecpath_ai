"""
Machine Test Scoring Model
"""

def calculate_score(correctness,
                    efficiency,
                    code_quality,
                    problem_solving):

    score = (
        correctness * 0.40 +
        efficiency * 0.25 +
        code_quality * 0.20 +
        problem_solving * 0.15
    )

    return round(score, 2)
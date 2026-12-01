from interview_ai.machine_test_ai.scoring_model import calculate_score
from interview_ai.machine_test_ai.time_scoring import time_bonus

def evaluate_task(correctness,
                  efficiency,
                  code_quality,
                  problem_solving,
                  time_taken,
                  allotted_time):

    base_score = calculate_score(
        correctness,
        efficiency,
        code_quality,
        problem_solving
    )

    bonus = time_bonus(
        time_taken,
        allotted_time
    )

    final_score = min(base_score + bonus, 100)

    return {

        "base_score": base_score,

        "time_bonus": bonus,

        "final_score": round(final_score, 2)

    }
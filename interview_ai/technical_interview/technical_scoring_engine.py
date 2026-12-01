from interview_ai.technical_interview.scoring_rubric import SCORING_RUBRIC
from interview_ai.technical_interview.answer_depth_analyzer import analyze_answer_depth


def normalize_score(score, difficulty):

    weights = {
        "basic": 1.0,
        "intermediate": 1.1,
        "advanced": 1.2
    }

    return round(min(score * weights[difficulty], 100), 2)


def technical_score(
    question_type,
    difficulty,
    accuracy,
    logic,
    real_world,
    answer
):

    rubric = SCORING_RUBRIC[question_type]

    depth_info = analyze_answer_depth(answer)

    if depth_info["depth_level"] == "Deep":
        depth = 100

    elif depth_info["depth_level"] == "Moderate":
        depth = 70

    else:
        depth = 40

    score = (

        accuracy * rubric["accuracy"] +

        depth * rubric["depth"] +

        logic * rubric["logic"] +

        real_world * rubric["real_world"]

    ) / 100

    final = normalize_score(score, difficulty)

    return {

        "technical_score": final,

        "depth_level": depth_info["depth_level"],

        "score_breakdown": {

            "accuracy": accuracy,

            "depth": depth,

            "logic": logic,

            "real_world": real_world

        },
        

    }
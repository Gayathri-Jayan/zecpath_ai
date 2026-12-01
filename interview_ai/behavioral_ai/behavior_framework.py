from interview_ai.behavioral_ai.scoring_model import calculate_behavior_score


def behavior_framework(

    focus,

    distraction,

    nervousness

):

    score = calculate_behavior_score(

        focus,

        distraction,

        nervousness

    )

    return {

        "behavior_score": score,

        "level":

            "Good" if score >= 80 else

            "Average" if score >= 60 else

            "Needs Improvement"

    }
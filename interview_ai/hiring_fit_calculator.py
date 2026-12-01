from interview_ai.unified_scoring_engine import calculate_unified_score


def hiring_fit(
        ats_score,
        screening_score,
        hr_score,
        role="default"
):

    score = calculate_unified_score(
        ats_score,
        screening_score,
        hr_score,
        role
    )

    percentage = score["final_score"]

    if percentage >= 85:

        decision = "Strong Hire"

    elif percentage >= 70:

        decision = "Hire"

    elif percentage >= 55:

        decision = "Consider"

    else:

        decision = "Reject"

    score["hiring_fit"] = percentage
    score["decision"] = decision

    return score
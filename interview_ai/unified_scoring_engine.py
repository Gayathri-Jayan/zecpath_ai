from interview_ai.role_weight_config import get_role_weights


def calculate_unified_score(
        ats_score,
        screening_score,
        hr_score,
        role="default"
):

    weights = get_role_weights(role)

    final_score = (
        ats_score * weights["ats"] +
        screening_score * weights["screening"] +
        hr_score * weights["hr"]
    )

    return {
        "ats_score": ats_score,
        "screening_score": screening_score,
        "hr_score": hr_score,
        "final_score": round(final_score, 2)
    }
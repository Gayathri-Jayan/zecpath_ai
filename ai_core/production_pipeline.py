from ai_core.final_scoring import calculate_consistent_score
from ai_core.final_output_formatter import format_candidate_output


def production_pipeline(
    candidate_id,
    scores,
    risks=None,
    strengths=None,
    weaknesses=None
):
    """
    Final production-ready candidate evaluation pipeline.
    """

    final_score = calculate_consistent_score(scores)

    if final_score >= 80:
        decision = "Selected"
    elif final_score >= 60:
        decision = "Hold / Review"
    else:
        decision = "Rejected"

    return format_candidate_output(
        candidate_id=candidate_id,
        scores=scores,
        final_score=final_score,
        decision=decision,
        risks=risks,
        strengths=strengths,
        weaknesses=weaknesses
    )
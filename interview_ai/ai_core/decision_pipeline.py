
from interview_ai.ai_core.recommendation_engine import recommend
from interview_ai.ai_core.explainability import explain_decision


def decision_pipeline(candidate_id,
                      final_score,
                      behavior_score,
                      integrity_score):

    result = recommend(
        final_score,
        behavior_score,
        integrity_score
    )

    return {

        "candidate_id": candidate_id,

        "decision": result["decision"],

        "confidence_score": result["confidence_score"],

        "explanation": explain_decision(
            final_score,
            behavior_score,
            integrity_score
        )

    }
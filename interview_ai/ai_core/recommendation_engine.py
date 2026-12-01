from interview_ai.ai_core.decision_ai import generate_decision
from interview_ai.ai_core.confidence_score import calculate_confidence


def recommend(final_score,
              behavior_score,
              integrity_score):

    decision = generate_decision(
        final_score,
        behavior_score,
        integrity_score
    )

    confidence = calculate_confidence(
        final_score,
        behavior_score,
        integrity_score
    )

    return {
        "decision": decision,
        "confidence_score": confidence
    }
def format_candidate_output(
    candidate_id,
    scores,
    final_score,
    decision,
    risks=None
):

    risks = risks or {}

    return {
        "candidate_id": candidate_id,
        "scores": scores,
        "final_score": round(float(final_score), 2),
        "decision": decision,
        "risks": risks,
        "summary": {
            "technical": scores.get("technical", 0),
            "machine_test": scores.get("machine_test", 0),
            "overall": round(float(final_score), 2)
        }
    }
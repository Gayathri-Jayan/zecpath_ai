def generate_technical_report(candidate_id, result):

    decision = "Hire"

    if result["technical_score"] < 60:
        decision = "Reject"

    elif result["technical_score"] < 75:
        decision = "Consider"

    return {

        "candidate_id": candidate_id,

        "technical_score": result["technical_score"],

        "depth_level": result["depth_level"],

        "decision": decision,

        "breakdown": result["score_breakdown"]

    }
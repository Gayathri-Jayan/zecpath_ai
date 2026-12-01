def explain_decision(final_score,
                     behavior_score,
                     integrity_score):

    return {
        "final_score":
            f"Hiring score = {final_score}",

        "behavior":
            f"Behavior score = {behavior_score}",

        "integrity":
            f"Integrity score = {integrity_score}",

        "reason":
            "Decision generated using hiring score, behavior and integrity."
    }

def generate_explanation(scores, decision):

    strengths = []
    weaknesses = []

    if scores.get("technical", 0) > 80:
        strengths.append("Strong technical skills")

    if scores.get("communication", 0) > 75:
        strengths.append("Good communication")

    if scores.get("behavior", 100) < 60:
        weaknesses.append("Behavioral concerns")

    if scores.get("integrity", 100) < 60:
        weaknesses.append("Integrity risks")

    return {
        "decision": decision,
        "strengths": strengths,
        "weaknesses": weaknesses
    }
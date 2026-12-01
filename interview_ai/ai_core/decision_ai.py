"""
Decision AI Engine
"""

def generate_decision(final_score,
                      behavior_score,
                      integrity_score):

    # Risk evaluation
    if behavior_score < 50 or integrity_score < 50:
        return "Hold / Review"

    if final_score >= 80:
        return "Selected"

    elif final_score >= 60:
        return "Hold / Review"

    return "Rejected"
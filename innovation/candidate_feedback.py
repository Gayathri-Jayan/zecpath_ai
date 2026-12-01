from innovation.ai_coaching import coaching_suggestions
from innovation.ai_coaching import coaching_suggestions


def generate_feedback(scores):

    return {
        "strengths": [
            "Strong technical skills"
            if scores.get("technical", 0) >= 80
            else "Needs technical improvement"
        ],

        "recommendations": coaching_suggestions(scores)
    }
def coaching_suggestions(scores):

    suggestions = []

    if scores.get("communication", 100) < 70:
        suggestions.append(
            "Improve communication skills."
        )

    if scores.get("technical", 100) < 70:
        suggestions.append(
            "Practice coding and system design."
        )

    if scores.get("behavior", 100) < 70:
        suggestions.append(
            "Maintain eye contact and confidence."
        )

    if not suggestions:
        suggestions.append(
            "Excellent performance. Keep practicing."
        )

    return suggestions
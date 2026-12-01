KEYWORDS = [
    "because",
    "therefore",
    "architecture",
    "optimization",
    "performance",
    "scalability",
    "database",
    "api",
    "cache",
    "security"
]


def analyze_answer_depth(answer):

    score = 0

    answer = answer.lower()

    for keyword in KEYWORDS:

        if keyword in answer:
            score += 1

    if score >= 6:
        level = "Deep"

    elif score >= 3:
        level = "Moderate"

    else:
        level = "Shallow"

    return {
        "depth_level": level,
        "keyword_score": score
    }
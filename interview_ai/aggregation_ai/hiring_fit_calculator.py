from interview_ai.aggregation_ai.weightage import ROLE_WEIGHTS
from interview_ai.aggregation_ai.normalization import normalize


def calculate_hiring_fit(role, scores):

    weights = ROLE_WEIGHTS[role]

    final = (

        scores["ats"] * weights["ats"] +

        scores["screening"] * weights["screening"] +

        scores["hr"] * weights["hr"] +

        scores["technical"] * weights["technical"] +

        scores["machine_test"] * weights["machine_test"]

    )

    return normalize(final)
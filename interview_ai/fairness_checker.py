PROTECTED_FIELDS = [
    "gender",
    "age",
    "religion",
    "caste",
    "ethnicity",
    "marital_status"
]

def fairness_review(candidate_data):

    ignored = []

    for field in PROTECTED_FIELDS:
        if field in candidate_data:
            ignored.append(field)

    return {
        "fair": True,
        "ignored_fields": ignored
    }
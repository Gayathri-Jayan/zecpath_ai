def score_breakdown(scores):

    return {

        "ATS Score": scores["ats"],

        "Screening Score": scores["screening"],

        "HR Score": scores["hr"],

        "Technical Score": scores["technical"],

        "Machine Test Score": scores["machine_test"]

    }

def explain_scores():

    return {
        "ats": "Good resume-job match",
        "screening": "Clear responses with minor gaps",
        "hr": "Strong communication and confidence",
        "technical": "High technical depth",
        "machine_test": "Good practical coding performance"
    }
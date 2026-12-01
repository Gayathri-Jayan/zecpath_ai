def generate_report(candidate_data):
    return {
        "candidate": candidate_data["candidate"],
        "ats_summary": candidate_data["ats"],
        "screening": candidate_data["screening"],
        "hr": candidate_data["hr"],
        "technical": candidate_data["technical"],
        "behavior": candidate_data["behavior"],
        "machine_test": candidate_data["machine_test"],
        "recommendation": candidate_data["decision"]
    }
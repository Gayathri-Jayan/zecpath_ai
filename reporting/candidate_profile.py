def candidate_profile(data):

    return {

        "candidate_id": data["candidate_id"],

        "name": data["name"],

        "role": data["role"],

        "overall_score": data["final_score"],

        "decision": data["decision"]

    }
def create_candidate_object(candidate_id,
                            role,
                            hiring_fit,
                            scores):

    return {

        "candidate_id": candidate_id,

        "role": role,

        "hiring_fit_score": hiring_fit,

        "scores": scores

    }
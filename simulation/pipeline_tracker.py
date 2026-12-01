def track_pipeline(candidate_id, stages):

    return {
        "candidate_id": candidate_id,
        "completed_stages": stages,
        "status": "Completed" if all(stages.values()) else "Incomplete"
    }
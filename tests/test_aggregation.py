from interview_ai.aggregation_ai.aggregation_engine import aggregate_candidate

scores = {

    "ats": 85,

    "screening": 80,

    "hr": 78,

    "technical": 88,

    "machine_test": 90

}

result = aggregate_candidate(

    candidate_id="C7001",

    role="Software Engineer",

    scores=scores

)

print(result)

assert result["hiring_fit_score"] > 0
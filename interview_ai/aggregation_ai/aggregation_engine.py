from interview_ai.aggregation_ai.hiring_fit_calculator import calculate_hiring_fit
from interview_ai.aggregation_ai.transparency import score_breakdown
from interview_ai.aggregation_ai.unified_candidate import create_candidate_object
from aggregation_ai.normalization import normalize_scores

def aggregate_candidate(candidate_id,
                        role,
                        scores):

    hiring_fit = calculate_hiring_fit(

        role,

        scores

    )

    breakdown = score_breakdown(scores)

    return create_candidate_object(

        candidate_id,

        role,

        hiring_fit,

        breakdown

    )
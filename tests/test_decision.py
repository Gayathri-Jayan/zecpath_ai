from interview_ai.ai_core.decision_pipeline import decision_pipeline

def test_decision():

    result = decision_pipeline(
        candidate_id="C10001",
        final_score=86,
        behavior_score=82,
        integrity_score=90
    )

    assert result["decision"] == "Selected"
    assert result["confidence_score"] > 0
    assert "explanation" in result
from interview_ai.ai_core.recommendation_engine import recommendation_pipeline

result = recommendation_pipeline(
    candidate_id="C10001",
    scores={
        "technical": 90,
        "communication": 85,
        "behavior": 90,
        "integrity": 90,
        "final_score": 85
    },
    behavior_risk="Low Risk",
    integrity_risk="Low Risk"
)

assert result["decision"] == "Selected"
assert result["confidence_score"] > 0
assert "explanation" in result

if __name__ == "__main__":
    test_decision()
    print("All tests passed!")
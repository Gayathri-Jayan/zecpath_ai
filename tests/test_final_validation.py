from ai_core.final_production_system import production_pipeline


def test_final_candidate():
    result = production_pipeline(
        "C001",
        {
            "ats": 85,
            "screening": 80,
            "hr": 85,
            "technical": 88,
            "machine_test": 85
        }
    )

    assert "candidate_id" in result
    assert "final_score" in result
    assert "decision" in result

    assert 0 <= result["final_score"] <= 100

    assert result["decision"] in [
        "Selected",
        "Hold / Review",
        "Rejected"
    ]


def test_score_overflow():
    result = production_pipeline(
        "C002",
        {
            "ats": 120,
            "technical": -10
        }
    )

    assert 0 <= result["final_score"] <= 100


def test_empty_scores():
    result = production_pipeline("C003", {})

    assert "final_score" in result
    assert 0 <= result["final_score"] <= 100


if __name__ == "__main__":
    test_final_candidate()
    test_score_overflow()
    test_empty_scores()

    print("All final validation tests passed!")
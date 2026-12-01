from ai_core.production_pipeline import production_pipeline


def test_selected_candidate():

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

    assert result["decision"] == "Selected"
    assert 0 <= result["overall_score"] <= 100
    assert result["status"] == "Ready for Recruiter Review"


def test_score_bounds():

    result = production_pipeline(
        "C002",
        {
            "ats": 120,
            "screening": -20,
            "hr": 80,
            "technical": 90,
            "machine_test": 75
        }
    )

    assert 0 <= result["overall_score"] <= 100


def test_empty_scores():

    result = production_pipeline(
        "C003",
        {}
    )

    assert result["overall_score"] == 0
    assert result["decision"] == "Rejected"


if __name__ == "__main__":
    test_selected_candidate()
    test_score_bounds()
    test_empty_scores()

    print("All production pipeline tests passed!")
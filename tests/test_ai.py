from ai_core.optimization import optimize_scores
from ai_core.consistency_checker import check_consistency

def test_optimization():

    scores = {
        "ats": 105,
        "screening": 70,
        "hr": -5,
        "technical": 90
    }

    optimized = optimize_scores(scores)

    assert optimized["ats"] == 100
    assert optimized["hr"] == 0

    consistency = check_consistency(optimized)

    assert consistency in ["High", "Moderate", "Low"]

if __name__ == "__main__":
    test_optimization()
    print("Optimization test passed!")



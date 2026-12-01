from simulation.full_system_simulation import simulate_hiring_pipeline

def test_pipeline():

    candidate = {
        "candidate_id": "C001"
    }

    result = simulate_hiring_pipeline(candidate)

    assert result["final_decision"] in [
        "Selected",
        "Hold / Review",
        "Rejected"
    ]

if __name__ == "__main__":
    test_pipeline()
    print("Pipeline simulation passed")
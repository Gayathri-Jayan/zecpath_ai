from innovation.ai_roadmap import get_roadmap
from innovation.ai_coaching import coaching_suggestions

def test_innovation():

    roadmap = get_roadmap()

    assert "Phase 1" in roadmap

    suggestions = coaching_suggestions({
        "technical": 60,
        "communication": 80,
        "behavior": 75
    })

    assert len(suggestions) > 0


if __name__ == "__main__":
    test_innovation()
    print("Innovation tests passed")
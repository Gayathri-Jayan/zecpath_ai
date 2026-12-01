from utils.validator import validate_score

def test_validator():

    assert validate_score(80)

    try:
        validate_score(150)
    except ValueError:
        assert True

if __name__ == "__main__":
    test_validator()
    print("Stability tests passed")
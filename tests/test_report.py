from reporting.report_generator import generate_report

def test_report():

    sample = {

        "candidate": "John",

        "ats": "Good resume",

        "screening": "Passed",

        "hr": "Good communication",

        "technical": "Excellent",

        "behavior": "Low Risk",

        "machine_test": "Strong",

        "decision": "Selected"

    }

    report = generate_report(sample)

    assert report["recommendation"] == "Selected"


if __name__ == "__main__":
    test_report()
    print("Report test passed")
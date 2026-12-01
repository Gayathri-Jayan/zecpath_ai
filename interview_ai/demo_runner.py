from interview_ai.hr_score_report import generate_hr_report


def run_demo():

    report = generate_hr_report(
        candidate_id="C101",
        answer="I have worked on Python, Django, REST APIs and successfully delivered backend projects.",
        relevance_score=90
    )

    return report


if __name__ == "__main__":

    print(run_demo())
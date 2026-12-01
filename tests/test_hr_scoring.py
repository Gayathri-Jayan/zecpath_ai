from interview_ai.hr_score_report import generate_hr_report

report = generate_hr_report(

    "C101",

    "I have worked on Python and Django projects for two years.",

    90
)

print(report)

assert report["score_breakdown"]["final_hr_score"] > 0

def test_stability():

    from interview_ai.hr_scoring_engine import smooth_score

    result = smooth_score(

        [50,60,90,30]

    )

    assert result > 0
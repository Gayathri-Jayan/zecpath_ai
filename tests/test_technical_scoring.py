from interview_ai.technical_interview.technical_scoring_engine import technical_score
from interview_ai.technical_interview.technical_report import generate_technical_report

result = technical_score(

    question_type="coding",

    difficulty="intermediate",

    accuracy=85,

    logic=80,

    real_world=75,

    answer="""
    I optimized the API because performance was slow.
    Added caching and improved database indexing.
    This architecture reduced response time.
    """

)

report = generate_technical_report("C2001", result)

print(report)
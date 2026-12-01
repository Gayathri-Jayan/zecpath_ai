from interview_ai.hiring_fit_calculator import hiring_fit

result = hiring_fit(

    ats_score=88,

    screening_score=84,

    hr_score=91,

    role="software_engineer"
)

print(result)
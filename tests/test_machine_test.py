from interview_ai.machine_test_ai.machine_test_framework import machine_test_framework

result = machine_test_framework(

    correctness=90,

    efficiency=80,

    code_quality=85,

    problem_solving=88,

    time_taken=40,

    allotted_time=60,

    status="Passed",

    test_cases_passed=18,

    total_test_cases=20

)

print(result)

assert result["machine_test_score"]["final_score"] > 0

assert "task_score" in result
assert "decision" in result
assert "breakdown" in result

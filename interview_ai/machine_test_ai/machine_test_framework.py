from interview_ai.machine_test_ai.task_evaluator import evaluate_task
from interview_ai.machine_test_ai.execution_tracker import capture_execution

def machine_test_framework(correctness,
                           efficiency,
                           code_quality,
                           problem_solving,
                           time_taken,
                           allotted_time,
                           status,
                           test_cases_passed,
                           total_test_cases):

    score = evaluate_task(
        correctness,
        efficiency,
        code_quality,
        problem_solving,
        time_taken,
        allotted_time
    )

    execution = capture_execution(
        status,
        time_taken,
        test_cases_passed,
        total_test_cases
    )

    return {

        "machine_test_score": score,

        "execution_details": execution

    }
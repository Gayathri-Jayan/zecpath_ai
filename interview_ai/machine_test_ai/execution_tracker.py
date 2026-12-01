"""
Execution Tracker
"""

def capture_execution(status,
                      execution_time,
                      test_cases_passed,
                      total_test_cases):

    return {

        "status": status,

        "execution_time": execution_time,

        "test_cases_passed": test_cases_passed,

        "total_test_cases": total_test_cases

    }
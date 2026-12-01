from interview_ai.ethics_policy import get_consent
from interview_ai.fairness_checker import fairness_review
from interview_ai.compliance_manager import compliance_status
from interview_ai.explainability import explain_score

print(get_consent())

print(fairness_review({
    "name":"John",
    "age":25,
    "gender":"Male"
}))

print(compliance_status())

print(explain_score())
from security.access_control import has_permission

from security.audit_logger import log_event

log = log_event(
    "decision_generated",
    "C15001",
    {"decision": "Selected"}
)

assert log["candidate_id"] == "C15001"
assert "timestamp" in log

def test_security():

    assert has_permission("Admin", "delete_report")

    assert not has_permission("Recruiter", "delete_report")

if __name__ == "__main__":
    test_security()
    print("Security test passed")


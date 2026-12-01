from interview_ai.integrity_ai.malpractice_detector import detect_malpractice
from interview_ai.integrity_ai.risk_flagger import calculate_risk
from interview_ai.integrity_ai.alert_manager import generate_alerts


def evaluate_integrity(events):

    flags = detect_malpractice(events)

    return {

        "flags": flags,

        "risk_level": calculate_risk(flags),

        "alerts": generate_alerts(flags)

    }
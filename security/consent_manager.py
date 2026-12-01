def verify_consent(consent_given):

    if consent_given:
        return "Consent Verified"

    return "Consent Required"

from datetime import datetime

def verify_consent(candidate_id, consent):

    return {
        "candidate_id": candidate_id,
        "consent": consent,
        "timestamp": datetime.utcnow().isoformat(),
        "status": "Verified" if consent else "Denied"
    }
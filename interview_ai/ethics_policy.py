CONSENT_REQUIRED = True

CONSENT_TEXT = """
The candidate must provide explicit consent before the interview.
The interview data will only be used for recruitment purposes.
"""

def get_consent():
    return {
        "consent_required": CONSENT_REQUIRED,
        "message": CONSENT_TEXT
    }
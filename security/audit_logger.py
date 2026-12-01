from datetime import datetime

def log_event(candidate_id, event_type, details):

    return {
        "candidate_id": candidate_id,
        "event_type": event_type,
        "details": details,
        "timestamp": datetime.now().isoformat()
    }
import datetime

def audit_decision(candidate_id, decision, score):

    return {

        "candidate_id": candidate_id,

        "decision": decision,

        "score": score,

        "timestamp": datetime.datetime.utcnow().isoformat()

    }
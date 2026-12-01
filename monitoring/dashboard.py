def dashboard():

    return {

        "candidate_processing_today": 850,

        "successful_interviews": 620,

        "failed_interviews": 15,

        "average_score": 79.4,

        "system_status": "Healthy"

    }

def dashboard_status(metrics, alerts):

    return {

        "system_health": "Healthy" if not alerts else "Warning",

        "metrics": metrics,

        "alerts": alerts

    }
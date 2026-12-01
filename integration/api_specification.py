API_ENDPOINTS = {

    "resume_parser": {
        "endpoint": "/api/v1/resume/parse",
        "method": "POST",
        "processing": "async"
    },

    "ats_scoring": {
        "endpoint": "/api/v1/ats/score",
        "method": "POST",
        "processing": "async"
    },

    "screening_ai": {
        "endpoint": "/api/v1/screening/evaluate",
        "method": "POST",
        "processing": "sync"
    },

    "hr_interview": {
        "endpoint": "/api/v1/hr/interview",
        "method": "POST",
        "processing": "sync"
    },

    "technical_interview": {
        "endpoint": "/api/v1/technical/interview",
        "method": "POST",
        "processing": "sync"
    },

    "machine_test": {
        "endpoint": "/api/v1/machine-test/evaluate",
        "method": "POST",
        "processing": "async"
    },

    "decision_ai": {
        "endpoint": "/api/v1/decision",
        "method": "POST",
        "processing": "sync"
    }

}


def get_api_list():
    return API_ENDPOINTS
def resume_request():

    return {

        "candidate_id": "C1001",

        "resume_path": "resume.pdf"

    }


def resume_response():

    return {

        "status": "success",

        "ats_score": 82,

        "skills": [

            "Python",

            "FastAPI",

            "SQL"

        ]

    }


def interview_request():

    return {

        "candidate_id": "C1001",

        "question": "Explain REST APIs",

        "answer": "REST APIs use HTTP methods..."

    }


def interview_response():

    return {

        "technical_score": 84,

        "decision": "Continue"

    }
ROLE_SKILLS = {

    "MERN":[
        "JavaScript",
        "React",
        "Node.js",
        "MongoDB",
        "Express"
    ],

    "Java":[
        "Java",
        "Spring Boot",
        "SQL",
        "Microservices"
    ],

    "DevOps":[
        "Docker",
        "Kubernetes",
        "CI/CD",
        "Linux",
        "AWS"
    ],

    "data_scientist": [
        "Python",
        "ML",
        "Statistics",
        "Data Analysis"
    ],
    "Python":[
        "Python",
        "Django",
        "Flask",
        "REST APIs"
    ]
}

def get_skills(role):
    return ROLE_SKILLS.get(role, [])
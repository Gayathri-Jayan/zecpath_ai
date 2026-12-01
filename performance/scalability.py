SCALING_PLAN = {

    "deployment": "Microservices",

    "load_balancing": True,

    "horizontal_scaling": True,

    "containerization": [
        "Docker",
        "Kubernetes"
    ],

    "cloud": [
        "AWS",
        "Azure",
        "GCP"
    ]
}


def get_scaling_strategy():
    return SCALING_PLAN
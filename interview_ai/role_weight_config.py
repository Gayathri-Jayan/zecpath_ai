ROLE_WEIGHTS = {

    "default": {
        "ats": 0.30,
        "screening": 0.30,
        "hr": 0.40
    },

    "software_engineer": {
        "ats": 0.40,
        "screening": 0.25,
        "hr": 0.35
    },

    "manager": {
        "ats": 0.20,
        "screening": 0.30,
        "hr": 0.50
    }
}


def get_role_weights(role):

    return ROLE_WEIGHTS.get(
        role,
        ROLE_WEIGHTS["default"]
    )
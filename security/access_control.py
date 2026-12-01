ROLE_PERMISSIONS = {
    "Recruiter": ["view_report"],
    "HR Manager": ["view_report", "download_report"],
    "Admin": ["view_report", "download_report", "delete_report"]
}

def has_permission(role, action):
    return action in ROLE_PERMISSIONS.get(role, [])


JWT_ENABLED = True

API_KEY_REQUIRED = True
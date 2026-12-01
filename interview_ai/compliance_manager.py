RETENTION_DAYS = 180

def compliance_status():

    return {

        "data_retention_days": RETENTION_DAYS,

        "delete_after_retention": True,

        "encryption": True,

        "audit_logs": True
    }
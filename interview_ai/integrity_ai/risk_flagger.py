def calculate_risk(flags):

    count = len(flags)

    if count == 0:
        return "Low Risk"

    elif count <= 2:
        return "Moderate Risk"

    return "High Risk"
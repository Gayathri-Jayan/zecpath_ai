import json

def export_report(report, filename="candidate_report.json"):

    with open(filename, "w") as file:

        json.dump(report, file, indent=4)

    return filename
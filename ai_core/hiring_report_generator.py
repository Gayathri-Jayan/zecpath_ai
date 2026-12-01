def generate_recruiter_summary(report):

    return {
        "candidate_id": report["candidate_id"],
        "overall_score": report.get("final_score", 0),
        "recommendation": report.get("final_recommendation", "Review"),
        "strengths": report["summary"].get("strengths", []),
        "weaknesses": report["summary"].get("weaknesses", []),
        "risks": report["summary"].get("risks", []),
        "status": "Ready for Recruiter Review"
    }
def calculate_metrics(results):

    selected = sum(
        1 for r in results
        if r["decision"] == "Selected"
    )

    rejected = len(results) - selected

    return {
        "total_candidates": len(results),
        "selected": selected,
        "rejected": rejected
    }
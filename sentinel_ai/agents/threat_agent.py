def run_threat_agent(detections):

    persons = sum(
        1 for d in detections
        if d["label"] == "person"
    )

    fences = sum(
        1 for d in detections
        if d["label"] == "fence"
    )

    score = 0

    score += persons * 25

    if fences > 0:
        score += 20

    score = min(score, 100)

    if score >= 80:
        risk = "HIGH"

    elif score >= 40:
        risk = "MEDIUM"

    else:
        risk = "LOW"

    return {
        "engine": "Rule-Based Threat Scoring",
        "risk": risk,
        "score": score,
        "detections": detections,
        "summary": f"{persons} persons detected near border fencing."
    }
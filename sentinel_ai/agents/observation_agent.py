def run_observation_agent(detections):

    persons = 0
    fences = 0

    for d in detections:

        if d["label"] == "person":
            persons += 1

        elif d["label"] == "fence":
            fences += 1

    return {
        "person_count": persons,
        "fence_count": fences,
        "total_detections": len(detections)
    }

    
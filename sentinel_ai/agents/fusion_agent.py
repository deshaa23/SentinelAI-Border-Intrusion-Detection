# sentinel_ai/agents/fusion_agent.py

from sentinel_ai.utils.ollama_client import (
    generate_brief
)


def run_fusion_agent(
    observation,
    terrain,
    threat,
    intelligence
):

    risk = threat["risk"]

    if risk == "HIGH":

        action = (
            "Immediate patrol verification recommended. "
            "Dispatch nearest patrol unit and initiate surveillance."
        )

    elif risk == "MEDIUM":

        action = (
            "Monitor and verify suspicious activity. "
            "Increase surveillance frequency."
        )

    else:

        action = (
            "No immediate action required. "
            "Continue routine monitoring."
        )

    summary = (
        f"{observation['person_count']} persons detected. "
        f"{observation['fence_count']} border fences detected. "
        f"Terrain assessment: {terrain['caption']}"
    )

    # Generate LLM Brief using Ollama
    llm_brief = generate_brief(
        intelligence["prompt"]
    )

    return {

        "risk_level": risk,

        "threat_score": threat["score"],

        "summary": summary,

        "recommended_action": action,

        "supporting_intelligence":
        intelligence["documents"],

        "llm_status": "available",

        "llm_model": "phi3",

        "llm_brief": llm_brief
    }
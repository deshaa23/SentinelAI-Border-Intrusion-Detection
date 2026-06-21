# sentinel_ai/agents/intelligence_agent.py

from langchain_core.prompts import PromptTemplate

from sentinel_ai.rag.rag_retriever import (
    retrieve_intelligence
)

template = PromptTemplate.from_template(
"""
You are an AI Border Security Intelligence Officer.

Threat Analysis:
{threat}

Terrain Analysis:
{terrain}

Retrieved Border Intelligence:
{intel}

Generate a professional intelligence briefing containing:

1. Situation Assessment
2. Threat Evaluation
3. Risk Level Justification
4. Recommended Response
5. Patrol Instructions

Keep the briefing concise and operational.
"""
)


def run_intelligence_agent(
    threat_data,
    terrain_data
):

    # Retrieve relevant border intelligence
    docs = retrieve_intelligence(
        threat_data["summary"]
    )

    intel_text = "\n\n".join(
        doc["text"]
        for doc in docs
    )

    prompt = template.format(
        threat=threat_data["summary"],
        terrain=terrain_data["caption"],
        intel=intel_text
    )

    return {

        "documents": docs,

        "prompt": prompt,

        "retrieved_context": intel_text,

        "query": threat_data["summary"]

    }
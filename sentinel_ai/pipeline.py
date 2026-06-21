# sentinel_ai/pipeline.py

from sentinel_ai.utils.detector import detect

from sentinel_ai.agents.observation_agent import (
    run_observation_agent
)

from sentinel_ai.agents.terrain_agent import (
    run_terrain_agent
)

from sentinel_ai.agents.threat_agent import (
    run_threat_agent
)

from sentinel_ai.agents.intelligence_agent import (
    run_intelligence_agent
)

from sentinel_ai.agents.fusion_agent import (
    run_fusion_agent
)


class SentinelPipeline:

    def analyze(
        self,
        image_bytes,
        filename
    ):

        trace = []

        detections, overlay = detect(
            image_bytes
        )

        trace.append(
            f"Detected {len(detections)} objects"
        )

        observation = run_observation_agent(
            detections
        )

        trace.append(
            "Observation Agent completed"
        )

        terrain = run_terrain_agent(
            image_bytes
        )

        trace.append(
            "Terrain Agent completed"
        )

        threat = run_threat_agent(
            detections
        )

        trace.append(
            "Threat Agent completed"
        )

        intelligence = run_intelligence_agent(
            threat,
            terrain
        )

        trace.append(
            "Intelligence Agent completed"
        )

        fusion = run_fusion_agent(
            observation,
            terrain,
            threat,
            intelligence
        )

        trace.append(
            "Fusion Agent completed"
        )

        return {

            "overlay_image": overlay,

            "agents": {

                "observation": observation,

                "terrain": terrain,

                "threat": threat,

                "fusion": fusion
            },

            "trace": trace
        }
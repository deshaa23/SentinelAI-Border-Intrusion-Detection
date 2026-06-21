from pathlib import Path
import streamlit as st

from sentinel_ai.pipeline import SentinelPipeline
from sentinel_ai.reporting import build_markdown_report


st.set_page_config(
    page_title="SentinelAI",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="expanded"
)


@st.cache_resource
def load_pipeline():
    return SentinelPipeline()


pipeline = load_pipeline()


# ----------------------------------------------------
# MILITARY THEME
# ----------------------------------------------------

st.markdown("""
<style>

.stApp{
    background:#101512;
    color:#edf4ef;
}

[data-testid="stSidebar"]{
    background:#121a16;
    border-right:1px solid #344239;
}

h1,h2,h3,p,span,label{
    color:#edf4ef !important;
}

[data-testid="metric-container"]{
    background:#18211d;
    border:1px solid #344239;
    padding:15px;
    border-radius:8px;
}

.stButton button{
    background:#3fd28b !important;
    color:#07110b !important;
    font-weight:700 !important;
    border:none !important;
}

.stButton button:hover{
    background:#36bc7c !important;
}

.stTabs [data-baseweb="tab"]{
    background:#18211d;
}

#MainMenu{
    visibility:hidden;
}

footer{
    visibility:hidden;
}

header{
    visibility:hidden;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------
# SIDEBAR
# ----------------------------------------------------

with st.sidebar:

    st.title("SentinelAI")

    st.caption(
        "Multi-Agent Border Surveillance & Threat Intelligence"
    )

    uploaded = st.file_uploader(
        "Upload Mission Frame",
        type=["jpg", "jpeg", "png"]
    )

    analyze = st.button(
        "Analyze Mission Frame",
        use_container_width=True
    )

    st.divider()

    st.subheader("Agent Stack")

    st.write("1. Terrain Agent")
    st.write("2. Threat Agent")
    st.write("3. Observation Agent")
    st.write("4. Intelligence Agent")
    st.write("5. Fusion Agent")

# ----------------------------------------------------
# HERO
# ----------------------------------------------------

hero1, hero2 = st.columns([5,1])

with hero1:

    st.caption("Offline AI Command Dashboard")

    st.markdown("""
    <h1 style='font-size:70px;margin-bottom:0'>
    SentinelAI
    </h1>
    """, unsafe_allow_html=True)

    st.markdown("""
    <h2 style='font-size:42px;margin-top:0'>
    Multi-agent threat intelligence
    from a single border frame.
    </h2>
    """, unsafe_allow_html=True)

with hero2:

    st.success("READY")

# ----------------------------------------------------
# NO IMAGE
# ----------------------------------------------------

if uploaded is None:

    st.info(
        "Upload a border surveillance image to begin analysis."
    )

    st.stop()

image_bytes = uploaded.getvalue()

st.image(
    image_bytes,
    caption="Mission Frame",
    use_container_width=True
)

if not analyze:
    st.stop()

# ----------------------------------------------------
# ANALYSIS
# ----------------------------------------------------

with st.spinner("Running SentinelAI Agents..."):

    result = pipeline.analyze(
        image_bytes,
        uploaded.name
    )

agents = result["agents"]

observation = agents["observation"]
terrain = agents["terrain"]
threat = agents["threat"]
fusion = agents["fusion"]

report = build_markdown_report(result)

# ----------------------------------------------------
# METRICS
# ----------------------------------------------------

m1, m2, m3, m4 = st.columns(4)

m1.metric(
    "Risk Level",
    fusion["risk_level"]
)

m2.metric(
    "Threat Score",
    fusion["threat_score"]
)

m3.metric(
    "Detections",
    len(threat["detections"])
)

m4.metric(
    "Persons",
    observation["person_count"]
)

# ----------------------------------------------------
# MAIN DASHBOARD
# ----------------------------------------------------

left, right = st.columns([1.5,1])

with left:

    st.subheader("Threat Overlay")

    st.image(
        result["overlay_image"],
        use_container_width=True
    )

with right:

    st.subheader("Fusion Summary")

    risk = fusion["risk_level"]

    if risk == "HIGH":
        st.error(f"🔴 {risk}")

    elif risk == "MEDIUM":
        st.warning(f"🟠 {risk}")

    else:
        st.success(f"🟢 {risk}")

    st.write(
        fusion["summary"]
    )

    st.warning(
        fusion["recommended_action"]
    )

    st.subheader(
        "Intelligence Brief"
    )

    st.info(
        fusion["llm_brief"]
    )

# ----------------------------------------------------
# TABS
# ----------------------------------------------------

tab1, tab2, tab3, tab4 = st.tabs([
    "Agent Trace",
    "Detections",
    "Retrieved Intelligence",
    "Mission Report"
])

# ----------------------------------------------------
# TRACE
# ----------------------------------------------------

with tab1:

    st.subheader("Execution Trace")

    for step in result["trace"]:

        st.write(
            f"• {step}"
        )

    st.subheader("Agent Outputs")

    st.json(
        {
            "observation": observation,
            "terrain": terrain,
            "threat": {
                "risk": threat["risk"],
                "score": threat["score"]
            },
            "fusion": fusion
        }
    )

# ----------------------------------------------------
# DETECTIONS
# ----------------------------------------------------

with tab2:

    st.subheader("Detection Table")

    st.dataframe(
        threat["detections"],
        use_container_width=True,
        hide_index=True
    )

# ----------------------------------------------------
# INTELLIGENCE
# ----------------------------------------------------

with tab3:

    st.subheader(
        "Retrieved Intelligence"
    )

    for doc in fusion["supporting_intelligence"]:

        with st.expander(
            f"{doc['title']} | Score {doc['score']}"
        ):

            st.write(
                doc["text"]
            )

# ----------------------------------------------------
# REPORT
# ----------------------------------------------------

with tab4:

    st.subheader("Mission Report")

    st.download_button(
        "Download Report",
        data=report,
        file_name="sentinelai_report.md",
        mime="text/markdown"
    )

    st.code(
        report,
        language="markdown"
    )

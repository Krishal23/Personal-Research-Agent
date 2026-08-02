import streamlit as st
from agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

st.set_page_config(page_title="Research Agent", page_icon="🔎", layout="centered")

# ----------------------------- styling -----------------------------
st.markdown("""
<style>
    .block-container { padding-top: 2.5rem; max-width: 780px; }
    h1 { font-weight: 700; letter-spacing: -0.5px; }

    div[data-testid="stTextInput"] input {
        border-radius: 10px;
        padding: 0.7rem 1rem;
        border: 1px solid #2a2a30;
    }

    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        padding: 0.55rem 1rem;
        transition: all 0.15s ease;
    }
    .stButton > button:hover { transform: translateY(-1px); }

    div[data-testid="stExpander"] {
        border-radius: 12px;
        border: 1px solid rgba(128,128,128,0.2);
        margin-bottom: 0.6rem;
    }

    .result-card {
        border: 1px solid rgba(128,128,128,0.2);
        border-radius: 14px;
        padding: 1.3rem 1.5rem;
        margin: 0.8rem 0 1.2rem 0;
        background: rgba(128,128,128,0.04);
    }
    .result-card h4 { margin-top: 0; }

    div[data-testid="stProgress"] > div > div > div {
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------- pipeline config -----------------------------
STAGES = [
    ("search", "🔍", "Searching the web"),
    ("read", "📖", "Reading top source"),
    ("write", "✍️", "Drafting report"),
    ("critique", "🧐", "Critiquing report"),
]

def init_state():
    defaults = {
        "running": False,
        "stage_idx": 0,
        "topic": "",
        "results": {},
        "confirm_stop": False,
        "done": False,
        "stopped": False,
    }
    for k, v in defaults.items():
        st.session_state.setdefault(k, v)

init_state()

# ----------------------------- header -----------------------------
st.title("🔎 Personal Research Agent")
st.caption("Search → Read → Write → Critique, powered by autonomous agents")

# ----------------------------- input -----------------------------
if not st.session_state.running:
    topic = st.text_input(
        "Research topic",
        value=st.session_state.topic,
        placeholder="e.g. Impact of AI on renewable energy",
    )
    start = st.button("🚀 Start Research", type="primary", use_container_width=True)
    if start:
        if topic.strip():
            st.session_state.topic = topic
            st.session_state.running = True
            st.session_state.stage_idx = 0
            st.session_state.results = {}
            st.session_state.done = False
            st.session_state.stopped = False
            st.rerun()
        else:
            st.warning("Please enter a topic first.")
else:
    st.text_input("Research topic", value=st.session_state.topic, disabled=True)

# ----------------------------- stop confirmation dialog -----------------------------
@st.dialog("Stop this research?")
def confirm_stop_dialog():
    st.write(f"Stop researching **{st.session_state.topic}**?")
    st.caption("Anything already generated will stay on screen — it just won't continue to the next step.")
    c1, c2 = st.columns(2)
    if c1.button("Yes, stop", type="primary", use_container_width=True):
        st.session_state.running = False
        st.session_state.confirm_stop = False
        st.session_state.stopped = True
        st.rerun()
    if c2.button("Keep going", use_container_width=True):
        st.session_state.confirm_stop = False
        st.rerun()

if st.session_state.confirm_stop:
    confirm_stop_dialog()

# ----------------------------- progress + stop button -----------------------------
if st.session_state.running:
    idx = st.session_state.stage_idx
    total = len(STAGES)
    pct = idx / total
    label = f"{STAGES[idx][1]} {STAGES[idx][2]}..." if idx < total else "Wrapping up..."
    st.progress(pct, text=label)
    if st.button("🛑 Stop", use_container_width=True):
        st.session_state.confirm_stop = True
        st.rerun()

if st.session_state.stopped:
    st.info("⏹️ Research stopped. You can review what was generated below, or start a new topic.")

if st.session_state.done:
    st.success("✅ Research complete!")

# ----------------------------- live intermediate results -----------------------------
results = st.session_state.results

if "search_results" in results:
    with st.expander("🔍 Search Results", expanded=False):
        st.write(results["search_results"])

if "scraped_content" in results:
    with st.expander("📖 Scraped Content", expanded=False):
        st.write(results["scraped_content"])

if "report" in results:
    st.markdown('<div class="result-card">', unsafe_allow_html=True)
    st.markdown("#### 📄 Report")
    st.markdown(results["report"])
    st.markdown('</div>', unsafe_allow_html=True)

if "feedback" in results:
    st.markdown('<div class="result-card">', unsafe_allow_html=True)
    st.markdown("#### 🧐 Critic Feedback")
    st.markdown(results["feedback"])
    st.markdown('</div>', unsafe_allow_html=True)

# ----------------------------- run next stage -----------------------------
if st.session_state.running and not st.session_state.confirm_stop:
    idx = st.session_state.stage_idx
    if idx < len(STAGES):
        key = STAGES[idx][0]
        with st.spinner(f"{STAGES[idx][1]} {STAGES[idx][2]}..."):
            if key == "search":
                agent = build_search_agent()
                res = agent.invoke({
                    "messages": [("user", f"Find recent, reliable and detailed information about: {st.session_state.topic}")]
                })
                st.session_state.results["search_results"] = res["messages"][-1].content

            elif key == "read":
                agent = build_reader_agent()
                res = agent.invoke({
                    "messages": [("user",
                        f"Based on the following search results about {st.session_state.topic}, "
                        f"pick the most relevant URL and scrape it for deeper content. \n\n"
                        f"Search Results:\n{st.session_state.results['search_results'][:800]}"
                    )]
                })
                st.session_state.results["scraped_content"] = res["messages"][-1].content

            elif key == "write":
                research_combined = (
                    f"Search Results : \n {st.session_state.results['search_results']}\n\n"
                    f"Detailed Scraped Content : \n {st.session_state.results['scraped_content']}"
                )
                st.session_state.results["report"] = writer_chain.invoke({
                    "topic": st.session_state.topic, "research": research_combined
                })

            elif key == "critique":
                st.session_state.results["feedback"] = critic_chain.invoke({
                    "report": st.session_state.results["report"]
                })

        st.session_state.stage_idx += 1
        st.rerun()
    else:
        st.session_state.running = False
        st.session_state.done = True
        st.rerun()
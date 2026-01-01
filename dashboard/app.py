import streamlit as st
import json
import os
import time
import pandas as pd

st.set_page_config(page_title="Project A.L.T.E.R. - OMNI Dashboard", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        color: white;
    }
    .stMetric {
        background: rgba(255, 255, 255, 0.05);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
    }
    h1, h2, h3 {
        color: #00d2ff !important;
        text-shadow: 0 0 10px rgba(0, 210, 255, 0.5);
    }
    .stInfo {
        background: rgba(0, 210, 255, 0.1) !important;
        border: 1px solid #00d2ff !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🌌 OMNI Cognitive Mirror")
st.subheader("Autonomous Life-cycle & Tooling Evolutionary Reactor")

# Paths
base_dir = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.abspath(os.path.join(base_dir, "../agent_state.json"))

def load_state():
    if os.path.exists(state_path):
        with open(state_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return None

# Main Layout
state = load_state()

if state:
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Reactor Core", state.get("status", "UNKNOWN"))
    with col2:
        st.metric("Cognitive Cycles", state.get("cycle_count", 0))
    with col3:
        st.metric("Swarm Agents", "1 (Active)") # auditor, patcher integrated
    with col4:
        st.metric("Synthesized Tools", len(state.get("tools", [])))

    st.divider()

    st.info(f"🕸 **Hive Mind Status:** {state.get('hive_status', 'CONNECTED')}")

    c1, c2 = st.columns([1, 1])

    with c1:
        st.header("🛠 Tool Registry")
        tools = state.get("tools", [])
        if tools:
            for tool in tools:
                st.write(f"✅ `{tool}`")
        else:
            st.info("Searching for new capabilities...")

    with c2:
        st.header("💾 Autonomous Memory")
        memory = state.get("memory", {})
        if "current_research_focus" in memory:
            st.success(f"🔬 **Current R&D Focus:** {memory['current_research_focus']}")
        
        st.json(memory)

    st.divider()
    st.caption(f"Last heartbeat: {time.ctime(os.path.getmtime(state_path)) if os.path.exists(state_path) else 'N/A'} | System Capacity: 5000.00+")


else:
    st.warning("No agent state detected. Please start the A.L.T.E.R. reactor core (`python src/main.py`).")

# Auto-refresh
time.sleep(1)
st.rerun()

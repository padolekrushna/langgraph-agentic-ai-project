import streamlit as st

# Import agents
from agents.career_researcher import research_career
from agents.skill_gap_analyzer import analyze_skill_gap
from agents.resume_builder import build_resume_section
from agents.interview_coach import generate_interview_prep

st.title("🚀 AI Career Advisor")
st.markdown("Get advice from one or more AI agents.")

# User inputs (all in main view)
st.markdown("### 👤 Your Details")
role = st.text_input("🎯 Target Job Role", placeholder="e.g., Data Scientist")
location = st.text_input("📍 Preferred Location", placeholder="e.g., india")
skills = st.text_area("🛠️ Your Current Skills", placeholder="e.g., Python, SQL")
experience = st.text_area("💼 Work Experience", placeholder="e.g., 2 years in analytics")

# Multi-agent selection
st.markdown("### 🤖 Select Agents (choose one or more)")
agent_options = {
    "career_researcher": "🔍 Career Researcher",
    "skill_gap_analyzer": "📊 Skill Gap Analyzer",
    "resume_builder": "📄 Resume Builder",
    "interview_coach": "🎤 Interview Coach"
}
selected = st.multiselect(
    "Pick agents:",
    options=list(agent_options.keys()),
    format_func=lambda x: agent_options[x],
    default=["career_researcher"]  # optional default
)

# Get Advice button
if st.button("✨ Get Advice", type="primary"):
    if not role.strip():
        st.error("Please enter a job role.")
    elif not selected:
        st.warning("Please select at least one agent.")
    else:
        with st.spinner("AI agents are working..."):
            try:
                # Run each selected agent
                if "career_researcher" in selected:
                    result = research_career(role, location or "global")
                    st.subheader("🔍 Career Researcher")
                    st.write(result)
                
                if "skill_gap_analyzer" in selected:
                    result = analyze_skill_gap(role, skills or "none")
                    st.subheader("📊 Skill Gap Analyzer")
                    st.write(result)
                
                if "resume_builder" in selected:
                    result = build_resume_section(role, experience or "none", skills or "none")
                    st.subheader("📄 Resume Builder")
                    st.code(result, language="text")
                
                if "interview_coach" in selected:
                    result = generate_interview_prep(role)
                    st.subheader("🎤 Interview Coach")
                    st.write(result)
                    
            except Exception as e:
                st.error(f"Error: {str(e)}")

st.markdown("---")
st.caption("ℹ️ For guidance only. Not professional career advice.")
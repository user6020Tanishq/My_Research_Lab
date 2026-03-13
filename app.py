import streamlit as st
from my_research_lab.crew import MyResearchLab
from datetime import datetime
import os

# Page Config
st.set_page_config(page_title="AI Research Lab", page_icon="🔬", layout="wide")

st.title("🔬 Autonomous AI Research Lab")
st.markdown("Enter a topic below to let our AI agents research the internet and write a report for you.")

# Sidebar for configuration
with st.sidebar:
    st.header("Configuration")
    topic = st.text_input("Enter Research Topic:", placeholder="e.g. Quantum Computing in 2026")
    run_button = st.button("🚀 Start Research")

# Main Logic
if run_button:
    if not topic:
        st.error("Please enter a topic first!")
    else:
        with st.status("🤖 Agents at work...", expanded=True) as status:
            st.write("Initializing Researcher Agent...")
            
            inputs = {
                'topic': topic,
                'current_year': str(datetime.now().year)
            }
            
            try:
                # Kickoff the CrewAI process
                result = MyResearchLab().crew().kickoff(inputs=inputs)
                
                status.update(label="✅ Research Complete!", state="complete", expanded=False)
                
                st.subheader("📝 Final Report")
                st.markdown(result.raw)
                
                # Button to download the saved file
                if os.path.exists('report.md'):
                    with open("report.md", "rb") as file:
                        st.download_button(
                            label="📥 Download Markdown Report",
                            data=file,
                            file_name=f"{topic.replace(' ', '_')}_report.md",
                            mime="text/markdown"
                        )
            except Exception as e:
                st.error(f"An error occurred: {e}")

else:
    st.info("The agents are ready. Waiting for a topic to explore.")
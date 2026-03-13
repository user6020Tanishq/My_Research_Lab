#!/usr/bin/env python
import sys
import warnings
from datetime import datetime
from my_research_lab.crew import MyResearchLab

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    """
    Run the crew.
    """
    # Ask the user for a topic directly in the terminal
    user_topic = input("Enter the research topic you want to explore: ")
    # These inputs are injected into your YAML files where you see {topic}
    inputs = {
        'topic': user_topic,
        'current_year': str(datetime.now().year)
    }

    try:
        MyResearchLab().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

# Keep the other functions (train, replay, test) as they are 
# or just leave 'run' if you want to keep it ultra-short.
if __name__ == "__main__":
    run()
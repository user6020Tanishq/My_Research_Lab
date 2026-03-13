import os
from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool, FileWriterTool # 1. Add FileWriteTool
from dotenv import load_dotenv

load_dotenv()

@CrewBase
class MyResearchLab():
    """MyResearchLab crew"""

    search_tool = SerperDevTool()
    file_writer_tool = FileWriterTool() # 2. Initialize the tool

    groq_llm = LLM(
        model="groq/llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.7
    )

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'],
            llm=self.groq_llm,
            tools=[self.search_tool],
            verbose=True
        )

    @agent
    def reporter(self) -> Agent:
        return Agent(
            config=self.agents_config['reporter'],
            llm=self.groq_llm,
            tools=[self.file_writer_tool], # 3. Give tool to reporter
            verbose=True
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'],
        )

    @task
    def report_task(self) -> Task:
        return Task(
            config=self.tasks_config['report_task'],
            # The tool will now handle the writing based on the agent's decision
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
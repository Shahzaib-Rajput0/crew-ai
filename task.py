from crewai import Task
from agent import create_researcher_agent, create_analyst_agent


def create_research_task(agent, topic: str) -> Task:
    """Create a research task for the given agent."""
    return Task(
        description=f"Research and gather information about: {topic}",
        agent=agent,
        expected_output="A summary of findings with key points and sources.",
    )


def create_analysis_task(agent, context: str, previous_tasks: list = None) -> Task:
    """Create an analysis task for the given agent."""
    return Task(
        description=f"Analyze the following and provide insights:\n{context}",
        agent=agent,
        expected_output="Clear insights and recommendations.",
        context=previous_tasks or [],
    )

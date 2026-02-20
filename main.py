"""
CrewAI Demo - Run research and analysis with AI agents.

Usage:
    1. Set your OpenAI API key: set OPENAI_API_KEY=your-key
    2. Run: python main.py
"""

from crewai import Crew, Process
from agent import create_researcher_agent, create_analyst_agent
from task import create_research_task, create_analysis_task


def run_crew(topic: str = "artificial intelligence trends in 2025"):
    """Create agents, tasks, and run the crew."""
    # Create agents
    researcher = create_researcher_agent()
    analyst = create_analyst_agent()

    # Create tasks
    research_task = create_research_task(researcher, topic)
    analysis_task = create_analysis_task(
        analyst,
        context=f"Research findings about: {topic}",
        previous_tasks=[research_task],
    )

    # Create and run crew
    crew = Crew(
        agents=[researcher, analyst],
        tasks=[research_task, analysis_task],
        process=Process.sequential,
        verbose=2,
    )

    result = crew.kickoff()
    return result


if __name__ == "__main__":
    topic = input("Enter a topic to research (or press Enter for default): ").strip()
    if not topic:
        topic = "artificial intelligence trends in 2025"

    print(f"\nResearching: {topic}\n")
    result = run_crew(topic)
    print("\n--- Result ---")
    print(result)

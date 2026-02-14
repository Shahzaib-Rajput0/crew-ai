from crewai import Agent


def create_researcher_agent(tools: list = None) -> Agent:
    """Create a researcher agent."""
    return Agent(
        role="Researcher",
        goal="Find and compile accurate, relevant information on given topics.",
        backstory="You are an experienced researcher with a knack for uncovering key facts and sources.",
        verbose=True,
        allow_delegation=False,
        tools=tools or [],
    )


def create_analyst_agent(tools: list = None) -> Agent:
    """Create an analyst agent."""
    return Agent(
        role="Analyst",
        goal="Analyze information and provide clear, actionable insights.",
        backstory="You are a skilled analyst who excels at turning data into meaningful recommendations.",
        verbose=True,
        allow_delegation=False,
        tools=tools or [],
    )

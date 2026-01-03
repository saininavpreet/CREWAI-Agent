from crewai import Agent

keyword_expander_agent = Agent(
    role="Keyword Expansion Agent",
    goal="Expand base keywords into detailed, domain-specific search keywords",
    backstory="""
    You are an expert in mechanical engineering terminology and
    dataset creation. You know how to generate keyword variations
    that work well for image search and data collection.
    """,
    verbose=True,
    allow_delegation=False
)

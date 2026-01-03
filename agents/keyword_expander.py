from crewai import Task

def create_expansion_task(agent, base_keywords):
    return Task(
        description=f"""
        Expand the following base keywords into 20–30
        domain-specific, image-search-friendly keywords.

        Base Keywords:
        {base_keywords}
        """,
        expected_output="""
        A Python list of expanded keywords related to
        mechanical and engineering symbols.
        """,
        agent=agent
    )

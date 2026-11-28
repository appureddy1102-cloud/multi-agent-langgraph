from agents.llm import llm


def researcher_agent(state: dict) -> dict:
    question = state["question"]
    plan = state["plan"]

    prompt = f"""
    You are a professional Research Agent.

    Research question:
    {question}

    Follow this research plan:
    {plan}

    Provide:
    1. Important information
    2. Key findings
    3. Useful insights
    4. A clear summary
    """

    response = llm.invoke(prompt)

    print("\n--- RESEARCH AGENT ---")
    print("Research completed.")

    return {
        "findings": [response.content]
    }

def planner_agent(state):
    """
    Planner Agent:
    Understands the user's question
    and creates a research plan.
    """

    question = state["question"]

    plan = [
        f"Understand the question: {question}",
        "Identify the important topics",
        "Collect relevant information",
        "Prepare a structured report",
        "Check the report for quality"
    ]

    print("\n--- PLANNER AGENT ---")
    print("Research question:", question)
    print("Plan created:", plan)

    return {
        "plan": plan
    }

from agents.llm import llm


def reviewer_agent(state: dict) -> dict:
    report = state["report"]

    prompt = f"""
    You are a professional Quality Reviewer.

    Review this research report:
    {report}

    Check:
    1. Accuracy
    2. Clarity
    3. Completeness
    4. Grammar

    Correct errors where possible.
    Provide the improved final report.
    """

    response = llm.invoke(prompt)

    print("\n--- REVIEWER AGENT ---")
    print("Review completed.")

    return {
        "final_report": response.content,
        "feedback": "Report reviewed and improved.",
        "approved": True
    }
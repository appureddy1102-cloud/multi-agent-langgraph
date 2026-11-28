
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
    Return the complete improved report.
    """

    print("\n--- REVIEWER AGENT ---")

    response = llm.invoke(prompt)

    final_report = response.content

    # Keep the original report if the review response is empty.
    if not final_report or not final_report.strip():
        final_report = report
        feedback = "Original report retained because reviewer response was empty."
        approved = False
    else:
        feedback = "Report reviewed and improved."
        approved = True

    print("Review completed.")

    return {
        "final_report": final_report,
        "feedback": feedback,
        "approved": approved
    }

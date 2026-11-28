
from agents.llm import llm


def writer_agent(state: dict) -> dict:
    question = state["question"]
    findings = state["findings"]

    prompt = f"""
    You are a professional Content Writer.

    Research question:
    {question}

    Research findings:
    {findings}

    Create a clear, well-organized research report.
    Include:
    1. Introduction
    2. Important findings
    3. Benefits
    4. Challenges
    5. Conclusion

    Use simple language and meaningful headings.
    """

    response = llm.invoke(prompt)

    print("\n--- WRITER AGENT ---")
    print("Report created.")

    return {
        "report": response.content
    }

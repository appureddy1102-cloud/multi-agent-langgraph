from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from agents.planner import planner_agent
from agents.researcher import researcher_agent
from agents.writer import writer_agent
from agents.reviewer import reviewer_agent


class AgentState(TypedDict, total=False):
    question: str
    plan: list
    findings: list
    report: str
    final_report: str
    feedback: str
    approved: bool


workflow = StateGraph(AgentState)

workflow.add_node("planner", planner_agent)
workflow.add_node("researcher", researcher_agent)
workflow.add_node("writer", writer_agent)
workflow.add_node("reviewer", reviewer_agent)

workflow.add_edge(START, "planner")
workflow.add_edge("planner", "researcher")
workflow.add_edge("researcher", "writer")
workflow.add_edge("writer", "reviewer")
workflow.add_edge("reviewer", END)

app = workflow.compile()


def run_workflow(question: str):
    return app.invoke({"question": question})
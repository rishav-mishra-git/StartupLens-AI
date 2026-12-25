
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. Define shared state
class StartupState(TypedDict):
    startup_idea: str
    research_count: int
    research: str
    report: str


# 2. Research node
def market_research(state: StartupState):

    count = state["research_count"] + 1

    print(f"Performing research attempt {count}...")

    if count == 1:
        research = "Basic market information."
    else:
        research = "Market demand, competitors and licensing risks."

    return {
        "research_count": count,
        "research": research
    }


# 3. Decision function
def check_research(state: StartupState):

    if state["research_count"] < 2:
        print("Insufficient information.")
        return "retry"

    print("Research completed.")
    return "continue"


# 4. Report generation node
def generate_report(state: StartupState):

    print("Generating final report...")

    return {
        "report": f"""
Startup Idea: {state['startup_idea']}
Research Attempts: {state['research_count']}
Research: {state['research']}
"""
    }


# 5. Create graph
workflow = StateGraph(StartupState)

workflow.add_node("research", market_research)
workflow.add_node("report", generate_report)


# 6. Define edges
workflow.add_edge(START, "research")

workflow.add_conditional_edges(
    "research",
    check_research,
    {
        "retry": "research",
        "continue": "report"
    }
)

workflow.add_edge("report", END)


# 7. Compile graph
app = workflow.compile()


# 8. Execute workflow
result = app.invoke({
    "startup_idea": "Selling signed cricket jerseys",
    "research_count": 0,
    "research": "",
    "report": ""
})

print("\n===== FINAL REPORT =====")
print(result["report"])

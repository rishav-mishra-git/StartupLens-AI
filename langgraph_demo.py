
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. Define the shared state
class StartupState(TypedDict):
    startup_idea: str
    research: str
    analysis: str
    report: str


# 2. Market research node
def market_research(state: StartupState):

    print("Performing market research...")

    return {
        "research": "Potential demand among cricket fans."
    }


# 3. Business analysis node
def business_analysis(state: StartupState):

    print("Analysing market research...")

    return {
        "analysis": state["research"] +
        " Licensing and competition require investigation."
    }


# 4. Report generation node
def generate_report(state: StartupState):

    print("Generating final report...")

    return {
        "report": f"""
Startup Idea: {state['startup_idea']}

Research: {state['research']}

Analysis: {state['analysis']}
"""
    }


# 5. Create the graph
workflow = StateGraph(StartupState)


# 6. Add nodes
workflow.add_node("research", market_research)
workflow.add_node("analysis", business_analysis)
workflow.add_node("report", generate_report)


# 7. Connect nodes using edges
workflow.add_edge(START, "research")
workflow.add_edge("research", "analysis")
workflow.add_edge("analysis", "report")
workflow.add_edge("report", END)


# 8. Compile the graph
app = workflow.compile()


# 9. Execute the graph
result = app.invoke({
    "startup_idea": "Selling signed cricket jerseys",
    "research": "",
    "analysis": "",
    "report": ""
})


# 10. Display the final report
print("\n===== FINAL REPORT =====")
print(result["report"])

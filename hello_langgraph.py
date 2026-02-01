"""
Hello World example for LangGraph.

Demonstrates a simple stateful graph that greets a user by name,
using nodes and conditional edges — no LLM API key required.
"""

from typing import TypedDict

from langgraph.graph import END, StateGraph


# -- State ------------------------------------------------------------------

class GreetingState(TypedDict):
    name: str
    greeting: str
    excited: bool


# -- Node functions ---------------------------------------------------------

def greet(state: GreetingState) -> dict:
    """Produce a greeting based on the name in state."""
    name = state["name"]
    return {"greeting": f"Hello, {name}! Welcome to LangGraph."}


def add_excitement(state: GreetingState) -> dict:
    """Add excitement to the greeting."""
    return {"greeting": state["greeting"].rstrip(".") + "!!!"}


# -- Routing ----------------------------------------------------------------

def should_excite(state: GreetingState) -> str:
    """Route to excitement node or straight to END."""
    if state.get("excited", False):
        return "add_excitement"
    return END


# -- Graph construction -----------------------------------------------------

def build_graph() -> StateGraph:
    """Build and compile the greeting graph."""
    builder = StateGraph(GreetingState)

    builder.add_node("greet", greet)
    builder.add_node("add_excitement", add_excitement)

    builder.set_entry_point("greet")
    builder.add_conditional_edges("greet", should_excite)
    builder.add_edge("add_excitement", END)

    return builder.compile()


# -- Main -------------------------------------------------------------------

def main() -> None:
    graph = build_graph()

    # Run 1: calm greeting
    result = graph.invoke({"name": "World", "excited": False})
    print(result["greeting"])

    # Run 2: excited greeting
    result = graph.invoke({"name": "LangGraph", "excited": True})
    print(result["greeting"])


if __name__ == "__main__":
    main()

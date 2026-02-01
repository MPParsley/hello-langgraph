"""Tests for the hello_langgraph module."""

from hello_langgraph import build_graph


def test_calm_greeting():
    graph = build_graph()
    result = graph.invoke({"name": "World", "excited": False})
    assert result["greeting"] == "Hello, World! Welcome to LangGraph."


def test_excited_greeting():
    graph = build_graph()
    result = graph.invoke({"name": "LangGraph", "excited": True})
    assert result["greeting"] == "Hello, LangGraph! Welcome to LangGraph!!!"


def test_default_not_excited():
    graph = build_graph()
    result = graph.invoke({"name": "User", "excited": False})
    assert "!!!" not in result["greeting"]

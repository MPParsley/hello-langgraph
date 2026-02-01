# Hello LangGraph

A minimal [LangGraph](https://langchain-ai.github.io/langgraph/) example that builds a stateful greeting graph with conditional edges — no LLM API key required.

## What it demonstrates

- Defining graph state with `TypedDict`
- Adding nodes (pure Python functions) to a `StateGraph`
- Using conditional edges for branching logic
- Compiling and invoking the graph

## Run locally

```bash
pip install -r requirements.txt
python hello_langgraph.py
```

Expected output:

```
Hello, World! Welcome to LangGraph.
Hello, LangGraph! Welcome to LangGraph!!!
```

## Run tests

```bash
pip install pytest
pytest test_hello_langgraph.py -v
```

## CI

The GitHub Actions workflow (`.github/workflows/hello-langgraph.yml`) runs the demo script and tests on every push and pull request.

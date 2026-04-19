# SubGraphs - LangGraph Practical Implementation

## Overview
This project demonstrates the **subgraph concept** in LangGraph, showing how to compose smaller graph workflows into a larger parent graph.

## What are SubGraphs?

SubGraphs allow you to:
- **Modularize workflows** - Break complex processes into reusable components
- **Nest graphs** - Embed one compiled graph as a node within another graph
- **Improve maintainability** - Keep code organized and easier to understand
- **Reuse logic** - Use the same subgraph in multiple places

## Project Structure

### `subgraph_type1.py`
The **recommended approach** - demonstrates proper subgraph composition:
- Compiles the subgraph once
- Invokes it inside a parent node function with actual data
- Proper state management between subgraph and parent graph

### `subgraph_type2.py`
Initial implementation showing common subgraph patterns and fixes.

## Architecture

```
Parent Graph
  ├─ Chat Node (LLM generates brief)
  └─ SubGraph Node
      └─ Translation SubGraph
          └─ Translation Node (translates to Telugu)
```

**Flow:**
1. Chat node generates a brief description
2. Subgraph node invokes the translation subgraph
3. Translation subgraph translates the output to Telugu
4. Final result is printed

## How to Run

```bash
# Activate virtual environment
.venv\Scripts\Activate.ps1

# Run the example
python subgraph_type1.py
```

## Key Concepts

- **StateGraph**: Defines the graph structure and state type
- **Nodes**: Individual tasks/functions in the graph
- **Edges**: Connections between nodes (START, END, or between nodes)
- **Compile**: Prepares the graph for execution
- **Invoke**: Executes the compiled graph with input state

## Requirements

- langchain
- langgraph
- langchain-openai
- dotenv

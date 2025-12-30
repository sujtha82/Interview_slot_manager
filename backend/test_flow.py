# backend/test_flow.py

from langgraph_workflow import graph

# Simulate a simple flow
state = {"candidate": "Alice", "slot_time": "10:00 AM", "response": ""}
graph.run(state)

print(state["response"])
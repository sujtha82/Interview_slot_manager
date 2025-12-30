# backend/langgraph_workflow.py
from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from slots import get_available_slots, book_slot
from mcp import MCPContextManager
from llm import LLM

# ---------------- Schema ----------------
class SlotState(TypedDict):
    candidate: str
    slot_time: str
    response: str

# ---------------- MCP + LLM ----------------
mcp = MCPContextManager()
llm = LLM()

# Register slot tools
mcp.register_tool("get_slots", get_available_slots)
mcp.register_tool("book_slot", book_slot)

# ---------------- Graph ----------------
graph = StateGraph(SlotState)

# ---------------- Nodes ----------------

# Greet user
def greet_user(state: SlotState):
    prompt = "You are a helpful assistant. Greet the user politely."
    context = mcp.retrieve_similar("greet")
    llm_response = llm.generate(f"{context}\n{prompt}")
    state["response"] = llm_response
    mcp.add(llm_response)
    return state

graph.add_node("greet_user", greet_user)

# View available slots
def view_slots(state: SlotState):
    available = mcp.call_tool("get_slots")
    slots_str = ", ".join([s["time"] for s in available]) if available else "No slots available."
    prompt = f"User wants to view available slots. Available: {slots_str}"
    context = mcp.retrieve_similar("view slots")
    llm_response = llm.generate(f"{context}\n{prompt}")
    state["response"] = llm_response
    mcp.add(llm_response)
    return state

graph.add_node("view_slots", view_slots)

# Book a slot
def book_slots_node(state: SlotState):
    candidate = state.get("candidate")
    slot_time = state.get("slot_time")
    success = mcp.call_tool("book_slot", candidate, slot_time)
    msg = f"✅ Slot {slot_time} booked for {candidate}." if success else f"❌ Slot {slot_time} unavailable."
    prompt = f"User {candidate} tried to book slot {slot_time}. Result: {msg}"
    context = mcp.retrieve_similar(f"book slot {slot_time}")
    llm_response = llm.generate(f"{context}\n{prompt}")
    state["response"] = llm_response
    mcp.add(f"{candidate} tried to book {slot_time}. Result: {msg}")
    return state

graph.add_node("book_slots", book_slots_node)

# End node
def end_node(state: SlotState):
    prompt = "End the conversation politely."
    context = mcp.retrieve_similar("end")
    llm_response = llm.generate(f"{context}\n{prompt}")
    state["response"] = llm_response
    mcp.add(llm_response)
    return state

graph.add_node("end", end_node)

# ---------------- Workflow ----------------
graph.add_edge(START, "greet_user")
graph.add_edge("greet_user", "view_slots")
graph.add_edge("view_slots", "book_slots")
graph.add_edge("book_slots", "end")

# Compile the graph
app = graph.compile()
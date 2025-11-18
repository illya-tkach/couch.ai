import json
from typing import TypedDict, Annotated, Sequence
import operator
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolExecutor

from app.agents.researcher import get_researcher_agent, consult_guidelines
from app.agents.coach import get_coach_agent
from app.agents.nutritionist import get_nutritionist_agent
from app.agents.critic import get_critic_agent
from app.agents.tools import (
    calculate_1rm, calculate_target_heart_rate, calculate_bmi, 
    search_food_database, calculate_bmr
)

# Define State
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    sender: str

# Setup Tools
tools = [
    consult_guidelines, 
    calculate_1rm, calculate_target_heart_rate, calculate_bmi,
    search_food_database, calculate_bmr
]
tool_executor = ToolExecutor(tools)

# Define Nodes
def run_agent(agent, state, name):
    messages = state['messages']
    result = agent.invoke({"messages": messages})
    return {"messages": [result], "sender": name}

async def dr_science_node(state):
    agent = get_researcher_agent()
    return run_agent(agent, state, "Dr. Science")

async def coach_node(state):
    agent = get_coach_agent()
    return run_agent(agent, state, "Coach Carter")

async def nutritionist_node(state):
    agent = get_nutritionist_agent()
    return run_agent(agent, state, "Nutritionist")

async def critic_node(state):
    agent = get_critic_agent()
    return run_agent(agent, state, "Critic")

def tool_node(state):
    """Executes tools requested by the last message"""
    messages = state['messages']
    last_message = messages[-1]
    
    # This simple tool node implementation assumes the last message is an AI message with tool calls
    # In a real production system, we'd handle multiple tool calls more robustly
    if not hasattr(last_message, 'tool_calls') or not last_message.tool_calls:
        return {"messages": []}
        
    outputs = []
    for tool_call in last_message.tool_calls:
        action = ToolExecutor(tools).invoke(tool_call)
        outputs.append(
            ToolMessage(
                content=str(action), 
                name=tool_call['name'], 
                tool_call_id=tool_call['id']
            )
        )
    return {"messages": outputs}

# Edge Logic
def router(state):
    messages = state['messages']
    last_message = messages[-1]
    
    if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
        return "call_tool"
    
    # If coming from Critic
    if state['sender'] == "Critic":
        if "APPROVED" in last_message.content:
            return "end"
        else:
            return "continue_coach" # Loop back to fix
            
    return "continue"

# Build Graph
workflow = StateGraph(AgentState)

workflow.add_node("Dr. Science", dr_science_node)
workflow.add_node("Coach Carter", coach_node)
workflow.add_node("Nutritionist", nutritionist_node)
workflow.add_node("Critic", critic_node)
workflow.add_node("Tools", tool_node)

# Orchestration Flow
workflow.set_entry_point("Dr. Science")

# Dr Science -> Tools or Coach
workflow.add_conditional_edges(
    "Dr. Science",
    router,
    {
        "call_tool": "Tools",
        "continue": "Coach Carter",
        "continue_coach": "Coach Carter", 
        "end": END
    }
)

# Coach -> Tools or Nutritionist
workflow.add_conditional_edges(
    "Coach Carter",
    router,
    {
        "call_tool": "Tools",
        "continue": "Nutritionist",
        "continue_coach": "Coach Carter", # Shouldn't happen
        "end": END
    }
)

# Nutritionist -> Tools or Critic
workflow.add_conditional_edges(
    "Nutritionist",
    router,
    {
        "call_tool": "Tools",
        "continue": "Critic",
        "continue_coach": "Coach Carter",
        "end": END
    }
)

# Critic -> End or Coach (loop)
workflow.add_conditional_edges(
    "Critic",
    router,
    {
        "call_tool": "Tools", # Critic doesn't use tools usually but good to have
        "continue": "Coach Carter", # Should not happen
        "continue_coach": "Coach Carter", # Loop back
        "end": END
    }
)

# Tools -> Back to sender
def tool_router(state):
    sender = state['sender']
    return sender

workflow.add_conditional_edges(
    "Tools",
    tool_router,
    {
        "Dr. Science": "Dr. Science",
        "Coach Carter": "Coach Carter",
        "Nutritionist": "Nutritionist",
        "Critic": "Critic"
    }
)

app_graph = workflow.compile()


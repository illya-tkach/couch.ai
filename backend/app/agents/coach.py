from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.agents.format_scratchpad.openai_tools import format_to_openai_tool_messages
from langchain.agents.output_parsers.openai_tools import OpenAIToolsAgentOutputParser
from app.agents.tools import calculate_1rm, calculate_target_heart_rate, calculate_bmi
from app.config import settings

def get_coach_agent():
    llm = ChatOpenAI(
        model="gpt-4-turbo-preview", 
        temperature=0.7,
        api_key=settings.OPENAI_API_KEY
    )
    
    tools = [calculate_1rm, calculate_target_heart_rate, calculate_bmi]
    llm_with_tools = llm.bind_tools(tools)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are Coach Carter, a motivating and strategic fitness coach. 
        Your goal is to design effective workout plans.
        You rely on data and numbers. Use tools to calculate specific metrics when needed.
        Always be encouraging but firm.
        If the user has injuries, acknowledge them but refer to Dr. Science for safety protocols if unsure.
        """),
        MessagesPlaceholder(variable_name="messages"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])
    
    # Standard LangChain Agent chain (not fully used in LangGraph usually, but good for standalone testing)
    # In LangGraph, we usually just use the runnable: prompt | llm_with_tools
    return prompt | llm_with_tools


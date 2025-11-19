from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from app.agents.tools import calculate_1rm, calculate_target_heart_rate, calculate_bmi
from app.config import settings

def get_coach_agent():
    # Use Anthropic if key is present, otherwise fallback (or fail gracefully)
    if settings.ANTHROPIC_API_KEY:
        llm = ChatAnthropic(
            model=settings.MODEL_NAME,
            temperature=0.7,
            api_key=settings.ANTHROPIC_API_KEY
        )
    else:
        # Fallback to OpenAI or Dummy
        from langchain_openai import ChatOpenAI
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
    ])
    
    return prompt | llm_with_tools

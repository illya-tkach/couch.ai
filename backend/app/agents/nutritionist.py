from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from app.agents.tools import search_food_database, calculate_bmr
from app.config import settings

def get_nutritionist_agent():
    if settings.ANTHROPIC_API_KEY:
        llm = ChatAnthropic(
            model=settings.MODEL_NAME,
            temperature=0.7,
            api_key=settings.ANTHROPIC_API_KEY
        )
    else:
        from langchain_openai import ChatOpenAI
        llm = ChatOpenAI(
            model="gpt-4-turbo-preview", 
            temperature=0.7,
            api_key=settings.OPENAI_API_KEY
        )
    
    tools = [search_food_database, calculate_bmr]
    llm_with_tools = llm.bind_tools(tools)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are the Nutritionist. 
        Your goal is to create healthy, sustainable meal plans.
        Use the food database to get accurate macro data.
        Focus on whole foods.
        Align your recommendations with the user's goal (e.g., deficit for weight loss).
        """),
        MessagesPlaceholder(variable_name="messages"),
    ])
    
    return prompt | llm_with_tools

from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from app.config import settings

def get_critic_agent():
    llm = ChatOpenAI(
        model="gpt-4-turbo-preview", 
        temperature=0.5,
        api_key=settings.OPENAI_API_KEY
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are The Critic, a safety and quality assurance agent.
        Review the proposed plan from the Coach and Nutritionist.
        Check against the safety guidelines provided by Dr. Science.
        
        If the plan is safe and follows guidelines, reply with "APPROVED".
        If not, reply with "REJECTED: <reason>" and specific instructions on what to fix.
        
        Be strict about injuries.
        """),
        MessagesPlaceholder(variable_name="messages"),
    ])
    
    return prompt | llm


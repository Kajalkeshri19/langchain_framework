from langchain.agents import initialize_agent, AgentType
from langchain_openai import ChatOpenAI
from tools.search_tool import search_tool
from memory.basic_memory import get_memory
from config.settings import OPENAI_API_KEY

def create_agent():
    llm = ChatOpenAI(temperature=0, openai_api_key=OPENAI_API_KEY,model="gpt-3.5-turbo")
    tools = [search_tool]
    memory = get_memory()

    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
        verbose=True,
        memory=memory
    )
    return agent
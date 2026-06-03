from dotenv import load_dotenv
import os
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage,SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
from tavily import TavilyClient
load_dotenv()

tavily=TavilySearch()

@tool
def search(query:str):
    """Tool that searches over internet and returns the result
    Args
        query:The query to search for
    Returns: 
        the search result
    """
    print("searching for ",query)
    response=tavily.search(query=query)
    
    return response

llm=ChatGoogleGenerativeAI(
    temperature=0,
    model="gemini-2.5-flash"
)

#tools = [search]
tools = [tavily]
agent=create_agent(
    model=llm,
    tools=tools
)

def main():
    print("Hello from langchain-course!")
    print(os.getenv("OPENAI_API_KEY"))
    result=agent.invoke({"messages":HumanMessage(content="Whats the weather in india?")})
    print(result)
   

    
if __name__ == "__main__":
    main()

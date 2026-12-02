from dotenv import load_dotenv
load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch




llm= ChatOllama(
    model="llama3.2:latest",
    temperature=0.7,
)

tools = [TavilySearch()]
agent = create_agent(llm, tools)

def main():
    print("Hello from search-agent!")
    result = agent.invoke({"messages":HumanMessage(content="List the AI Engineer opportunities for the freshers listed on Linkedin today in Bengaluru Area , with there complete details.")})
    print(f"Agent Result: {result}")
if __name__ == "__main__":
    main()

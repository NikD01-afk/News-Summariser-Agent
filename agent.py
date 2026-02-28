import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langgraph.prebuilt import create_react_agent
from langchain.tools import tool
from tools import get_bbc_news, get_today_date

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def create_agent():
    if not OPENAI_API_KEY:
        print("No openAI API key found.")
        return None
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7, api_key=OPENAI_API_KEY)
    tools = [
        tool(get_bbc_news, return_direct=True),
        tool(get_today_date, return_direct=True)
    ]
    agent = create_react_agent(llm=llm, tools=tools)
    return agent
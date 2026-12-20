import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
from langchain.agents import AgentExecutor, create_react_agent
from langchain import hub

# Load keys from .env (see .env.example for the required variables)
load_dotenv()

os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_ENDPOINT"] = "https://api.smith.langchain.com"

for var in ("LANGCHAIN_API_KEY", "GOOGLE_API_KEY", "TAVILY_API_KEY"):
    if not os.getenv(var):
        raise ValueError(f"{var} must be set in the .env file")

# Initialize the Tavily search tool
tools = [TavilySearch(max_results=1)]

# Initialize the Google Generative AI model
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash-latest", temperature=0)

prompt = hub.pull("hwchase17/react")
agent = create_react_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# Now invoke your agent
agent_executor.invoke({
    "input": "what is the current weather in Delhi?"
})

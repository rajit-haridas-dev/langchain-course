from google import genai
from langsmith import wrappers


from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

import json
import os
from importlib import import_module

# # Initialize the Tavily client for search functionality
# from tavily import TavilyClient
# tavily = TavilyClient()

from langchain_tavily import TavilySearch

# Load environment variables from a .env file
try:
    ChatGoogleGenerativeAI = import_module("langchain_google_genai").ChatGoogleGenerativeAI
except ModuleNotFoundError as exc:
    raise ModuleNotFoundError(
        "Install the integration with `python -m pip install langchain-google-genai`."
    ) from exc

# # Define a search tool that can be used by the agent
# @tool
# def search(query: str) -> str:
#     """
#     Tool that searches over the internet
#     Args:
#         query: The query to search for.

#     Returns:
#         The search result.
# #     """

#     print(f"Searching for: {query}")
#     return json.dumps(tavily.search(query=query))

# Initialize the Google Generative AI LLM instance
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.environ["GEMINI_API_KEY"],
)

# Define the tools that the agent can use and create the agent instance
tavily_search = TavilySearch(max_results=5)
tools = [tavily_search]

# Create the agent instance with the defined tools and LLM
agent = create_agent(
    model=llm,
    tools=tools,
)

# # Define the main function that will be executed when the script runs
def main():
    print("Hello from exercise-002!")

# genai.Client() reads GOOGLE_API_KEY / GEMINI_API_KEY from the environment
    gemini_client = genai.Client()

    # Wrap the Gemini client to enable LangSmith tracing
    client = wrappers.wrap_gemini(
        gemini_client,
        tracing_extra={
            "tags": ["gemini", "python"],
            "metadata": {
                "integration": "google-genai",
            },
        },
    )

    result = agent.invoke({"messages": [HumanMessage(content="find top 5 restaurants in Bangalore")]})
    if not result:
        print("No results found.")
    else:
        print("success")

    # Make a traced Gemini call
    # response = client.models.generate_content(
    #     model="gemini-3.5-flash-lite",
    #     # contents= ["What is the weather in Paris?"],
    #     # contents= [agent.invoke({"messages":[HumanMessage(content="find top 3 highest paying langchain jobs in india")]})],

    #     contents= [result]
    # )
    # print(response)

# # Invoke the agent with a human message containing the query
#     result = agent.invoke({"messages":[HumanMessage(content="What is the weather in Bangalore?")]})
#     print(result)

# Entry point of the script
if __name__ == "__main__":
    main()

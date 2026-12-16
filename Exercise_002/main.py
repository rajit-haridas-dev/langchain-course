from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

import os
from importlib import import_module

# Load environment variables from a .env file
try:
    ChatGoogleGenerativeAI = import_module("langchain_google_genai").ChatGoogleGenerativeAI
except ModuleNotFoundError as exc:
    raise ModuleNotFoundError(
        "Install the integration with `python -m pip install langchain-google-genai`."
    ) from exc

# Define a search tool that can be used by the agent
@tool
def search(query: str) -> str:
    """
    Tool that searches over the internet
    Args:
        query: The query to search for.

    Returns:
        The search result.
    """

    print(f"Searching for: {query}")
    return "Tokyo weather is sunny!"

    # response = llm.invoke(query)
    # if isinstance(response.content, list):
    #     return "".join(
    #         block.get("text", "")
    #         for block in response.content
    #         if isinstance(block, dict)
    #     )
    # return response.content

# Initialize the Google Generative AI LLM instance
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.environ["GEMINI_API_KEY"],
)

# Define the tools that the agent can use and create the agent instance
tools = [search]

# Create the agent instance with the defined tools and LLM
agent = create_agent(
    model=llm,
    tools=tools,
)

# Define the main function that will be executed when the script runs
def main():
    print("Hello from exercise-002!")

# Invoke the agent with a human message containing the query
    result = agent.invoke({"messages":[HumanMessage(content="What is the weather in Tokyo?")]})
    print(result)


# response = llm.invoke(
#     "Explain SAP RAP in simple terms"
# )
 
# if isinstance(response.content, list):
#     text = "".join(
#         block.get("text", "")
#         for block in response.content
#         if isinstance(block, dict)
#     )
# else:
#     text = response.content

# print(text)

# Entry point of the script
if __name__ == "__main__":
    main()

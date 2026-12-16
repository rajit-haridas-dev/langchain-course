from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
import os
from importlib import import_module

try:
    ChatGoogleGenerativeAI = import_module("langchain_google_genai").ChatGoogleGenerativeAI
except ModuleNotFoundError as exc:
    raise ModuleNotFoundError(
        "Install the integration with `python -m pip install langchain-google-genai`."
    ) from exc

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.environ["GEMINI_API_KEY"],
)

def main():
    print("Hello from exercise-002!")

response = llm.invoke(
    "Explain SAP RAP in simple terms"
)

if isinstance(response.content, list):
    text = "".join(
        block.get("text", "")
        for block in response.content
        if isinstance(block, dict)
    )
else:
    text = response.content

print(text)


if __name__ == "__main__":
    main()

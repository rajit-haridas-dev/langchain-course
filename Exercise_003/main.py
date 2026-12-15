# from google import genai

# client = genai.Client()

# response = client.models.generate_content(
#     model="gemini-flash-latest",
#     contents="Explain how AI works in a few words",
# )

# print(response.text)

import os
from importlib import import_module
from dotenv import load_dotenv

try:
    ChatGoogleGenerativeAI = import_module("langchain_google_genai").ChatGoogleGenerativeAI
except ModuleNotFoundError as exc:
    raise ModuleNotFoundError(
        "Install the integration with `python -m pip install langchain-google-genai`."
    ) from exc

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.environ["GEMINI_API_KEY"],
)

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
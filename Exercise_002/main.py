from dotenv import load_dotenv  

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import Tool
from langchain.core.messages import HumanMessage

def main():
    print("Hello from exercise-002!")


if __name__ == "__main__":
    main()

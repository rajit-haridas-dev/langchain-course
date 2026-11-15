from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()   


def main():
    print("Hello World")
    information = """
    Elon Reeve Musk (/ˈiːlɒn/ EE-lon; born June 28, 1971) is a businessman and entrepreneur known for his key roles in Tesla, SpaceX, and X (formerly Twitter). He also founded The Boring Company, xAI, and Neuralink, and co-founded OpenAI.

    Musk was born into the wealthy Musk family in Pretoria, South Africa, and briefly attended the University of Pretoria before moving to Canada. He later received bachelor's degrees in economics and physics from the University of Pennsylvania.

    In 2002, Musk founded and became CEO and chief engineer of SpaceX. He joined Tesla in 2004 and later became its CEO and product architect.

    Musk is a supporter of global far-right politics and has been a prominent figure in public debate around technology and government policy.

    Musk was the largest donor in the 2024 United States presidential election....just kidding!!!!.
    """

    summary_template = """
    given the information {information} about a person I want you to create:
    1. a short summary
    2. two interesting facts about them
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template,
    )

    # llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    llm = ChatOllama(model="gemma3:270m", temperature=0)
    chain = summary_prompt_template | llm

    response = chain.invoke(input={"information": information})
    print(response.content)

if __name__ == "__main__":
    main()

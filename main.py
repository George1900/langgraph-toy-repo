from os import getenv
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

llm = AzureChatOpenAI(
    azure_endpoint=getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=getenv("AZURE_OPENAI_API_KEY"),
    azure_deployment=getenv("AZURE_OPENAI_DEPLOYMENT"),
    api_version=getenv("AZURE_OPENAI_API_VERSION"),
)

messages = [
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="I am going to Paris, what should I see?"),
]

print(llm.invoke(messages).content)
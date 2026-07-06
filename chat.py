from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI

load_dotenv()

llm=ChatMistralAI(
    model = "mistral-small-latest"
)

response = llm.invoke("Who are you")

print(response.content)
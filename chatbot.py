from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI

load_dotenv()

llm=ChatMistralAI(
    model="mistral-small-latest"
)

while True:
    question = input("You : ")
    # compare to the string 'exit' (not the undefined name exit)
    if question.lower().strip() == 'exit':
        break
    response = llm.invoke(question)
    print("AI :",response.content)

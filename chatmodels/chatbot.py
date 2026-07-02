#1
from dotenv import load_dotenv

load_dotenv()

# from langchain_mistralai import  ChatMistralAI

from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

# model = ChatMistralAI(model = "mistral-small-2506", tempeature=0.95)

model = init_chat_model("mistral-small-2506")

print ("Choose Your AI mode : ")
print("1 for Angry mode")
print("2 for Sad mode")
print("3 for Happy and Funny mode")

choice = int(input("Please tell your response : - "))

if choice == 1:
    mode = "You are an angry AI anget. You respond  aggressively and impatiently."
elif choice == 2:
    mode = "You are a very sad AI agent. You have to respond in a very sad way."
elif choice == 3:
    mode = "You are a very Happy and Energetic AI agent. You have respond in a very fun and loving way."   

messages = [
    SystemMessage(mode),
]

print("----------------Type 0 to exit the application----------")

while True:
    
    prompt = input("Tum : ")
    messages.append(HumanMessage(content=prompt))
    
    if prompt == '0':
        break
    
    responce = model.invoke(messages)
    messages.append(AIMessage(content=responce.content))
    
    print("Bot : ",responce.content)

print(messages)
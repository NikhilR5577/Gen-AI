#1
from dotenv import load_dotenv

load_dotenv()

# from langchain_mistralai import ChatMistralAI

# from langchain.chat_models import init_chat_model

# by modals:- alternate way of doing it 
# from langgchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

# model = init_chat_model("mistral-small-2506")

# alternate wawy of doing it by modals
# model = ChatOpenAI(model = "gpt-5")
# model =  ChatMistralAI(modal = "mistral-small-2506")

model = ChatGoogleGenerativeAI(model = "gemini-2.5-flash-lite",temperature = 0.95, max_tokens = 30)

# temperature :- 0-1 more the temperature more creativity
# max_tokens = limits of modals

response = model.invoke("write a poem about sea breeze on sea shore")

print(response.content)
#1
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
import os

# as the langchain call was not working so we used this way

from dotenv import load_dotenv
load_dotenv()
os.environ["HUGGINGFACEHUB_API_TOKEN"] = os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN", "")

llm = HuggingFaceEndpoint(
    repo_id ="deepseek-ai/DeepSeek-R1",
    temperature = 0.7,
    max_new_tokens = 100,
)

model = ChatHuggingFace(llm=llm)

response = model.invoke("Write a poem on perverts!")

print(response.content)
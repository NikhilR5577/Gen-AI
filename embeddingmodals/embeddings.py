#1
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from dotenv import load_dotenv

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(
    model = 'models/gemini-embedding-001',
)

texts = [
    "Hello this is Nikhil"
    "Hello Your Name is Devil ke beta"
    "Fuck off Dont Message Me"
]

vector = embeddings.embed_query("You are going to learn Gen AI")

print(vector)

print(f"Total Dimensions: {len(vector)}")
print(f"First 5 Vector Values: {vector[:5]}")
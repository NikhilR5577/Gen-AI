#1
from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name = "BAAI/bge-small-en-v1.5",
)

texts = [
    "Hello this is Nikhil",
    "Hello Your Name is Devil ke beta",
    "Fuck off Dont Message Me"
]

vector = embedding.embed_documents(texts)

print(vector)

print(f"Total Dimensions: {len(vector)}")
print(f"First 5 Vector Values: {vector[:5]}")
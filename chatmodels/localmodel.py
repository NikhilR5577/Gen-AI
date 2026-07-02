#1
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task = "text-generation",
    pipeline_kwargs=dict(
        max_new_tokens = 128,
        do_sample = False,
        repetition_penalty = 1.03,
    ),
)

chat_model = ChatHuggingFace(llm =llm)

response = chat_model.invoke("Write a poem on hentai !")

print(response.content)
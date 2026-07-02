#1
from dotenv import load_dotenv
#from pydantic import BaseModel
#from typing import List, Optional
#from langchain_core.output_parsers import PydanticOutputParserOutput

load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate

model = ChatMistralAI(model='mistral-small-2506')

#class Movie(BaseModel):
#    title:str
#    release_year:Optional[int]
#    genre: List[str]
#    director:str
#    cast:List[str]
#    rating: Optional[int]
#    summary: str

# parser = PydanticOutputParserOutput(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an intelligent information extraction system.

Your task is to extract useful structured information from the given movie or media paragraph.

Extract only information explicitly present in the text.
If information is missing, return "Not Mentioned".

Extract:
- Title
- Genre
- Director
- Main Characters
- Cast
- Themes
- Scientific Concepts
- Objective/Plot
- Emotional Elements
- Music/Background Score
- Overall Summary

Provide output in clean structured format.
"""
    ),

    (
        "human",
        """
Extract the information from this paragraph:

{paragraph}
"""
    )
])

para = input("Give your paragraph: ")

final_prompt = prompt.invoke({
    "paragraph": para
})

response = model.invoke(final_prompt)

print(response.content)
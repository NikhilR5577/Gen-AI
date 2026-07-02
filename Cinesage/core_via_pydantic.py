#1
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate

model = ChatMistralAI(model='mistral-small-2506')

class Movie(BaseModel):
    title:str
    release_year:Optional[int]
    genre: List[str]
    director:str
    cast:List[str]
    rating: Optional[int]
    summary: str

parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages([
    (
        'system',
        """
        Extract movie infromation from the paragraph.
        {format_instruction}
        """
    ),
    (
        'human',
        "{paragraph}"
    )
])

para = input("Give your paragraph: ")

final_prompt = prompt.invoke({
    
    "paragraph": para,
    
    'format_instruction' : parser.get_format_instructions()
})

response = model.invoke(final_prompt)

print(response.content)
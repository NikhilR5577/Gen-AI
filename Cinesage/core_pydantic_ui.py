#1
import streamlit as st
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import List, Optional

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI

# ---------------- LOAD ENV ---------------- #

load_dotenv()

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="CineParse AI",
    page_icon="🎬",
    layout="centered"
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>

html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

.main {
    background-color: #0E1117;
}

.title {
    text-align: center;
    font-size: 52px;
    font-weight: 700;
    color: white;
    margin-top: 10px;
}

.subtitle {
    text-align: center;
    color: #A0A3BD;
    font-size: 18px;
    margin-bottom: 35px;
}

.stTextArea textarea {
    background-color: #1B1F2A !important;
    color: white !important;
    border-radius: 18px !important;
    border: 1px solid #30363D !important;
    padding: 18px !important;
    font-size: 16px !important;
}

.stButton > button {
    width: 100%;
    height: 52px;
    border: none;
    border-radius: 14px;
    font-size: 18px;
    font-weight: bold;
    color: white;
    background: linear-gradient(90deg, #7F5AF0, #6246EA);
    transition: 0.3s ease;
}

.stButton > button:hover {
    transform: scale(1.02);
}

.result-box {
    background-color: #161B22;
    border: 1px solid #30363D;
    padding: 28px;
    border-radius: 20px;
    margin-top: 25px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- MODEL ---------------- #

model = ChatMistralAI(model='mistral-small-2506')

# ---------------- PYDANTIC MODEL ---------------- #

class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: str
    cast: List[str]
    rating: Optional[int]
    summary: str

# ---------------- PARSER ---------------- #

parser = PydanticOutputParser(pydantic_object=Movie)

# ---------------- PROMPT ---------------- #

prompt = ChatPromptTemplate.from_messages([

    (
        'system',

        """
Extract movie information from the paragraph.

{format_instruction}
"""
    ),

    (
        'human',

        "{paragraph}"
    )
])

# ---------------- HEADER ---------------- #

st.markdown(
    '<div class="title">🎬 CineParse AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Structured Movie Information Extraction using AI</div>',
    unsafe_allow_html=True
)

# ---------------- INPUT ---------------- #

st.markdown("### 📄 Enter Movie Paragraph")

paragraph = st.text_area(
    "",
    height=260,
    placeholder="""
Example:

Inception is a 2010 science fiction movie directed by Christopher Nolan...
"""
)

# ---------------- BUTTON ---------------- #

extract_button = st.button("✨ Extract Information")

# ---------------- RESPONSE ---------------- #

if extract_button:

    if paragraph.strip() == "":

        st.warning("⚠️ Please enter a paragraph.")

    else:

        with st.spinner("🔍 Extracting movie information..."):

            final_prompt = prompt.invoke({

                "paragraph": paragraph,

                "format_instruction": parser.get_format_instructions()
            })

            response = model.invoke(final_prompt)

            parsed_output = parser.parse(response.content)

        st.markdown(
            '<div class="result-box">',
            unsafe_allow_html=True
        )

        st.markdown("## 🎯 Extracted Information")

        st.json(parsed_output.dict())

        st.markdown(
            '</div>',
            unsafe_allow_html=True
        )
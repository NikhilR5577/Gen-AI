#1
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Movie Information Extractor",
    page_icon="🎬",
    layout="centered"
)

# ---------------- MODEL ---------------- #

model = ChatMistralAI(model='mistral-small-2506')

# ---------------- PROMPT ---------------- #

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

# ---------------- UI ---------------- #

st.title("🎬 Movie Information Extractor")

st.markdown(
    "Paste any movie or media paragraph below and extract structured information instantly."
)

paragraph = st.text_area(
    "Enter Paragraph",
    height=250,
    placeholder="Paste your movie paragraph here..."
)

extract_button = st.button("Extract Information")

# ---------------- RESPONSE ---------------- #

if extract_button:

    if paragraph.strip() == "":
        st.warning("Please enter a paragraph.")

    else:

        with st.spinner("Extracting information..."):

            final_prompt = prompt.invoke({
                "paragraph": paragraph
            })

            response = model.invoke(final_prompt)

        st.markdown("## Extracted Information")

        st.markdown(response.content)
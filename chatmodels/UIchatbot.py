#1
import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

# Load environment variables (Make sure MISTRAL_API_KEY is set in your .env file)
load_dotenv()

st.title("Happy AI Agent Chat")
st.write("---")

# 1. Initialize the LangChain Chat Model
# (Using cache_resource prevents Streamlit from re-initializing the model on every message click)
@st.cache_resource
def get_model():
    return init_chat_model("mistral-small-2506")

model = get_model()

# 2. Initialize the chat history in Streamlit session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="You are a happy AI agnet and reply every message in funny way")
    ]

# 3. Display the existing chat history (skipping the SystemMessage)
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# 4. Handle new user input
# st.chat_input replaces the console's input() function
if prompt := st.chat_input("Tum : "):
    
    # Display user message instantly in the UI
    with st.chat_message("user"):
        st.write(prompt)
        
    # Append user message to chat history
    st.session_state.messages.append(HumanMessage(content=prompt))
    
    # Generate response from Mistral
    with st.chat_message("assistant"):
        response = model.invoke(st.session_state.messages)
        st.write(response.content)
        
    # Append assistant response to chat history
    st.session_state.messages.append(AIMessage(content=response.content))
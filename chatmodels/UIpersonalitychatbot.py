#1
import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

# Load environment variables
load_dotenv()

st.title("Persona AI Chatbot")
st.write("---")

# 1. Initialize the LangChain Chat Model
@st.cache_resource
def get_model():
    return init_chat_model("mistral-small-2506")

model = get_model()

# 2. Setup State Variables
# We need to track if the user has picked a mode yet
if "mode_selected" not in st.session_state:
    st.session_state.mode_selected = False

# 3. Phase 1: Mode Selection Menu
if not st.session_state.mode_selected:
    st.subheader("Choose Your AI mode:")
    
    # Radio buttons replace your CLI print statements
    mode_choice = st.radio(
        "Select Persona:",
        ("Angry mode", "Sad mode", "Happy and Funny mode")
    )
    
    if st.button("Start Chat"):
        # Map the UI choice to the system prompts you wrote
        if mode_choice == "Angry mode":
            system_prompt = "You are an angry AI anget. You respond aggressively and impatiently."
        elif mode_choice == "Sad mode":
            system_prompt = "You are a very sad AI agent. You have to respond in a very sad way."
        elif mode_choice == "Happy and Funny mode": 
            system_prompt = "You are a very Happy and Energetic AI agent. You have respond in a very fun and loving way."
            
        # Initialize the messages list with the chosen persona
        st.session_state.messages = [SystemMessage(content=system_prompt)]
        
        # Mark mode as selected and rerun to hide this menu
        st.session_state.mode_selected = True
        st.rerun()

# 4. Phase 2: The Chat Interface
if st.session_state.mode_selected:
    
    # Display the chat history (skipping the hidden SystemMessage)
    for msg in st.session_state.messages:
        if isinstance(msg, HumanMessage):
            with st.chat_message("user"):
                st.write(msg.content)
        elif isinstance(msg, AIMessage):
            with st.chat_message("assistant"):
                st.write(msg.content)

    # Handle new user input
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
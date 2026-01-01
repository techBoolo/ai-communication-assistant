import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

# --- 1. Page Config & CSS ---
st.set_page_config(page_title="Professional AI Assistant", page_icon="✨", layout="centered")

st.markdown("""
    <style>
    /* Dark Mode Theme Overrides */
    .stApp {
        background-color: #0E1117;
        color: #E0E0E0;
    }
    
    /* Center the chat input */
    .stChatInputContainer {
        padding-bottom: 20px;
    }
    
    /* Message Bubble Styling */
    .stChatMessage {
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 10px;
    }
    
    /* Header styling */
    .main-header {
        font-family: 'Inter', sans-serif;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    </style>
    """, unsafe_allow_html=True)

st.markdown("<h1 class='main-header'>AI Communication Assistant</h1>", unsafe_allow_html=True)

# --- 2. Initialize Model & State ---
@st.cache_resource
def get_llm():
    return ChatOllama(model="llama3.1")

llm = get_llm()

if "messages" not in st.session_state:
    system_prompt = (
        "Act as a professional communications assistant that transforms "
        "rough user drafts into polished, clear, and grammatically perfect "
        "emails while strictly preserving the original intent and tone."
    )
    st.session_state.messages = [SystemMessage(content=system_prompt)]

# --- 3. Display Chat History ---
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(msg.content)

# --- 4. Chat Input & Logic ---
if prompt := st.chat_input("Paste your rough draft here..."):
    # Add user message
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate Response with Streaming
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        # Prepare history for the model
        # We pass the history as is (including system message)
        
        try:
            for chunk in llm.stream(st.session_state.messages):
                full_response += chunk.content
                message_placeholder.markdown(full_response + "▌")
            
            message_placeholder.markdown(full_response)
            # Save AI response
            st.session_state.messages.append(AIMessage(content=full_response))
        except Exception as e:
            st.error(f"Error connecting to Ollama: {e}")
            st.info("Check if Ollama is running (`ollama serve`) and the model `llama3.1` is downloaded.")

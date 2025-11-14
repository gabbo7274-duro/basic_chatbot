import streamlit as st
from utility import stream_ollama


USER_AVATAR = "😊"
BOT_AVATAR = "🤖"
OLLAMA_MODEL = "llama3:8b-instruct-q5_1"





# "http://localhost:11434/api/generate"

# Sidebar
with st.sidebar:
    st.title("Chatbot")
    st.image(r"C:\Users\GabrieleTreminio\Documents\Documents\its_advanced_t\01_ITS_Rizzoli_chatbot_interface\logo_its.png")
    st.caption("By gabri")
    if st.button("🗑️ Cancella chat"):
        st.session_state["chat_history"] = []
        st.rerun()


# Utility


if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

# Imposta modello di default (Ollama)
if "ollama_model" not in st.session_state:
    st.session_state["ollama_model"] = OLLAMA_MODEL

# ---- STREAMING con Ollama ----


st.title("Chatbot")

col1, col2 = st.columns(2)

prompt = st.chat_input("Ask me a question :)")

if prompt:
    st.session_state.chat_history.append({"role": "user", "content": prompt})
    
    for message in st.session_state.chat_history:
        with st.chat_message(name=message["role"]):
            st.markdown(message["content"])

    ai_container = st.chat_message("ai")
    with ai_container:
        with st.spinner("Sto pensando..."):
            response = ""
            response_box = st.empty()
            for chunk in stream_ollama(prompt, model = OLLAMA_MODEL):
                response += chunk
                response_box.markdown(response)

    st.session_state.chat_history.append({"role": "ai", "content": response})

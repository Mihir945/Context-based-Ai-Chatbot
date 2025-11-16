
import streamlit as st
import requests
import uuid

st.set_page_config(page_title="AI Agent Chatbot", layout="centered")

st.title("🤖 AI Agent Chatbot")
st.markdown("Chat with multiple models and optional web search!")

with st.sidebar:
    st.header("⚙️ Agent Configuration")
    model_provider = st.selectbox("Model Provider", ["Groq"])
    model_name = st.selectbox("Model Name", ["llama-3.1-8b-instant"])
    system_prompt = st.text_area(
        "System Prompt",
        value="Act as a personal smart AI assistant",
        height=100
    )
    allow_search = st.checkbox("Enable web search tool", value=False)

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for msg in st.session_state.chat_history:
    with st.chat_message("user" if msg["role"] == "user" else "assistant"):
        st.markdown(msg["content"])

user_query = st.chat_input("Type your query...")

if user_query:
    st.session_state.chat_history.append({"role": "user", "content": user_query})
    
    with st.chat_message("user"):
        st.markdown(user_query)

    payload = {
        "model_name": model_name,
        "model_provider": model_provider,
        "system_prompt": system_prompt,
        "messages": st.session_state.chat_history,
        "allow_search": allow_search,
        "session_id": st.session_state.session_id
    }

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                res = requests.post("http://localhost:9000/chat", json=payload)
                response = res.json()
                ai_reply = response.get("message") or str(response)
                st.markdown(ai_reply)
                st.session_state.chat_history.append({"role": "assistant", "content": ai_reply})

            except Exception as e:
                st.error(f"Error: {e}")

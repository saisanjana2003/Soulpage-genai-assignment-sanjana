import streamlit as st
import os
from dotenv import load_dotenv
from agent_manager import AgentManager

load_dotenv()

st.set_page_config(
    page_title="Conversational Knowledge Bot",
    page_icon="🤖",
    layout="centered"
)

def initialize_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "agent_manager" not in st.session_state:
        if not os.getenv("OPENAI_API_KEY"):
            st.error("⚠️ OpenAI API key not found. Please set OPENAI_API_KEY in your .env file.")
            st.stop()

        st.session_state.agent_manager = AgentManager()

def display_chat_messages():
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

def handle_user_input(user_input):
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = st.session_state.agent_manager.get_response(user_input)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})

def main():
    st.title("🤖 Conversational Knowledge Bot")
    st.markdown("""
    Ask me anything! I can search Wikipedia and the web to answer your questions,
    and I'll remember our conversation context for follow-up questions.
    """)

    initialize_session_state()

    with st.sidebar:
        st.header("Settings")
        st.markdown("""
        **Features:**
        - 💬 Conversation Memory
        - 📚 Wikipedia Search
        - 🔍 Web Search (DuckDuckGo)
        - 🧠 Context-Aware Responses
        """)

        if st.button("🗑️ Clear Conversation", type="secondary"):
            st.session_state.agent_manager.clear_conversation()
            st.session_state.messages = []
            st.rerun()

        st.divider()

        st.markdown("""
        **Sample Questions:**
        - Who is the CEO of OpenAI?
        - Where did he study?
        - What is the capital of France?
        - Tell me about quantum computing
        """)

    display_chat_messages()

    if prompt := st.chat_input("Ask me anything..."):
        handle_user_input(prompt)

if __name__ == "__main__":
    main()

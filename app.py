import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Configure the page
st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Initialize OpenAI
api_key = os.getenv("OPENAI_API_KEY")

st.title("🤖 My AI Chatbot")
st.caption("Your personal AI assistant. Ask me anything!")

if not api_key:
    st.error("API key not found. Please configure your .env file.")
    st.stop()

client = OpenAI(api_key=api_key)

# Store conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Type your message here...")

if prompt:
    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                client = OpenAI()

                response = client.responses.create(
                    model="gpt-6-luna",
                    instructions=(
                        "You are a friendly, intelligent AI assistant. "
                        "Give clear, helpful and easy-to-understand answers."
                    ),
                    input=st.session_state.messages,
                    store=False
                )

                answer = response.output_text
                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")

# Sidebar
with st.sidebar:
    st.header("Chat Settings")
    st.write("Welcome to your AI chatbot!")

    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("Built with Python and OpenAI")

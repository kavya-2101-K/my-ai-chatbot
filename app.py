
import streamlit as st
import os
from google import genai
from google.genai import types

st.set_page_config(page_title="My AI Chatbot", page_icon="🤖")

st.title("🤖 My AI Chatbot")
st.write("Ask me anything!")

# Get API key securely
api_key = os.getenv("GOOGLE_API_KEY")

try:
    api_key = st.secrets["GOOGLE_API_KEY"]
except Exception:
    pass

if not api_key:
    st.error("API key not found. Please configure GOOGLE_API_KEY.")
    st.stop()

client = genai.Client(api_key=api_key)

# Custom instructions
instruction = st.sidebar.text_area(
    "Custom Instructions",
    "You are a friendly AI tutor. Explain everything in simple English."
)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
question = st.chat_input("Type your question here...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    try:
        contents = [
            {
                "role": "user" if m["role"] == "user" else "model",
                "parts": [{"text": m["content"]}]
            }
            for m in st.session_state.messages
        ]

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=instruction,
                max_output_tokens=500
            )
        )

        answer = response.text

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        with st.chat_message("assistant"):
            st.write(answer)

    except Exception as e:
        st.error(f"Something went wrong: {e}")

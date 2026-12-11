
import streamlit as st
import os
import ast
import operator

# Safe Calculator Tool
def calculator(expression: str) -> str:
    """Calculate a basic arithmetic expression."""
    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
    }

    try:
        def calculate(node):
            if isinstance(node, ast.Expression):
                return calculate(node.body)
            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return node.value
            if isinstance(node, ast.BinOp) and type(node.op) in operations:
                return operations[type(node.op)](
                    calculate(node.left),
                    calculate(node.right)
                )
            raise ValueError("Invalid calculation")

        return calculate(ast.parse(expression, mode="eval"))
    except Exception:
        return "Invalid calculation"
from google import genai
from google.genai import types

st.set_page_config(page_title="My AI Chatbot", page_icon="🤖")

st.title("🤖 My AI Chatbot")
st.write("Ask me anything!")
# PDF Upload
st.sidebar.subheader("Upload PDF")

uploaded_file = st.sidebar.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

pdf_text = ""

if uploaded_file:
    from pypdf import PdfReader

    reader = PdfReader(uploaded_file)

    for page in reader.pages:
        text = page.extract_text()
        if text:
            pdf_text += text + "\n"

    st.sidebar.success("PDF uploaded successfully!")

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
        # Add PDF context to Gemini
        if pdf_text:
            contents[-1]["parts"][0]["text"] += (
                "\n\nAnswer using this PDF content. "
                "If the answer is not in the PDF, say so."
                "\n\nPDF Content:\n" + pdf_text
            )

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=instruction,
                max_output_tokens=500,
                tools=[calculator]
            )
        )

        answer = response.text or "I couldn't generate an answer. Please try again."

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        with st.chat_message("assistant"):
            st.write(answer)

    except Exception as e:
        st.error(f"Something went wrong: {e}")




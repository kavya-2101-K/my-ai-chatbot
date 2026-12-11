
🤖 My AI Chatbot – GenAI Capstone Project

Project Overview

My AI Chatbot is a Generative AI application built using Python, Streamlit, and Google Gemini.

It helps users ask questions, understand PDF documents, and perform calculations.

Features

- AI-powered question answering
- PDF upload and text extraction
- RAG-based PDF question answering
- Custom prompt instructions
- Calculator tool
- AI tool integration

Technologies Used

- Python
- Streamlit
- Google Gemini API
- PyPDF
- GitHub

How to Run Locally

1. Clone the repository.
2. Install dependencies:

"pip install -r requirements.txt"

3. Configure your Google Gemini API key in Streamlit secrets.
4. Run the application:

"streamlit run app.py"

Live Demo

https://my-ai-chatbot-6hghkqufp7sahmvp7nzpjc.streamlit.app/

GitHub Repository

https://github.com/kavya-2101-K/my-ai-chatbot

Project Type

Generative AI Capstone Project
## System Architecture

``` text
             USER
               |
               v
       STREAMLIT WEB APP
               |
       -------------------
       |                 |
       v                 v
   PDF UPLOAD        CHAT INPUT
       |                 |
       v                 v
   PDF TEXT          GEMINI API
   EXTRACTION            |
       |                 |
       v                 v
      RAG            AI RESPONSE
       |                 |
       -------------------
               |
               v
        CALCULATOR TOOL
               |
               v
         FINAL RESPONSE
```

## Project Outcome

Successfully developed a web-based Generative AI chatbot with PDF question answering and calculator functionality.

## Future Improvements

- Conversation memory
- More AI tools
- Improved document retrieval
- Advanced AI agent capabilities



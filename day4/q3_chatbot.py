
import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
OLLAMA_URL = "http://localhost:11434/api/chat"

GROQ_MODEL = "openai/gpt-oss-20b"
OLLAMA_MODEL = "llama3.2"

st.title("LLM Chat Application")

# Sidebar menu
choice = st.sidebar.radio(
    "Select LLM",
    ["Groq", "Ollama"]
)

# User question
question = st.text_input("Enter your question")

if st.button("Submit"):

    if question:

        if choice == "Groq":

            headers = {
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            }

            data = {
                "model": GROQ_MODEL,
                "messages": [
                    {"role": "user", "content": question}
                ]
            }

            response = requests.post(
                GROQ_URL,
                headers=headers,
                json=data
            )

            if response.status_code == 200:
                answer = response.json()["choices"][0]["message"]["content"]
                st.subheader("Groq Response")
                st.write(answer)
            else:
                st.error(response.text)

        else:

            data = {
                "model": OLLAMA_MODEL,
                "messages": [
                    {"role": "user", "content": question}
                ],
                "stream": False
            }

            response = requests.post(
                OLLAMA_URL,
                json=data
            )

            if response.status_code == 200:
                answer = response.json()["message"]["content"]
                st.subheader("Ollama Response")
                st.write(answer)
            else:
                st.error(response.text)

    else:
        st.warning("Please enter a question")

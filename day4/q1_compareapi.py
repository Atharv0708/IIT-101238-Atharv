
import requests
import os
import time
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

OLLAMA_URL = "http://localhost:11434/api/chat"

GROQ_MODEL = "openai/gpt-oss-20b"

OLLAMA_MODEL = "llama3.2"

prompt = input("Enter your question: ")

# Groq API
def groq_response(prompt):

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }

    start = time.perf_counter()

    response = requests.post(
        GROQ_URL,
        headers=headers,
        json=data,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    end = time.perf_counter()

    answer = result["choices"][0]["message"]["content"]

    return answer, end - start


# Ollama API
def ollama_response(prompt):

    data = {
        "model": OLLAMA_MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": False
    }

    start = time.perf_counter()

    response = requests.post(
        OLLAMA_URL,
        json=data,
        timeout=300
    )

    response.raise_for_status()

    result = response.json()

    end = time.perf_counter()

    answer = result["message"]["content"]

    return answer, end - start


# Compare both models
try:

    if not GROQ_API_KEY:
        raise ValueError("Groq API key not found in .env file")

    print("\nConnecting to Groq...")

    groq_answer, groq_time = groq_response(prompt)

    print("\nGROQ RESPONSE:")
    print(groq_answer)

    print("\nConnecting to Ollama...")

    ollama_answer, ollama_time = ollama_response(prompt)

    print("\nOLLAMA RESPONSE:")
    print(ollama_answer)

    print("\n----- SPEED COMPARISON -----")

    print(f"Groq Time: {groq_time:.2f} seconds")

    print(f"Ollama Time: {ollama_time:.2f} seconds")

    if groq_time < ollama_time:
        print("\nGroq is faster.")

    elif ollama_time < groq_time:
        print("\nOllama is faster.")

    else:
        print("\nBoth have similar response times.")

except requests.exceptions.ConnectionError:
    print("Connection error. Check your internet or Ollama server.")

except requests.exceptions.HTTPError as e:
    print("API error:", e)
    print(e.response.text)

except Exception as e:
    print("Error:", e)

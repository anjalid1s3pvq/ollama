import ollama
from utils import get_message_content

while True:
    prompt = input("You: ")
    if prompt.lower() == "exit":
        break

    response = ollama.chat(
        model="functiongemma",
        messages=[
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": prompt}
        ]
    )

    print("LLM:", get_message_content(response))
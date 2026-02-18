import ollama
from utils import get_message_content

text = (
    "I love the new smartphone release — the camera is amazing, "
    "but the battery life is disappointing and slow to charge."
)

prompt = (
    "Classify the sentiment of the text as `positive`, `negative`, or `neutral`. "
    "Provide a one-line reason and a confidence percentage."
)

response = ollama.chat(
    model="functiongemma",
    messages=[
        {"role": "system", "content": "You are a concise sentiment analysis assistant."},
        {"role": "user", "content": f"{prompt}\n\nText: {text}"}
    ]
)

print(get_message_content(response))

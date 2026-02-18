import ollama
from utils import get_message_content

prompt = (
    "Write a short, optimistic micro-story (5-7 sentences) about a robot "
    "learning to garden. Use vivid sensory detail and end with a hopeful line."
)

response = ollama.chat(
    model="functiongemma",
    messages=[
        {"role": "system", "content": "You are a creative fiction assistant focusing on concise, vivid prose."},
        {"role": "user", "content": prompt}
    ]
)

print(get_message_content(response))

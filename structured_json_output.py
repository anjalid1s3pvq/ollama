import ollama
import json

response = ollama.chat(
    model="functiongemma",
    messages=[
        {
            "role": "system",
            "content": (
                "You are an API that responds ONLY in valid JSON. "
                "No explanations."
            )
        },
        {
            "role": "user",
            "content": (
                "Explain supervised learning in JSON with keys: "
                "definition, example, advantages"
            )
        }
    ]
)

json_output = response["message"]["content"]
print(json.dumps(json.loads(json_output), indent=2))

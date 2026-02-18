import ollama

response = ollama.chat(
    model="functiongemma",
    messages=[
        {
            "role": "system",
            "content": (
                "You are a logical problem solver. "
                "Think step by step and explain your reasoning clearly."
            )
        },
        {
            "role": "user",
            "content": (
                "If a car travels 60 km in 1 hour, "
                "how far will it travel in 2.5 hours?"
            )
        }
    ]
)

print(response["message"]["content"])

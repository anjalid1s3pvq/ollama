import ollama

response = ollama.chat(
    model="functiongemma",
    messages=[
        {
            "role": "system",
            "content": (
                "You are a senior data scientist. "
                "Answer concisely, use bullet points, "
                "and give real-world examples."
            )
        },
        {
            "role": "user",
            "content": "How is deep learning used in healthcare?"
        }
    ]
)

print(response["message"]["content"])

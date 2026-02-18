import ollama

messages = [
    {"role": "system", "content": "You are a helpful AI tutor."}
]

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break

    messages.append({"role": "user", "content": user_input})

    response = ollama.chat(
        model="functiongemma",
        messages=messages
    )

    assistant_reply = response["message"]["content"]
    messages.append({"role": "assistant", "content": assistant_reply})

    print("AI:", assistant_reply)

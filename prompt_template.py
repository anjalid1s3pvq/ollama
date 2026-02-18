import ollama

def explain_topic(topic: str, level: str) -> str:
    system_prompt = (
        "You are an expert teacher. "
        f"Explain concepts at a {level} level with examples."
    )

    # Use the local small model `functiongemma` we pulled earlier.
    try:
        response = ollama.chat(
            model="functiongemma",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Explain {topic}"}
            ]
        )
    except Exception as e:
        raise RuntimeError(f"Error calling ollama.chat: {e}")

    # Response shape can vary; handle common patterns conservatively.
    if isinstance(response, dict):
        # new-style: {'message': {'content': '...'}}
        if "message" in response and isinstance(response["message"], dict):
            return response["message"].get("content", "")
        # fallback: {'choices': [{'message': {'content': '...'}}]}
        if "choices" in response and isinstance(response["choices"], list) and response["choices"]:
            msg = response["choices"][0].get("message") or response["choices"][0].get("content")
            if isinstance(msg, dict):
                return msg.get("content", "")
            return msg or ""

    # Last resort: stringify
    return str(response)


if __name__ == "__main__":
    print(explain_topic("Neural Networks", "beginner"))

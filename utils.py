def get_message_content(response):
    """Normalize common ollama.chat response shapes and return content string."""
    if isinstance(response, dict):
        if "message" in response and isinstance(response["message"], dict):
            return response["message"].get("content", "")
        if "choices" in response and isinstance(response["choices"], list) and response["choices"]:
            msg = response["choices"][0].get("message") or response["choices"][0].get("content")
            if isinstance(msg, dict):
                return msg.get("content", "")
            return msg or ""
    return str(response)

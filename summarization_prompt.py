import ollama
from utils import get_message_content

article = (
    "Deep learning has transformed image analysis in healthcare, enabling "
    "accurate detection of conditions from medical images. Recent work focuses "
    "on improving model interpretability, reducing dataset bias, and deploying "
    "lightweight models at the edge for faster inference."
)

prompt = (
    "Summarize the following short article in 3 concise bullet points, "
    "each 10 words or fewer."
)

response = ollama.chat(
    model="functiongemma",
    messages=[
        {"role": "system", "content": "You are a helpful summarization assistant. Return bullet points."},
        {"role": "user", "content": f"{prompt}\n\nArticle: {article}"}
    ]
)

print(get_message_content(response))

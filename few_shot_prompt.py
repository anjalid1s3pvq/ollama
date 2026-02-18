import re
import ollama
from utils import get_message_content

# Be explicit: require EXACT single-word label output to improve reliability.
prompt = (
    "You are a classification assistant. Below are examples.\n\n"
    "Text: 'The product arrived early and works well.' => positive\n"
    "Text: 'The instructions are unclear and support is slow.' => negative\n\n"
    "Now classify the following text. Respond with a SINGLE WORD ONLY: "
    "positive, negative, or neutral. Do not add any explanation.\n\n"
    "Text: 'Product arrived early'"
)

from collections import Counter

NUM_TRIES = 3
attempts = []

for i in range(NUM_TRIES):
    response = ollama.chat(
        model="functiongemma",
        messages=[
            {"role": "system", "content": "You are a classification assistant. Reply with exactly one word: positive, negative, or neutral."},
            {"role": "user", "content": prompt}
        ]
    )

    content = get_message_content(response)

    label_match = None
    if content:
        label_match = re.search(r"\b(positive|negative|neutral)\b", content, re.IGNORECASE)

    label = label_match.group(1).lower() if label_match else None
    attempts.append((content, label, response))

# Print metadata (response) separately from the assistant content
print("---- Response Metadata ----")
try:
    if isinstance(response, dict):
        meta = response.copy()
        if "message" in meta and isinstance(meta["message"], dict):
            meta["message"] = {k: v for k, v in meta["message"].items() if k != "content"}
        print(meta)
    else:
        print(response)
except Exception:
    print(response)

for idx, (content, label, response) in enumerate(attempts, start=1):
    print(f"\n---- Attempt {idx} ----")
    print("Raw assistant output:", content or "<empty>")
    print("Extracted label:", label or "<none>")

labels = [l for _, l, _ in attempts if l]
print("\n---- Summary ----")
if labels:
    majority = Counter(labels).most_common(1)[0][0]
    print("Majority label:", majority)
else:
    print("Could not extract any label from attempts.")
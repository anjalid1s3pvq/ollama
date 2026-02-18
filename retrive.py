import re
import ollama
from utils import get_message_content

# Simple documents collection
documents = [
    "RAG stands for Retrieval Augmented Generation; knowledge is retrieved before answering.",
    "LangChain is a framework to build LLM applications.",
    "FAISS is used for vector similarity search.",
    "Ollama allows running LLMs locally."
]


def simple_retriever(question: str, k: int = 2):
    """Very small keyword-based retriever to avoid external dependencies."""
    q_terms = re.findall(r"\w+", question.lower())
    scores = []
    for doc in documents:
        doc_terms = re.findall(r"\w+", doc.lower())
        score = sum(1 for t in q_terms if t in doc_terms)
        scores.append((score, doc))

    scores.sort(reverse=True, key=lambda x: x[0])
    top_docs = [d for s, d in scores if s > 0][:k]
    if len(top_docs) < k:
        # fill with highest-scoring docs even if score==0
        top_docs += [d for s, d in scores if d not in top_docs][: k - len(top_docs)]
    return top_docs


def rag_chain(question: str):
    docs = simple_retriever(question, k=2)
    context = "\n".join(docs)

    final_prompt = f"""
Use the context below to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""

    response = ollama.chat(
        model="functiongemma",
        messages=[
            {"role": "system", "content": "You are a helpful assistant that answers concisely using provided context."},
            {"role": "user", "content": final_prompt},
        ],
    )

    return get_message_content(response)


if __name__ == "__main__":
    response = rag_chain("What is RAG?")
    print("\nRAG Answer:\n", response)
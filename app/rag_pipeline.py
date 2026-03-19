import os
from dotenv import load_dotenv
from openai import OpenAI
from app.embeddings import get_embedding
from app.vector_store import search

load_dotenv()


def generate_answer(query):
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return "API key not configured."

    client = OpenAI(api_key=api_key)

    query_embedding = get_embedding(query)
    context_docs = search(query_embedding)

    if not context_docs:
        return "No relevant documents found."

    context = "\n".join(context_docs)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": f"{context}\n\nQuestion: {query}"}
        ]
    )

    return response.choices[0].message.content
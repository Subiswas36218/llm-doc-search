import faiss
import numpy as np

index = faiss.IndexFlatL2(384)
documents = []


def add_documents(embeddings, texts):
    index.add(np.array(embeddings))
    documents.extend(texts)


def ingest_documents(text_chunks, embedding_function):
    embeddings = [embedding_function(chunk) for chunk in text_chunks]
    add_documents(embeddings, text_chunks)


def search(query_embedding, k=3):
    if len(documents) == 0:
        return []

    D, I = index.search(np.array([query_embedding]), k)

    results = []
    for i in I[0]:
        if i < len(documents):
            results.append(documents[i])

    return results
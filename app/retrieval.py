import numpy as np
from app.embeddings import generate_embeddings
from app.vector_store import load_vector_store


def cosine_similarity(query_vector, vectors):
    dot_products = np.dot(vectors, query_vector)

    norms = (
        np.linalg.norm(vectors, axis=1)
        * np.linalg.norm(query_vector)
    )

    return dot_products / np.maximum(norms, 1e-10)


def retrieve_documents(query, top_k=3):
    vectors, chunks = load_vector_store()

    query_vector = generate_embeddings([query])[0]

    scores = cosine_similarity(query_vector, vectors)

    top_indices = np.argsort(scores)[::-1][:top_k]

    results = []

    for index in top_indices:
        results.append({
            "source": chunks[index]["source"],
            "section": chunks[index]["section"],
            "text": chunks[index]["text"],
            "score": float(scores[index])
        })

    return results
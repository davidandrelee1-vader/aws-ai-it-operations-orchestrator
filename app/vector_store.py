import json
import numpy as np
from pathlib import Path
from app.embeddings import generate_embeddings
from app.ingestion import load_documents, chunk_documents

STORE_PATH = Path(__file__).resolve().parent.parent / "vector_data"


def build_vector_store():
    documents = load_documents()
    chunks = chunk_documents(documents)

    if not chunks:
        raise ValueError("No document chunks found")

    texts = [chunk["text"] for chunk in chunks]

    embeddings = generate_embeddings(texts)
    vectors = np.asarray(embeddings, dtype=np.float32)

    STORE_PATH.mkdir(exist_ok=True)

    np.save(STORE_PATH / "embeddings.npy", vectors)

    with open(
        STORE_PATH / "metadata.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(chunks, file, indent=2)

    print("Documents loaded:", len(documents))
    print("Chunks stored:", len(chunks))
    print("Vector shape:", vectors.shape)

    return vectors, chunks


def load_vector_store():
    vectors = np.load(
        STORE_PATH / "embeddings.npy",
        allow_pickle=False
    )

    with open(
        STORE_PATH / "metadata.json",
        "r",
        encoding="utf-8"
    ) as file:
        chunks = json.load(file)

    if len(vectors) != len(chunks):
        raise ValueError("Vector and metadata counts do not match")

    return vectors, chunks


if __name__ == "__main__":
    build_vector_store()
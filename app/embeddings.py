from fastembed import TextEmbedding

MODEL_NAME = "BAAI/bge-small-en-v1.5"

model = None


def get_model():
    global model

    if model is None:
        model = TextEmbedding(model_name=MODEL_NAME)

    return model


def generate_embeddings(texts):
    embedding_model = get_model()

    embeddings = list(embedding_model.embed(texts))

    return embeddings
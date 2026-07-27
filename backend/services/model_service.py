from sentence_transformers import SentenceTransformer


model = SentenceTransformer(
    "BAAI/bge-m3"
)


def get_embedding_model():

    return model
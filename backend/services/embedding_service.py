import json
import os
import pickle

from sentence_transformers import SentenceTransformer


model = SentenceTransformer(
    "BAAI/bge-m3"
)



def create_embeddings(chunks_path):


    # -------------------------
    # Read chunks
    # -------------------------

    with open(
        chunks_path,
        encoding="utf-8"
    ) as f:

        data = json.load(f)



    chunks = data["chunks"]



    texts = []

    for chunk in chunks:
        texts.append(
            chunk["text"]
        )



    # -------------------------
    # Generate embeddings
    # -------------------------

    embeddings = model.encode(
        texts,
        normalize_embeddings=True
    )



    # -------------------------
    # Save embeddings
    # -------------------------

    os.makedirs(
        "data/embeddings",
        exist_ok=True
    )



    video_id = data["video_id"]


    embedding_path = (
        f"data/embeddings/{video_id}_embeddings.pkl"
    )



    with open(
        embedding_path,
        "wb"
    ) as f:

        pickle.dump(
            {
                "video_id": video_id,
                "embeddings": embeddings,
                "chunks": chunks
            },
            f
        )



    return embedding_path
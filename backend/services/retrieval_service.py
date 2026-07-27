import faiss
import json
import numpy as np

from services.model_service import get_embedding_model




# Load FAISS index and metadata
def load_vector_store(video_id):


    index_path = (
        f"data/vector_store/{video_id}.index"
    )


    metadata_path = (
        f"data/vector_store/{video_id}_metadata.json"
    )


    index = faiss.read_index(
        index_path
    )


    with open(
        metadata_path,
        encoding="utf-8"
    ) as f:

        metadata_data = json.load(f)



    metadata = metadata_data["chunks"]


    return index, metadata





# Search relevant chunks
def search_similar_chunks(
    video_id,
    query,
    top_k=5,
    threshold=0.5
):


    # Load FAISS vector store

    index, metadata = load_vector_store(
        video_id
    )



    # Get BGE-M3 model

    model = get_embedding_model()



    # Convert question into embedding

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    )



    query_embedding = np.array(
        query_embedding,
        dtype="float32"
    )



    # Cosine similarity search
    # (IndexFlatIP + normalized vectors)

    distances, indices = index.search(
        query_embedding,
        top_k
    )



    results = []



    for distance, idx in zip(
        distances[0],
        indices[0]
    ):


        # No result

        if idx == -1:
            continue



        # Similarity threshold

        if distance < threshold:
            continue



        results.append(
            {
                "score": float(distance),
                **metadata[idx]
            }
        )



    return results
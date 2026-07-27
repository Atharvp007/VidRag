import os
import json
import faiss
import numpy as np



def create_faiss_index(
    embeddings,
    chunks,
    video_id
):

    os.makedirs(
        "data/vector_store",
        exist_ok=True
    )


    # Convert embeddings to numpy array

    vectors = np.array(
        embeddings,
        dtype="float32"
    )


    dimension = vectors.shape[1]


    # Create FAISS index

    index = faiss.IndexFlatL2(
        dimension
    )


    # Add vectors

    index.add(
        vectors
    )


    # Save FAISS index

    index_path = (
        f"data/vector_store/{video_id}.index"
    )


    faiss.write_index(
        index,
        index_path
    )



    # Save metadata

    metadata = []


    for i, chunk in enumerate(chunks):

        metadata.append(
            {
                "chunk_id": i,
                "text": chunk["text"],
                "start": chunk["start"],
                "end": chunk["end"]
            }
        )


    metadata_path = (
        f"data/vector_store/{video_id}_metadata.json"
    )


    with open(
        metadata_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            {
                "video_id": video_id,
                "chunks": metadata
            },
            f,
            indent=4,
            ensure_ascii=False
        )


    return {
        "index_file": index_path,
        "metadata_file": metadata_path
    }
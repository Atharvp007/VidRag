import json
import os
import pickle

from services.transcript_service import save_transcript
from services.cleaning_service import clean_transcript
from services.chunking_service import create_chunks
from services.embedding_service import create_embeddings
from services.vector_store_service import create_faiss_index



def process_video(youtube_url):


    # -------------------------
    # Step 1: Get transcript
    # -------------------------

    transcript_path = save_transcript(
        youtube_url
    )



    # -------------------------
    # Step 2: Read transcript
    # -------------------------

    with open(
        transcript_path,
        encoding="utf-8"
    ) as f:

        data = json.load(f)



    video_id = data["video_id"]




    # -------------------------
    # Step 3: Clean transcript
    # -------------------------

    cleaned_segments = clean_transcript(
        data["segments"]
    )



    os.makedirs(
        "data/cleaned",
        exist_ok=True
    )



    cleaned_path = (
        f"data/cleaned/{video_id}_cleaned.json"
    )



    with open(
        cleaned_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            {
                "video_id": video_id,
                "segments": cleaned_segments
            },
            f,
            indent=4,
            ensure_ascii=False
        )




    # -------------------------
    # Step 4: Create chunks
    # -------------------------

    chunks = create_chunks(
        cleaned_segments
    )



    os.makedirs(
        "data/chunks",
        exist_ok=True
    )



    chunks_path = (
        f"data/chunks/{video_id}_chunks.json"
    )



    with open(
        chunks_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            {
                "video_id": video_id,
                "chunks": chunks
            },
            f,
            indent=4,
            ensure_ascii=False
        )





    # -------------------------
    # Step 5: Create embeddings
    # -------------------------

    embedding_path = create_embeddings(
        chunks_path
    )





    # -------------------------
    # Step 6: Store embeddings in FAISS
    # -------------------------

    with open(
        embedding_path,
        "rb"
    ) as f:

        embedding_data = pickle.load(f)



    embeddings = embedding_data["embeddings"]

    chunks = embedding_data["chunks"]

    video_id = embedding_data["video_id"]



    vector_store = create_faiss_index(
        embeddings,
        chunks,
        video_id
    )





    # -------------------------
    # Return pipeline output
    # -------------------------

    return {

        "video_id": video_id,


        "cleaned_file": cleaned_path.replace(
            "\\",
            "/"
        ),


        "chunks_file": chunks_path.replace(
            "\\",
            "/"
        ),


        "embedding_file": embedding_path.replace(
            "\\",
            "/"
        ),


        "vector_store": {

            "index_file": vector_store["index_file"].replace(
                "\\",
                "/"
            ),


            "metadata_file": vector_store["metadata_file"].replace(
                "\\",
                "/"
            )

        }

    }